# Reconstruct the original controlled training dataset

The immutable raw 420-task subset, panel, train/calibration/heldout exact-Q
supervision, and source construction code ship in `src/evidence_value`.
To regenerate the CPU research sequence, work in an isolated directory:
 
```bash
export PYTHONPATH="$PWD/src"
work=$(mktemp -d)
cp src/evidence_value/source_mbpp.json "$work/"
cd "$work"
python -m evidence_value.data
python -m evidence_value.math_check
python -m evidence_value.experiment
python -m evidence_value.fidelity
python -m evidence_value.factor_experiment
python -m evidence_value.learn_policy
python -m evidence_value.regret_learning
python -m evidence_value.live_check
python -m evidence_value.learned_check
python -m evidence_value.export_supervision
```

This sequence regenerates controlled research records, not formal training.
The release's default commands keep the original data immutable. The
regenerated panel depends on available Linux seccomp and bounded execution;
time measurements need not match the original hardware. The shipped
frozen labels are independently reconstructed by `bash run.sh check`.
