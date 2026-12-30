# Validation

The CI workflow provides separate checks for release integrity, CPU execution, real tiny-model CPU forward/backward and optimizer updates, and formal result replay.

```bash
bash run.sh check
python3 -B tests/test_formal.py
python3 -B tests/test_formal_pipeline_fixture.py
python3 -B tests/test_evidence_archive_integrity.py
python3 -B tools/verify_formal_evidence.py
python3 -B tools/verify_paper_results.py
python3 -m pip install ".[cpu]"
bash run.sh cpu --live
```

For the tiny-model test, install a supported CPU Torch wheel and the model dependencies:

```bash
python3 -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.7.1
python3 -m pip install ".[model]"
python3 -B tests/evidence_value_model_cpu.py
```

The exact CPU policy and mathematical tests run locally. The tiny randomly initialized Qwen2 fixture verifies model scoring, loss-gradient equivalence, LoRA forward/backward, optimizer updates, and runtime integration; it is not a 7B model experiment. The formal archive replay recomputes values, baselines, counterfactuals and source-paired statistical summaries using archived probabilities and the original exact decision logic. The separate historical weight scan verified all 12 formal LoRA binaries against their recorded digests. Original single-device NPU training remains the hardware evidence; it is not claimed to have been repeated by a CPU test.

The formal pipeline fixture contains synthetic data only in a temporary directory; it is never substituted for real evidence. The archive-receipt negative tests require forged or missing hash receipts to fail and ordinary live-run validation to require the actual weight files.
