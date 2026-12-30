# Experimental evidence

All original experimental records are retained without edits.

- `cpu/`: mathematical checks, CPU training and planning studies, independent execution, calibration and held-out results.
- `npu_preflight/`: the original single-seed Qwen NPU feasibility run, separate from the confirmatory study.
- `formal/`: the complete formal dual-model, three-seed study, including each run's status, token/model identity, losses, evaluation rows, live execution receipts, and timing; 169 original files plus the two archive manifests. The historical archive is preserved byte-for-byte in `provenance/original_results.zip`.
- `../Weight_Provenance_Report.md`: independent historical SHA-256 mapping and the successful scan of all 12 formal adapters, two preflight roles and six CPU policies (18 distinct weights). LoRA binaries are not redistributed in this release.

Run `python3 tools/verify_formal_evidence.py` from the repository root to verify these archived records without accelerator weights. See [paper evidence mapping](../docs/PAPER_EVIDENCE.md).
