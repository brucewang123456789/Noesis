# Complete runtime: reproducible environment and model preparation

The successful original preflight is the authority. Its exact model,
dataset, objective, optimizer and gate are not changed. This integration adds
runtime and model preparation around that implementation.

## Proven environment reuse

```bash
bash run.sh preflight --reuse-root /path/to/previously-verified-project
```

The path must contain the existing accelerator Python, selected runtime
overlay, and immutable model lock. The resolver recognizes the historical
layout used for the successful preflight:

- `.venv-trl/bin/python` and its Python 3.11 site-packages,
- `runs/cann-preflight-*/runtime.json` whose sibling `status.json` says
  `PASSED` and whose overlay directory still exists,
- `models/models.lock.json`.

It selects the same newest valid overlay rule used by the reference NPU
launcher. All these objects are read-only inputs. The new source project
writes its own uniquely named run directory only. The full checkpoint data
are checked against the original reference hashes before training.

If the model has been relocated, use `--model-path /local/snapshot` with the
same bytes. If an existing lock was copied elsewhere, supply
`--model-lock /actual/lock.json`. An explicit Python can also be passed as
`--python /path/to/ready/python`; it is the user's responsibility to supply
an already correct CANN overlay for that route.

## Fresh runtime on a compatible host

Install the provider's CANN/driver/Torch/Torch-NPU stack according to its
official compatibility matrix; this repository never installs those native
components. The reference Python major/minor is 3.11, with the 2.9 Torch
family. Run:

```bash
PYTHON_BIN=/path/to/provider/python3.11 bash run.sh bootstrap --install
```

The bootstrap creates a new venv and retains the host runtime modules with
a *.pth* and exact host-package constraints. It verifies the inherited
Torch/Torch-NPU package locations before and after installation. For a
known CANN 8.5 configuration requiring the historical compatible dependency
profile, append `--cann85-overlay` to create an isolated dependency overlay.
Use `--index-url https://your-mirror/simple` if required; package downloads
only occur after explicit setup permission. The bootstrap never edits an
existing successful runtime profile. It writes a new profile only after
real BF16 matmul, gradients, depthwise Conv1d and attention operator checks
on one NPU pass. A failed bootstrap directory remains as diagnostic evidence.

## Model resolution

```bash
bash run.sh model --model-path /path/to/existing/snapshot
# Or explicitly allow the pinned thirteen checkpoint files to be acquired:
bash run.sh model --download
```

The exact Qwen2.5-Coder-7B-Instruct revision and all 13 digests are embedded
in `src/evidence_value/qwen_reference_model.json`. The local path, repo,
revision and hashes populate a lock file. The acquisition route restricts
download selection to the recorded files; mismatches fail closed.
No Hugging Face credentials or checkpoint weights are distributed.
A mirror may be selected with the standard `HF_ENDPOINT` setting.
The model command uses the prepared runtime automatically when available.

```bash
bash run.sh preflight
```

Preflight still defaults to the original Qwen seed 17; it runs the complete
matched test under the original validated protocol, not an arbitrary smoke
subset. It must not chain into any formal experiment. Logs and actual
adapter bytes are archived by the preserved launcher. To control further
matched repetitions, use the explicit `replication` subcommand, not a
silent automatic launch. Results on the examined panel are not fresh
formal generalization evidence.

## What is verified here

The source-level merge preserves each original active algorithm file and
the previous release's launcher. Offline tests verify the runtime selection
logic, refusal of failed profiles, exact-pinned model identity, shell and
Python syntax, loss and execution record replay, and a fixture of the
launcher dispatch. Native CANN bootstrap and 7B NPU re-run require real
hardware; no CPU fixture claims to validate those steps.
