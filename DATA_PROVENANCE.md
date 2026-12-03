# Synthetic data provenance

Generate independent subjects with 40 RR intervals each. Regular and irregular labels select Gaussian jitter SD 0.025 and 0.14 seconds around a subject baseline drawn uniformly from 0.7–1.1 seconds. Irregular values are clipped at 0.3 seconds. Train on 100 subjects and evaluate on 80 new subjects per condition and seed (1729, 2718, 3141). Subject IDs include split and seed. Features are coefficient of variation and normalized RMSSD; standardization and nearest-centroid fitting use training subjects only. Compare against a class-zero majority baseline. A second, independently generated holdout adds 0.08 seconds to both jitter SDs to test distribution shift. Balanced accuracy and complete confusion matrices are reported for each seed and condition. No hyperparameter tuning uses either holdout. These deliberately separable generator labels are not arrhythmia diagnoses. Synthetic accuracy cannot predict real ECG performance.

All input data are generated locally by the committed `pipeline.py` from `config.json`. No public dataset is downloaded, no patient records are used, and no data license or access credential is required. The included CSV is a reproducible generated artifact, not collected biomedical measurements. `results/manifest.json` records SHA-256 checksums; `results/results.json` records configuration and generator source hashes. Python random.Random uses explicitly listed seeds. Exact bytes are verified within the same environment; floating-point last bits can vary across platforms. Reproduce on Python 3.11, ubuntu-24.04 for CI parity.

Code and generated synthetic artifacts are released under the repository MIT license. Do not add identifiable health data to this repository. A future public-data extension must document dataset version, source URL, terms, checksum, access constraints, subject-level splits and exclusions before running.


November 28 diagnostic extension: Three fixed independent index-permutation seeds (91001–91003), order hashes and paired balanced-accuracy differences, separately per holdout cohort. Same RR marginals/labels and fixed training model; no favorable permutation selection or additional independent cohort. Existing primary generator, seeds and detector/model settings are unchanged.


November 29 extension: Expose four joint correctness cells by generator class for each predeclared permutation. Discordances recover the paired balanced-accuracy delta; no extra bootstrap/population claim. Primary generator, model/detector settings and seeds unchanged.


November 30 numerical correction: Use hypot for centroid distances instead of overflowing squared distances. Reject nonrepresentable standardized features/distances before choosing a class; no arbitrary all-infinite winner. Training and decision ties remain unchanged. Generator inputs, primary data and predeclared seeds remain unchanged.


December 1 method extension: Add nearest training-class normalized-RMSSD mean as a distinct single-feature baseline, separately evaluated on both existing holdout cohorts. Exact ties choose class 0; no holdout fitting, tuning or favorable baseline selection. Primary generated inputs and source seeds unchanged.

## 2026-12-03

Add per-class support, predicted counts, precision, recall and specificity from the same held-out confusion matrix. Undefined precision remains null; no threshold fitting or clinical interpretation. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.
