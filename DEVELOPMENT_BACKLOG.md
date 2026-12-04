# Development backlog

## Completed

- 2026-11-12: Reject mismatched evaluation vectors and unsupported labels before computing classification metrics; require both true classes for balanced accuracy.

## Completed — 2026-11-13

Class-stratified subject bootstrap intervals.

## Completed — 2026-11-14

Independent training-only CV-feature baseline on both holdout cohorts.

## Completed — 2026-11-15

Validate both fitted baselines and primary-model inference inputs.

## Completed — 2026-11-17

Training resampling sensitivity.

## Completed — 2026-11-18

Validate generator configuration before sampling.

## Completed — 2026-11-19

Paired temporal-order mismatch probe.

## Completed — 2026-11-20

Paired bootstrap of temporal-order effects.

## Next priorities

1. Compare paired perturbation sensitivity across independent cohorts.
2. Add predeclared temporal perturbation families without tuning on holdouts.
3. Review public ECG annotation mappings and subject-disjoint validation.

## Completed — 2026-11-21

Expose paired bootstrap discordances.

## Completed — 2026-11-24

Temporal-order mismatch on shifted holdouts.

## Current ordered next steps

1. Predeclare reversal/time-permutation controls and compare separate cohorts without test-set tuning.
2. Review public-data terms, exact release/checksums and subject mappings before ingestion; keep synthetic and public-data evaluation distinct.

## Completed — 2026-11-25

Reversal negative controls.

## Current next steps

1. Add independent predeclared permutations with explicit provenance, without choosing a favorable perturbation.
2. Review real-data license/version/checksums and subject mappings before ingestion.

## Completed — 2026-11-26

Scale-safe dimensionless RR features.

## Current ordered next steps

1. Predeclare additional permutation controls without selecting favorable holdout behavior.
2. Review official data terms/version/checksums and subject mapping before any real-data ingestion.


## Completed — 2026-11-28

Predeclared permutation controls. Three fixed independent index-permutation seeds (91001–91003), order hashes and paired balanced-accuracy differences, separately per holdout cohort. Same RR marginals/labels and fixed training model; no favorable permutation selection or additional independent cohort.

## Next ordered work

1. Review these conditional diagnostics before expanding experiments; keep descriptive scenarios separate from statistical uncertainty.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.


## Completed — 2026-11-29

Permutation correctness pairing. Expose four joint correctness cells by generator class for each predeclared permutation. Discordances recover the paired balanced-accuracy delta; no extra bootstrap/population claim.

## Next ordered work

1. Review conditional strata and failure patterns before changing methods; avoid selecting favorable scenarios.
2. Review exact public-data release/terms/checksums/participant mapping before integration.


## Completed — 2026-11-30

Safe inference distance range. Use hypot for centroid distances instead of overflowing squared distances. Reject nonrepresentable standardized features/distances before choosing a class; no arbitrary all-infinite winner. Training and decision ties remain unchanged.

## Current ordered next work

1. Review numerical-domain and residual/model-mismatch limits before expanding scenarios.
2. Review exact public release/terms/checksums and participant mapping before real-data ingestion.


## Completed — 2026-12-01

Training-only RMSSD baseline. Add nearest training-class normalized-RMSSD mean as a distinct single-feature baseline, separately evaluated on both existing holdout cohorts. Exact ties choose class 0; no holdout fitting, tuning or favorable baseline selection.

## Next ordered work

1. Review these fixed comparisons and model assumptions before expanding methods.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.

## 2026-12-02

CV-only inference rejects nonrepresentable distances and ambiguous numeric inputs, matching the RMSSD baseline contract.

Next: retain predeclared comparisons; verify public release provenance before data integration.

## 2026-12-03

Add per-class support, predicted counts, precision, recall and specificity from the same held-out confusion matrix. Undefined precision remains null; no threshold fitting or clinical interpretation. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

## 2026-12-04

Scoring rejects boolean/float class aliases instead of silently treating them as integer generator labels. Actual integer-labelled cohorts unchanged.

Next: continue meaningful numerical/model checks and reviewed public-data prerequisites; no parameter/seed churn.
