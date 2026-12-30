# Manuscript-to-evidence mapping

The frozen manuscript was the supplied 16-page PDF of the expected-regret minimization post-training study (SHA-256 `1dd36d3226083fab4b60e1c96787780a559a430e635b25a036411644f9df3890`). This repository is a reproducibility artifact, not a replacement manuscript. Original evidence is immutable; the CSV files are derived, machine-readable views without manual alteration of raw values.

| Manuscript item | Original record / implementation | Reproduction |
|---|---|---|
| Architecture, Fig. 1; evidence complementarity, Fig. 2 | `src/evidence_value/math_policy.py`, `factor_policy.py`, `runtime.py`, `results/cpu/math_check.json` | `bash run.sh check`; `bash run.sh cpu --live` |
| Table 2, Fig. 3 (features, loss, LoRA) | `src/evidence_value/runtime.py`, `model_policy.py`, `formal_train.py`, `protocol.json` in the same package | Exact feature-label replay and the tiny model-CPU test |
| Fig. 4 (acquisition, risk qualification, verification) | `src/evidence_value/runtime.py`, `strategy.py`, `live_audit.py`; every formal `live_audit_rows.json` | Archived receipt checks; actual preflight execution replay |
| Sec. 3.1, source isolation, 54 training pairs and 64 evaluation pairs | `formal/formal_source_manifest.json`, `formal/supervision_formal.json`, `formal/prior_source_universe.json`, `formal/mbpp.jsonl`; original formal binding and identities | `python3 -B tests/test_formal.py` |
| Table 3, Sec. 3.3 | `results/formal/formal_summary.json`; 18 per-arm `rows.json` | `results/paper_tables/table3.csv`; archive statistical replay |
| Fig. 5 (paired effects and CIs) | `results/formal/formal_summary.json` paired differences, `formal_per_source.json` | `results/paper_tables/figure5.csv` |
| Table 4 (heuristics and exact upper bound) | `results/formal/baseline_outcomes.json`, `formal_summary.json` heuristic comparisons | `results/paper_tables/table4.csv` |
| Fig. 6 (risk-gated vs forced MAP) | same-path counterfactuals in `results/formal/formal_summary.json`, `formal_per_source.json` | `results/paper_tables/figure6.csv` |
| Table 5 (actual execution audit) | 18 per-arm `live_audit_rows.json`, `live_audit_summary.json`, original status files | `results/paper_tables/table5.csv` |
| Table 6 (hardware time, memory) | 18 original `timing.json` | `results/paper_tables/table6.csv` |
| Fig. 7 (loss diagnostic) | 12 original `loss.jsonl`; all 648 optimizer updates | `results/paper_tables/figure7.csv` |
| Appendix B, Table 7 (individual seeds) | 6 original completed-job `status.json` and per-arm row files | `results/paper_tables/table7.csv` |
| Appendix C.1, Table 8 (CPU planning) | `results/cpu/results.json`, `fidelity_results.json`, `factor_results.json`, `math_check.json` | `results/paper_tables/table8.csv`; CPU checks |
| Appendix C.2 (CPU learner) | `results/cpu/learner_results.json`, `regret_results.json`, `paired_regret_stats.json`, `live_results.json`, six bundled NPZ policies | `bash run.sh cpu --live` |
| Appendix C.3 (NPU preflight) | `results/npu_preflight/` original 72 rows, losses and independent audit | `bash run.sh check`; archived execution replay |
| Checkpoint identity and original code/results relationship | `Weight_Provenance_Report.md`, `results/formal/study_binding.json`, `release_manifest.json`, `ARCHIVE_EXCLUDED_WEIGHTS.json`, each `DONE.json` and `train_status.json` | `python3 -B tools/verify_formal_evidence.py` |

## Reproduce the published numeric values

```bash
python3 -B tools/verify_formal_evidence.py
python3 -B tools/verify_paper_results.py --export /tmp/noesis-paper-tables
```

The first command validates the 153 original-source files, 169 result files, all run completion receipts, the 12 historical adapter hashes, the exact planner outcomes and bootstrap summaries. It recomputes the formal statistics from the archived scores/probabilities and frozen decision problems in a temporary directory; it does not fabricate, load or regenerate missing adapter binaries. The second verifies the manuscript's rounded values and exports figure data (not a claim of reproducing the original PDF drawing source). Comparisons are numeric, not a visual-pixel comparison of the manuscript.

The formal confirmatory panel is source/AST-disjoint within the same underlying MBPP domain; repeated worlds and seeds are not independent source pairs. The runtime audit covers the fixed selected source pairs, not unrestricted agent behavior. The preflight and historical development studies are not included in the formal aggregate.

## Original release and packaging changes

`provenance/original_source.zip` and `provenance/original_results.zip` retain the exact original package bytes. `results/formal/` is the exact extracted result archive, verified against both the archive bytes and its recorded digests. The historical run continues to identify its original source manifest; the active publishing manifest `MANIFEST.json` describes the current distribution. The two must not be confused.

Publishing additions comprise documentation, licensing and artwork, a formal-result archival replay interface, the paper-cell verifier and derived CSVs, and expanded CI. No historical numeric record, frozen training/validation data, model training loss, LoRA configuration, scoring code, runtime decision policy, or native NPU execution path has been modified. The formal launcher's preflight binding now checks only superseded documentation/metadata against the immutable original package; executable/data checks remain strict. Missing LoRA binaries in evidence-only mode require their original receipts, while standard training and resumed-run verification still require actual checkpoint bytes.

The original license remains preserved inside the historical archive and under `licenses/Apache-2.0.txt`; applicable upstream rights, model terms and data attribution are retained.
