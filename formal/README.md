# Confirmatory experiment protocol

This extension preserves every file in the validated preflight release. No
previous core algorithm, data, loss, tokenizer scoring, model selection
procedure, LoRA schedule or main training/evaluation function is revised.
The new formal entry point separately imports the verified core and has the
same training/evaluation function AST. It evaluates a new, source-disjoint
panel and collects all planned runs.

## Model matrix

- Qwen2.5-Coder-7B-Instruct, exact preflight revision/weight digests.
- Olmo-Hybrid-Instruct-SFT-7B, previously downloaded and locked on the same
  Ascend runtime; verify exact lock, tokenizer labels and actual two-loss
  gradient path first, using a **training example only**.
- Seeds 17, 29, 43 for each model; 6 matched study runs; each has
  base, imitation and direct expected-decision-regret arms (18 scoring
  runs, 12 actual LoRA training runs).
- Each training arm uses the original 54 source pairs and exactly 54
  optimizer updates (2 epochs, gradient accumulation 2). No hyperparameter
  search and no retuning based on the new test panel.
- The panel consists of new paired source programs, disjoint task IDs and
  normalized AST fingerprints from all 427 previous raw sanitized MBPP
  sources. They are task-derived finite decision worlds, not raw MBPP code
  generation questions; the claim is generalization to unseen sources in
  this controlled decision domain, not a full external benchmark.

The protocol declares the primary paired expected utility comparisons,
greedy non-inferiority and risk criteria. Additional learned-vs-oracle,
uniform, one-step and two-step root baselines are evaluated under the same
exact continuation. The runtime ablation removes only terminal risk qualification
on the same selected query paths, comparing forced MAP nominations to gated
nominations analytically. The external verifier independently executes
the first four fixed source pairs in every arm. That controlled runtime
audit is not full autonomous tool-use or a physical-world safety guarantee.

## Execution and resumption

On the Ascend host, with the same successful environment and local model
lock already present:

```bash
bash run_formal.sh --reuse-root /path/to/verified-project
```

The launcher validates the exact successful merged preflight evidence and
the newly fixed source data before any model run. A new Olmo technical ABI
check runs before the first formal study; it does not inspect the
confirmatory test results or update weights. No model or dependency
downloads occur. Each model/seed runs its full matched arm set; failure of
efficacy is reported, never used to cherry-pick or stop later seeds.
Technical failures stop; existing completed jobs have a strict file
manifest and can be reused on explicit resumption.

Outputs are written in a unique run directory. If interrupted, repeat with
`--run-dir /exact/printed/run/directory`. The study/model/source binding must
be identical; failed attempts are preserved and complete jobs are verified.
Full LoRA adapter bytes stay in their run folders. The exported
`formal_results_only.zip` contains results, loss traces, source manifest,
configuration, verification receipts, model/adapter hashes and statistical
tables, but deliberately excludes weight binaries.

## Statistical interpretation

Unit of analysis is the independent **source pair**, not individual worlds,
seeds or action records. For each model and pooled, average across the
planned seeds per source, compare matched expected utility, and report
fixed-seed source bootstrap 95% intervals and exact paired directional sign
tests. All planned arms and seeds must be complete. The two trained arms are
matched for initial adapter bytes, input token bytes and optimizer-step
counts. Safety and risk claims remain limited to modeled worlds and
independent execution audit coverage. Source panel and thresholds are
locked before model results; a failed primary result is a valid outcome.

## Raw data lineage

`mbpp.jsonl` is the full upstream Google Research MBPP file, obtained
from the official repository; the observed SHA-256 and source URL are in
the formal source manifest. `prior_source_universe.json` is the previously
archived 427-source raw subset used to exclude all prior source IDs and
normalized program fingerprints. The same executable mutation and
evidence-construction implementation as the successful preflight is used,
without selecting based on model scores. For a reproducibility rebuild
in a new writable directory:

```bash
python3 tools/build_formal_data.py --output /new/directory
```

MBPP-derived data retain upstream attribution and the data license
documented in DATA_LICENSE.md. No private model weights are redistributed.
