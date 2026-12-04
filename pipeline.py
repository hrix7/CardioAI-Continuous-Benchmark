"""Deterministic experiment runner. Python standard library only."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import statistics

ROOT = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def encode(obj):
    return (json.dumps(obj, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()

def table(rows):
    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerows(rows)
    return stream.getvalue().encode()

def mean(xs):
    return statistics.mean(xs)

def rhythm(rng, label, beats, shift=0):
    # Deliberately simplified RR patterns, not physiological disease simulation.
    baseline = rng.uniform(.7, 1.1)
    if label == 0:
        return [baseline + rng.gauss(0, .025 + shift) for _ in range(beats)]
    return [max(.3, baseline + rng.gauss(0, .14 + shift)) for _ in range(beats)]

def features(rr):
    if len(rr) < 3 or any(x <= 0 or not math.isfinite(x) for x in rr):
        raise ValueError('RR intervals must be finite and positive; at least three required')
    # Both features are scale-invariant: normalize before squaring differences.
    scale=max(rr);values=[v/scale for v in rr];center=mean(values)
    return [statistics.stdev(values)/center,
            math.hypot(*(b-a for a,b in zip(values,values[1:])))/math.sqrt(len(values)-1)/center]

def finite_pair(x):
    return isinstance(x,(list,tuple)) and len(x)==2 and all(not isinstance(v,bool) and isinstance(v,(int,float)) and math.isfinite(v) for v in x)

def validate_training(samples):
    if not isinstance(samples,(list,tuple)) or not samples:
        raise ValueError('nonempty training samples required')
    if any(not isinstance(row,(list,tuple)) or len(row)!=2 or not finite_pair(row[0]) or type(row[1]) is not int or row[1] not in (0,1) for row in samples):
        raise ValueError('training samples require finite feature pairs and integer binary labels')
    if {row[1] for row in samples}!={0,1}:
        raise ValueError('both training classes required')

def fit(samples):
    validate_training(samples)
    # Nearest centroid baseline; fit standardization exclusively on training subjects.
    center = [mean([x[j] for x,y in samples]) for j in range(2)]
    scale = [statistics.stdev([x[j] for x,y in samples]) or 1 for j in range(2)]
    centroids = [[mean([(x[j]-center[j])/scale[j] for x,y in samples if y == k])
                  for j in range(2)] for k in (0,1)]
    return center, scale, centroids

def predict(model, x):
    center, scale, centroids = model
    if not finite_pair(x) or not finite_pair(center) or not finite_pair(scale) or any(v<=0 for v in scale) or len(centroids)!=2 or any(not finite_pair(c) for c in centroids):
        raise ValueError('finite model and feature pairs with positive scales required')
    z = [(x[j]-center[j])/scale[j] for j in range(2)]
    if any(not math.isfinite(v) for v in z):
        raise ValueError('standardized features must be representable')
    distances=[math.hypot(*(a-b for a,b in zip(z,c))) for c in centroids]
    if any(not math.isfinite(v) for v in distances):
        raise ValueError('centroid distances must be representable')
    return min(range(2), key=lambda k: distances[k])

def scores(truth, predicted):
    # Never let zip silently discard missing predictions or unsupported labels.
    if not truth or len(truth) != len(predicted):
        raise ValueError('truth and predictions must be nonempty and equally sized')
    if any(type(y) is not int or y not in (0, 1) for y in truth) or any(type(y) is not int or y not in (0, 1) for y in predicted):
        raise ValueError('truth and predictions must contain only integer binary labels 0 and 1')
    if set(truth) != {0, 1}:
        raise ValueError('balanced accuracy requires both true classes in this benchmark')
    cm = [[sum(y == a and p == b for y,p in zip(truth,predicted)) for b in (0,1)] for a in (0,1)]
    recalls = [cm[k][k]/sum(cm[k]) for k in (0,1)]
    return {'confusion_matrix_rows_true': cm, 'balanced_accuracy': mean(recalls),
            'accuracy': sum(y == p for y,p in zip(truth,predicted))/len(truth),
            'n_test_subjects': len(truth),
            'per_class': [dict(label=k,support=sum(cm[k]),predicted_count=sum(row[k] for row in cm),
                               precision=cm[k][k]/sum(row[k] for row in cm) if sum(row[k] for row in cm) else None,
                               recall=recalls[k],specificity=cm[1-k][1-k]/sum(cm[1-k])) for k in (0,1)]}

def bootstrap_scores(truth, predicted, seed, replicates=400):
    base=scores(truth,predicted)
    if type(replicates) is not int or replicates<40:
        raise ValueError('at least 40 bootstrap replicates required')
    rng=random.Random(seed)
    strata=[[int(y==p) for y,p in zip(truth,predicted) if y==k] for k in (0,1)]
    values=sorted(mean([mean([rng.choice(group) for _ in group]) for group in strata]) for _ in range(replicates))
    quantile=lambda p:values[max(0,math.ceil(p*replicates)-1)]
    base['balanced_accuracy_bootstrap_95_percentile']={'lower':quantile(.025),'upper':quantile(.975),'replicates':replicates,'seed':seed,'method':'Class-stratified subject resampling; fixed fitted model; nearest-rank percentile; conditional on this holdout cohort, not training or cross-seed uncertainty.'}
    return base

def fit_cv_baseline(samples):
    validate_training(samples)
    return [mean([x[0] for x,y in samples if y==k]) for k in (0,1)]

def predict_cv_baseline(class_means,x):
    if not finite_pair(class_means) or not finite_pair(x):
        raise ValueError('finite baseline means and two-feature vector required')
    distances=[abs(x[0]-v) for v in class_means]
    if any(not math.isfinite(v) for v in distances):
        raise ValueError('representable CV distances required')
    return min((0,1),key=lambda k:distances[k])

def fit_rmssd_baseline(samples):
    validate_training(samples)
    return [mean([x[1] for x,y in samples if y==k]) for k in (0,1)]

def predict_rmssd_baseline(class_means,x):
    if not finite_pair(class_means) or not finite_pair(x):raise ValueError('finite RMSSD class means and feature pair required')
    distances=[abs(x[1]-v) for v in class_means]
    if any(not math.isfinite(v) for v in distances):raise ValueError('representable RMSSD distances required')
    return min((0,1),key=lambda k:distances[k])


def training_resample_scores(train,test,shifted,seed,replicates=100):
    validate_training(train)
    if type(replicates) is not int or replicates<20:
        raise ValueError('at least 20 training resamples required')
    rng=random.Random(seed);strata=[[row for row in train if row[1]==k] for k in (0,1)]
    values={'in_distribution':[],'noise_shift':[]}
    for _ in range(replicates):
        resampled=[rng.choice(group) for group in strata for _ in group]
        model=fit(resampled)
        for name,cohort in [('in_distribution',test),('noise_shift',shifted)]:
            values[name].append(scores([y for x,y in cohort],[predict(model,x) for x,y in cohort])['balanced_accuracy'])
    result=dict(replicates=replicates,seed=seed,method='Class-stratified training-subject bootstrap with refitted normalization and centroids; fixed holdout cohorts. Descriptive resampled-model sensitivity, not a calibrated confidence interval or cohort-sampling uncertainty; no model selection.')
    for name,xs in values.items():
        ordered=sorted(xs)
        result[name]=dict(mean=mean(xs),minimum=min(xs),maximum=max(xs),q025=ordered[max(0,math.ceil(.025*replicates)-1)],q975=ordered[max(0,math.ceil(.975*replicates)-1)])
    return result

def validate_config(config):
    if not isinstance(config,dict):raise ValueError('configuration object required')
    seeds=config.get('seeds')
    if not isinstance(seeds,list) or not seeds or any(type(x) is not int for x in seeds) or len(set(seeds))!=len(seeds):
        raise ValueError('unique integer seeds required')
    for key,minimum in [('train_subjects',2),('test_subjects',2),('beats',3)]:
        if type(config.get(key)) is not int or config[key]<minimum:raise ValueError(key+' must be an integer >= '+str(minimum))
    shift=config.get('noise_shift')
    if isinstance(shift,bool) or not isinstance(shift,(int,float)) or not math.isfinite(shift) or shift<0:
        raise ValueError('noise_shift must be finite and nonnegative')

def paired_bootstrap_delta(truth,original,perturbed,seed,replicates=400):
    base=scores(truth,original);other=scores(truth,perturbed)
    if type(replicates) is not int or replicates<40:raise ValueError('at least 40 paired resamples required')
    groups=[[(int(a==y)-int(b==y)) for y,a,b in zip(truth,original,perturbed) if y==k] for k in (0,1)]
    rng=random.Random(seed)
    values=sorted(mean([mean([rng.choice(g) for _ in g]) for g in groups]) for _ in range(replicates))
    pairing=[dict(label=k,subjects=len(g),original_only_correct=g.count(1),perturbed_only_correct=g.count(-1),equal_correctness=g.count(0)) for k,g in enumerate(groups)]
    return dict(pairing_by_class=pairing,original_minus_perturbed=base['balanced_accuracy']-other['balanced_accuracy'],lower=values[max(0,math.ceil(.025*replicates)-1)],upper=values[max(0,math.ceil(.975*replicates)-1)],replicates=replicates,seed=seed,method='Paired class-stratified subject bootstrap of original-minus-perturbed balanced accuracy; preserve each subject pair, fixed fitted model. Nearest-rank 95% percentile interval conditional on this holdout cohort; excludes training/population/model-selection uncertainty and may degenerate.')

def sorted_order_probe(model,rr_subjects,bootstrap_seed=0,cohort="in_distribution"):
    if cohort not in ("in_distribution","noise_shift"):raise ValueError("explicit supported cohort required")
    # Sort the SAME holdout RR values to alter temporal structure, not marginals.
    original=[(features(rr),label) for rr,label in rr_subjects]
    ordered=[(features(sorted(rr)),label) for rr,label in rr_subjects]
    truth=[y for x,y in original]
    return dict(cohort=cohort,paired_delta=paired_bootstrap_delta(truth,[predict(model,x) for x,y in original],[predict(model,x) for x,y in ordered],bootstrap_seed),original=scores(truth,[predict(model,x) for x,y in original]),sorted_order=scores(truth,[predict(model,x) for x,y in ordered]),mean_original_normalized_rmssd=mean([x[1] for x,y in original]),mean_sorted_normalized_rmssd=mean([x[1] for x,y in ordered]),max_abs_cv_difference=max(abs(a[0][0]-b[0][0]) for a,b in zip(original,ordered)),method='Pair each subject of the named holdout cohort with its sorted RR values: same labels, length and marginal values, deliberately altered order. Fixed already-fitted training model; no refit/selection/tuning. This nonphysiological temporal-order mismatch is separate from independent-noise holdouts and is not an extra independent cohort.')

def reversal_order_probe(model,rr_subjects):
    original=[features(rr) for rr,y in rr_subjects]
    reversed_features=[features(list(reversed(rr))) for rr,y in rr_subjects]
    truth=[y for rr,y in rr_subjects]
    a=[predict(model,x) for x in original];b=[predict(model,x) for x in reversed_features]
    return dict(original=scores(truth,a),reversed=scores(truth,b),prediction_disagreements=sum(x!=y for x,y in zip(a,b)),max_abs_feature_difference=max(abs(x-y) for a,b in zip(original,reversed_features) for x,y in zip(a,b)),method='Predeclared negative control: reverse each same-subject RR sequence; CV and squared adjacent differences are mathematically invariant to reversal (floating-point summation may differ). Fixed training model, no refit or tuning. Sorting is a distinct nonphysiological perturbation; neither is clinical validation.')

def paired_correctness_counts(truth,original,perturbed):
    # Reuse the strict equal-length/binary/two-class metric contract.
    scores(truth,original);scores(truth,perturbed)
    rows=[]
    for label in (0,1):
        pairs=[(a==y,b==y) for y,a,b in zip(truth,original,perturbed) if y==label]
        rows.append(dict(label=label,subjects=len(pairs),
                         original_only_correct=sum(a and not b for a,b in pairs),
                         permuted_only_correct=sum(b and not a for a,b in pairs),
                         both_correct=sum(a and b for a,b in pairs),
                         both_wrong=sum(not a and not b for a,b in pairs)))
    return rows


def permutation_order_probe(model, rr_subjects, seeds=(91001,91002,91003)):
    if not isinstance(seeds,(list,tuple)) or not seeds or any(type(v) is not int for v in seeds) or len(set(seeds))!=len(seeds):
        raise ValueError('unique integer permutation seeds required')
    original=[features(rr) for rr,y in rr_subjects]
    truth=[y for rr,y in rr_subjects]
    predictions=[predict(model,x) for x in original]
    cases=[]
    for seed in seeds:
        rng=random.Random(seed);permuted=[];order=[]
        for rr,y in rr_subjects:
            indices=list(range(len(rr)));rng.shuffle(indices);order.append(indices)
            permuted.append(features([rr[i] for i in indices]))
        output=[predict(model,x) for x in permuted]
        cases.append(dict(correctness_pairing=paired_correctness_counts(truth,predictions,output),seed=seed,index_order_sha256=digest(encode(order)),
                          metrics=scores(truth,output),
                          original_minus_permuted_balanced_accuracy=scores(truth,predictions)['balanced_accuracy']-scores(truth,output)['balanced_accuracy'],
                          prediction_disagreements=sum(a!=b for a,b in zip(predictions,output))))
    return dict(cases=cases,method='Three fixed index-permutation RNG seeds; subject order is manifest order. Same RR marginals and labels, fixed training model, no refit, tuning or favorable-case selection. Conditional temporal-order probe, not independent subjects or clinical validation.')


def run(config):
    validate_config(config)
    rows = [['seed', 'split', 'subject', 'label', 'beat', 'rr_seconds']]
    experiments = []
    for seed in config['seeds']:
        rng = random.Random(seed)
        train, test, shifted, test_rr, shifted_rr = [], [], [], [], []
        for split, n, dest, shift in [('train',config['train_subjects'],train,0),
                                      ('test',config['test_subjects'],test,0),
                                      ('shifted_test',config['test_subjects'],shifted,config['noise_shift'])]:
            for subject in range(n):
                label = subject % 2
                rr = rhythm(rng,label,config['beats'],shift)
                rows.extend([seed,split,f'{seed}-{split}-{subject}',label,i,format(x,'.12g')] for i,x in enumerate(rr))
                dest.append((features(rr),label))
                if split=='test':test_rr.append((rr,label))
                if split=='shifted_test':shifted_rr.append((rr,label))
        model = fit(train)
        cv_model = fit_cv_baseline(train)
        rmssd_model = fit_rmssd_baseline(train)
        experiments.append({'seed':seed, 'in_distribution':bootstrap_scores([y for x,y in test],[predict(model,x) for x,y in test],seed+100000),
                            'noise_shift':bootstrap_scores([y for x,y in shifted],[predict(model,x) for x,y in shifted],seed+200000),
                            'majority_baseline':scores([y for x,y in test],[0]*len(test)),
                            'cv_baseline_in_distribution':scores([y for x,y in test],[predict_cv_baseline(cv_model,x) for x,y in test]),
                            'cv_baseline_noise_shift':scores([y for x,y in shifted],[predict_cv_baseline(cv_model,x) for x,y in shifted]),
                            'cv_baseline_class_means_training_only':cv_model,
                            'rmssd_baseline':dict(class_means_training_only=rmssd_model,in_distribution=scores([y for x,y in test],[predict_rmssd_baseline(rmssd_model,x) for x,y in test]),noise_shift=scores([y for x,y in shifted],[predict_rmssd_baseline(rmssd_model,x) for x,y in shifted]),method='Nearest training-class mean of normalized RMSSD alone; no holdout fitting/tuning. Exact ties choose class 0; generator labels are not diagnoses.'),
                            'cv_baseline_method':'Nearest training-class mean of coefficient of variation alone; no holdout tuning; exact ties choose class 0.',
                            'training_resample_sensitivity':training_resample_scores(train,test,shifted,seed+300000),
                            'sorted_order_probe':sorted_order_probe(model,test_rr,seed+400000),
                            'noise_shift_sorted_order_probe':sorted_order_probe(model,shifted_rr,seed+500000,'noise_shift'),
                            'permutation_controls':dict(in_distribution=permutation_order_probe(model,test_rr),noise_shift=permutation_order_probe(model,shifted_rr)),
                            'reversal_controls':dict(in_distribution=reversal_order_probe(model,test_rr),noise_shift=reversal_order_probe(model,shifted_rr)),
                            'model':model})
    return rows, {'experiments':experiments, 'interpretation':'Synthetic regular versus irregular RR patterns. Labels are generator settings, not diagnoses. No clinical inference.'}

def experiment():
    config = json.loads((ROOT / 'config.json').read_text())
    rows, metrics = run(config)
    data = table(rows)
    result = dict(schema_version=1, project=ROOT.name, data_kind='synthetic',
                  config=config, config_sha256=digest((ROOT/'config.json').read_bytes()),
                  source_sha256=digest(Path(__file__).read_bytes()),
                  data_sha256=digest(data), metrics=metrics)
    result_bytes = encode(result)
    report = ('# Verified synthetic experiment\n\n'
              'Educational engineering benchmark. No clinical validity is claimed.\n\n'
              'Generated from `config.json` by `pipeline.py`. Metrics are computed, never hand-entered.\n\n'
              '```json\n' + json.dumps(metrics, indent=2, sort_keys=True, allow_nan=False) + '\n```\n\n'
              'Result SHA-256: `' + digest(result_bytes) + '`\n').encode()
    return {'data.csv':data,'results.json':result_bytes,'report.md':report}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true',help='Recompute and compare every result byte; do not overwrite')
    parser.add_argument('--output',type=Path,default=ROOT/'results')
    args = parser.parse_args()
    files = experiment()
    manifest = {name:digest(data) for name,data in files.items()}
    files['manifest.json'] = encode(manifest)
    if args.verify:
        for name,data in files.items():
            path = args.output/name
            if not path.exists() or path.read_bytes() != data:
                raise SystemExit('Verification failed: '+name)
        print('Verified: deterministic recomputation and all artifact checksums match')
    else:
        args.output.mkdir(parents=True,exist_ok=True)
        for name,data in files.items():
            (args.output/name).write_bytes(data)
        print('Generated synthetic data, measured results, report and checksums')

if __name__ == '__main__':
    main()
