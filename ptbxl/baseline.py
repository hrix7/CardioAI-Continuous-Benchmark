"""PTB-XL diagnostic superclass baseline, separate from synthetic rhythm work."""
import argparse, ast, csv, json, unittest
from pathlib import Path
import numpy as np

def features(x):
    x=np.asarray(x,dtype=float)
    if x.shape!=(1000,12) or not np.isfinite(x).all():
        raise ValueError("Expected 10 seconds, 100 Hz, 12 leads")
    return np.concatenate([x.mean(0),x.std(0),np.abs(np.diff(x,axis=0)).mean(0)])

def split(rows):
    groups={}
    for r in rows:
        f=int(r["strat_fold"])
        if not 1<=f<=10: raise ValueError("Invalid fold")
        part="train" if f<=8 else "validation" if f==9 else "test"
        subject=r["patient_id"]
        if not subject or (subject in groups and groups[subject]!=part): raise ValueError("Patient leakage")
        groups[subject]=part
    return groups

def run(root):
    import wfdb
    from sklearn.multiclass import OneVsRestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    from sklearn.metrics import average_precision_score, roc_auc_score
    root=Path(root)
    with open(root/"ptbxl_database.csv") as f: rows=list(csv.DictReader(f))
    with open(root/"scp_statements.csv") as f:
        reader=csv.DictReader(f); key=reader.fieldnames[0]
        mapping={r[key]:r["diagnostic_class"] for r in reader if r["diagnostic"]=="1.0" or r["diagnostic"]=="1"}
    classes=["NORM","MI","STTC","CD","HYP"]
    groups=split(rows); X=[]; Y=[]; parts=[]
    for r in rows:
        labels={mapping[k] for k in ast.literal_eval(r["scp_codes"]) if k in mapping}
        if not labels.intersection(classes): continue
        path=(root/r["filename_lr"]).resolve()
        if not path.is_relative_to(root.resolve()): raise ValueError("Unsafe record path")
        x,meta=wfdb.rdsamp(str(path))
        if meta["fs"]!=100: raise ValueError("Unexpected sample rate")
        X.append(features(x)); Y.append([int(c in labels) for c in classes]); parts.append(groups[r["patient_id"]])
    X,Y,parts=map(np.asarray,(X,Y,parts))
    tr=parts=="train"; te=parts=="test"
    if not tr.any() or not te.any() or any(len(set(Y[m,i]))!=2 for m in [tr,te] for i in range(5)):
        raise ValueError("Missing class support")
    model=make_pipeline(StandardScaler(),OneVsRestClassifier(LogisticRegression(max_iter=1000,random_state=42))).fit(X[tr],Y[tr])
    p=model.predict_proba(X[te])
    print(json.dumps({"dataset":"ptb-xl/1.0.3","classes":classes,"train_records":int(tr.sum()),"test_records":int(te.sum()),"macro_auroc":roc_auc_score(Y[te],p,average="macro"),"macro_auprc":average_precision_score(Y[te],p,average="macro")},allow_nan=False))

class Test(unittest.TestCase):
    def test_features(self):
        self.assertEqual(features(np.ones((1000,12))).shape,(36,))
        self.assertTrue(np.all(features(np.ones((1000,12)))[12:]==0))
    def test_split(self):
        with self.assertRaises(ValueError): split([{"patient_id":"a","strat_fold":"1"},{"patient_id":"a","strat_fold":"10"}])
    def test_invalid(self):
        with self.assertRaises(ValueError): features(np.ones((100,12)))

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--root"); p.add_argument("--test",action="store_true"); a=p.parse_args()
    if a.test: unittest.main(argv=["tests"])
    elif a.root: run(a.root)
    else: p.error("Provide --root or --test")
