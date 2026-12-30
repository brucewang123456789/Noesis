# Noesis

<p align="center">
  <b>Evidence-guided LLM post-training and runtime verification for Ascend NPUs</b>
</p>

<p align="center">
  <a href="https://github.com/brucewang123456789/Noesis/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/brucewang123456789/Noesis/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <img alt="Ascend NPU" src="https://img.shields.io/badge/Accelerator-Ascend%20NPU-245FAB">
  <img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white">
  <img alt="PyTorch" src="https://img.shields.io/badge/Training-PyTorch-EE4C2C?logo=pytorch&logoColor=white">
  <img alt="LoRA" src="https://img.shields.io/badge/Adaptation-LoRA-7951A8">
  <a href="LICENSE"><img alt="License MITNC-1.0" src="https://img.shields.io/badge/License-MITNC--1.0-555555"></a>
</p>
<p align="center">
  <a href="#quick-start">Quick start</a> · <a href="#architecture">Architecture</a> · <a href="#experimental-results">Results</a> · <a href="#reproducibility">Reproducibility</a> · <a href="#documentation">Documentation</a> · <a href="#licensing-policy">License</a>
</p>

**Noesis** is an independently developed LLM post-training framework for Ascend NPUs, built on PyTorch, Hugging Face Transformers and PEFT. Its direct expected decision-regret objective teaches a model which evidence to acquire and when to stop under finite budgets. Independent runtime execution and verification govern whether a decision is accepted.

The reference study uses two 7B backbones on a single Ascend 910B2. On the held-out decision tasks, expected net utility and regret are compared with matched imitation; the execution-audit count below is for the direct-regret arm:

| Expected net utility | Mean decision regret | Erroneous accepts |
| :---: | :---: | :---: |
| **+31.83%** | **−33.37%** | **0 / 864** |
| 0.111339 → 0.146777 | 0.106182 → 0.070745 | 516 verified nominations |

These results describe the controlled evidence-acquisition study, not general code-generation accuracy or unrestricted safety.

## Architecture

<p align="center">
  <img src="assets/noesis-architecture.svg" alt="Noesis architecture: post-training with exact decision-value supervision, LoRA-only optimization, and a separately governed runtime with independent execution, risk gating and verification." width="100%">
</p>

The architecture separates the learned decision policy from the authority that executes evidence and accepts results. The shared Ascend infrastructure supplies a validated runtime, pinned model loading and reproducible execution. Noesis directly implements its own training loop on PyTorch and PEFT; it does not depend on a TRL Trainer.

### Core mechanisms

- **Decision-value supervision.** An exact finite-budget Bellman planner constructs action values for every legal root action, accounting for query cost, uncertainty, terminal risk and the value of subsequent evidence. This includes cases where jointly acquired evidence is useful although neither observation is sufficient alone.
- **Direct expected-regret learning.** The frozen language model receives 14 observable features per action (including at most two-step lookahead). Its Yes/No next-token logit difference produces action scores; softmax over the legal set yields the action distribution. LoRA is optimized using the planner's action values, not generated explanations or a single imitated decision.
- **Independent runtime verification.** The learned policy selects the root action. The runtime executes real evidence queries, updates the belief state and budget, and computes exact continuation. A risk-qualified nomination must pass a separate verifier; otherwise the system defers. Observations outside the modeled hypotheses also trigger deferral.
- **Ascend adaptation.** An isolated PyTorch/torch_npu/CANN runtime validates BF16 operators and gradients, locks model identity and preserves the host accelerator stack. Native hardware support is verified on 910B2; other Ascend configurations require their own compatibility checks.

The training objective is

```math
\mathcal{L}_{\mathrm{regret}}(s) =
\sum_{a\in\mathcal{A}(s)} \pi_\theta(a\mid s)
\left[\max_{b\in\mathcal{A}(s)} Q(s,b)-Q(s,a)\right].
```

Here, $Q(s,a)$ is the exact finite-budget net decision value of legal action $a$, and $\pi_\theta(a\mid s)$ is its model probability. The matched control uses cross-entropy against a uniform distribution over optimal actions. Both arms share the same training examples, token inputs, trainable initialization and optimizer schedule. Only the root decision is learned; the implementation does not train a new backbone architecture or an unrestricted multi-step policy. See the [method](docs/METHOD.md), [formal protocol](formal/README.md) and [runtime guide](docs/ASCEND_RUNTIME.md) for details.

## Quick start

> **CPU vs. NPU.** CPU execution is provided solely to help users verify the project, its mathematical implementation, archived results and integration paths. Full model post-training and accelerator experiments require a user-provisioned Ascend NPU environment; Noesis does not provide NPU hardware, drivers, CANN, or pretrained model weights.

### Environment and dependencies

| Component | CPU verification | Ascend model training and evaluation |
|---|---|---|
| Operating system | Linux; Bash; Python 3.11+ (CI uses 3.12) | Linux; Bash; Python 3.11 |
| Hardware | CPU; no accelerator or pretrained weights required | One visible Ascend NPU; reference experiments validated on 910B2 |
| Native runtime | `libseccomp.so.2` for isolated execution (Debian/Ubuntu: `libseccomp2`) | Compatible Ascend driver, firmware and CANN toolkit; `libseccomp.so.2`; `flock` (util-linux) |
| PyTorch | Not required for offline/NumPy checks; CPU model integration uses `torch==2.7.1` | Provider-installed `torch==2.9.0+cpu` and `torch_npu==2.9.0` for exact formal reproduction |
| Model libraries | Optional model fixture: Transformers 5.3.0, PEFT 0.18.1, Accelerate >= 0.30, Safetensors >= 0.4.3 | Transformers 5.3.0, PEFT 0.18.1, Accelerate 1.12.0, Hugging Face Hub 1.33.0, Tokenizers 0.22.2, fsspec[http] 2025.3.0, Safetensors >= 0.4.3 |
| Numerical verification | NumPy >= 1.24, SciPy >= 1.11, scikit-learn >= 1.3 | NumPy and the provider's compatible native dependencies; the optional CANN 8.5 overlay uses the pinned inventory in `infrastructure/cann85-dependencies.json` |
| Storage | Writable checkout and run directory | Local immutable model snapshots, writable runtime and experiment directories, capacity for model weights, LoRA adapters and logs |

The package's Python extras are declared in [`pyproject.toml`](pyproject.toml). The full Python requirements are listed in [`requirements.txt`](requirements.txt), and accelerator-side pins in [`infrastructure/requirements-ascend.txt`](infrastructure/requirements-ascend.txt). The bootstrap preserves the provider's native Torch/Torch-NPU installation; do not upgrade or replace it through a generic pip installation. The reference is a single-device configuration, not a validated minimum memory specification or a claim of compatibility across every Ascend model.

### 1. Verify the release (no accelerator or model weights required)

```bash
git clone https://github.com/brucewang123456789/Noesis.git
cd Noesis
bash run.sh check
```

Requires Linux, Bash and Python 3.11+. Success is reported as `EVIDENCE_GUIDED_POST_TRAINING_RELEASE_CHECK_PASS`.

### 2. Execute the CPU reference

```bash
# Debian/Ubuntu hosts, if not already installed:
sudo apt-get install -y python3-venv libseccomp2

python3 -m venv .venv-cpu
source .venv-cpu/bin/activate
python -m pip install ".[cpu]"
bash run.sh cpu --live
```

The CPU reference runs the exact planner, matched three-seed policy learning, and independent execution replay. New outputs are written under `runs/`.

To additionally verify the real model-scoring, loss-gradient and LoRA update path on a tiny, randomly initialized CPU model:

```bash
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.7.1
python -m pip install ".[model]"
python -B tests/evidence_value_model_cpu.py
```

These checks validate implementation behavior, not the reported 7B NPU training results.

### 3. Prepare an Ascend runtime

The verified reference environment is Python 3.11, PyTorch 2.9.0+cpu, torch_npu 2.9.0, Transformers 5.3.0 and PEFT 0.18.1 on Ascend 910B2. Users must provision their own driver/CANN-compatible NPU host and select its Python interpreter (not the CPU verification venv). Confirm the device is available before installing the Python dependencies.

```bash
# Check the user-provisioned accelerator and expose one logical device.
npu-smi info
export ASCEND_RT_VISIBLE_DEVICES=0

```

Choose one of the following routes.

**Option A: reuse a previously verified runtime and its locked model.**

```bash
bash run.sh preflight --reuse-root /path/to/verified-project
```

**Option B: prepare a fresh isolated environment on a compatible provider image.**

```bash
PYTHON_BIN=/path/to/provider/python3.11 bash run.sh bootstrap --install
# On CANN 8.5 hosts that require the documented dependency overlay,
# append --cann85-overlay to the bootstrap command above.
# An explicit pip mirror can be selected with --index-url.

# Lock a local Qwen reference snapshot.
bash run.sh model --model-path /path/to/pinned/snapshot
# Or explicitly acquire the pinned snapshot:
# bash run.sh model --download

# Run the preserved preflight with the newly prepared profile and model lock.
bash run.sh preflight --runtime-profile runtime/profile.json \
  --model-lock models/models.lock.json
```

Reuse does not modify the existing environment or download checkpoints. A fresh setup creates an isolated virtual environment and writes `runtime/profile.json` only after real NPU BF16 operator and gradient checks pass (`STANDALONE_ASCEND_RUNTIME_READY`). For this fresh setup route, the preflight uses that successful profile and a SHA-256-verified checkpoint lock. See [Ascend runtime preparation](docs/ASCEND_RUNTIME.md) for model locking, CANN overlays, and compatibility requirements.

### 4. Reproduce the formal experiment

```bash
# Reuse the verified runtime containing both locked reference models.
bash run_formal.sh --reuse-root /path/to/verified-project

# Alternatively, use a successfully bootstrapped runtime and a two-model lock.
# Do not execute both commands unless two independent studies are intended.
# bash run_formal.sh --runtime-profile runtime/profile.json \
#   --model-lock /path/to/two-model-lock.json
```

Both reference backbones must be present in the verified model lock. Each entry records its repository, exact revision, absolute local snapshot path and per-file SHA-256 digests. The historical revisions are:

| Model | Repository | Reference revision |
|---|---|---|
| Olmo-Hybrid-Instruct-SFT-7B | `allenai/Olmo-Hybrid-Instruct-SFT-7B` | `15ec262d91de5a2729e445a1c190c17573239a8a` |
| Qwen2.5-Coder-7B-Instruct | `Qwen/Qwen2.5-Coder-7B-Instruct` | `c03e6d358207e414f1eca0bb1891e29f1db0e242` |

The Qwen model preparation command locks Qwen only. For exact formal reproduction, separately provision Olmo and verify both snapshots against the archived `identity.json` files under [`results/formal/`](results/formal/), using the corresponding keys `olmo-hybrid-7b` and `qwen25-coder-7b` in the combined model lock. The reference model weights are not distributed with Noesis. The formal launcher enforces the recorded Torch/Torch-NPU/Transformers/PEFT versions and a single visible NPU; a new accelerator configuration must pass its own hardware checks.

The launcher runs the fixed protocol for both 7B models with seeds 17, 29 and 43, evaluates the base, matched imitation and direct-regret arms, and reuses completed jobs only after validating their manifests. See [formal protocol](formal/README.md) and [data reproduction](docs/REPRODUCE_DATA.md).

## Model and accelerator support

| Configuration | Validated coverage |
|---|---|
| Accelerator | Single Ascend 910B2; other configurations require validation |
| Reference backbones | Olmo-Hybrid-Instruct-SFT-7B, Qwen2.5-Coder-7B-Instruct |
| Parameter-efficient training | Frozen backbone; LoRA rank 8, alpha 16, q/v projections |
| Formal matrix | Two 7B backbones × three seeds × three evaluation arms; 12 matched adapter trainings |
| CPU reference | Exact planner, NumPy policy, independent execution replay, small-model integration |

Additional hardware or models require their own loading, tokenizer, target-module and operator checks. Multi-NPU scaling and unrestricted architecture compatibility have not been established.

## Experimental results

The confirmatory evaluation comprises 64 independent pairs constructed from 128 previously unseen MBPP source programs. Source IDs and normalized AST fingerprints are excluded from the prior source universe. The results concern decision value on controlled evidence-acquisition tasks, not standard MBPP code-generation accuracy.

| Backbone | Arm | Expected net utility | Greedy net utility | Mean regret |
|---|---|---:|---:|---:|
| Olmo-Hybrid-7B | Base | 0.106417 | 0.168691 | 0.111104 |
| | Matched imitation | 0.113694 | 0.171532 | 0.103828 |
| | Direct regret | **0.158152** | **0.171731** | **0.059370** |
| Qwen2.5-Coder-7B | Base | 0.107447 | 0.131095 | 0.110075 |
| | Matched imitation | 0.108985 | 0.141077 | 0.108537 |
| | Direct regret | **0.135401** | **0.165858** | **0.082120** |
| Pooled | Base | 0.106932 | 0.149893 | 0.110590 |
| | Matched imitation | 0.111339 | 0.156305 | 0.106182 |
| | Direct regret | **0.146777** | **0.168794** | **0.070745** |

All six planned model-seed groups completed and the prespecified confirmatory criteria were satisfied. Against matched imitation, pooled expected net utility increases by 31.83% and mean regret decreases by 33.37%. Across the six direct-regret runs, 864 execution-audit trajectories yielded 516 verified nominations and zero erroneous accepts. These are controlled-domain observations, not guarantees of unrestricted safety.

The [formal evidence](results/formal/) and immutable original archive (`provenance/original_results.zip`) retain per-source outcomes, all 648 optimizer updates, 2,592 runtime audit trajectories, model identities, source binding and statistics. Twelve LoRA adapter file hashes are recorded; adapter binaries and pretrained model weights are not bundled in that archive.

To independently recompute the archived results and compare the manuscript tables:

```bash
python3 -B tools/verify_formal_evidence.py
python3 -B tools/verify_paper_results.py
```

See [paper-to-evidence mapping](docs/PAPER_EVIDENCE.md) and the [weight provenance report](Weight_Provenance_Report.md).

## Repository layout

```text
src/evidence_value/    Exact planner, data, model policy and runtime
formal/                Frozen confirmatory data, protocol and source manifest
infrastructure/        Ascend runtime locks and compatibility profile
tools/                 Bootstrap, model locking, launcher and evidence tools
tests/                 Offline and CPU integration checks
results/cpu/           Original mathematical and CPU experiment records
results/npu_preflight/ Original single-model NPU feasibility records
results/formal/        Original formal results and run manifests
results/paper_tables/  Derived table and figure data
provenance/            Immutable original source and result ZIPs
reference/             Historical, immutable preflight provenance
docs/                  Method, runtime and data-reproduction documentation
run.sh                 Offline checks, CPU and preflight entry point
run_formal.sh          Confirmatory dual-model experimental pipeline
run_verified.sh        Preserved successful preflight launcher
```

## Reproducibility

The repository separates operational tests from empirical results.

| Check | Command |
|---|---|
| Release integrity and archived-result checks | `bash run.sh check` |
| CPU mathematical, policy and execution tests | `bash run.sh cpu --live` |
| Small-model integration suite | `python -B tests/evidence_value_model_cpu.py` |
| Formal archive statistical replay | `python3 -B tools/verify_formal_evidence.py` |
| Archive receipt negative tests | `python3 -B tests/test_evidence_archive_integrity.py` |
| Paper-table verification | `python3 -B tools/verify_paper_results.py` |
| Reference NPU preflight | `bash run.sh preflight --reuse-root /path/to/verified-project` |
| Confirmatory NPU study | `bash run_formal.sh --reuse-root /path/to/verified-project` |

The distributed source retains the successful formal protocol and training implementation. The historical run's 153-file source manifest, supervision and protocol are bound to the original formal results; the 169 archived result entries are independently hash-verifiable. The CI workflow runs offline, CPU, small-model and formal-evidence checks; these do not substitute for accelerator validation. Results depend on the pinned model revision, tokenizer, runtime and evaluation protocol.

## Documentation

| Guide | Description |
|---|---|
| [Architecture generator](tools/draw_architecture.py) | Deterministic vector diagram source |
| [Mathematical method](docs/METHOD.md) | Decision values, regret objective and runtime semantics |
| [Ascend runtime](docs/ASCEND_RUNTIME.md) | Verified environment reuse, isolated preparation and model locking |
| [Formal protocol](formal/README.md) | Matched study design, execution and statistical interpretation |
| [Data reproduction](docs/REPRODUCE_DATA.md) | Source selection and reproducible supervision |
| [Validation guide](docs/VALIDATION.md) | CPU, model and archive checks |
| [Archived results](results/README.md) | Original CPU and NPU preflight evidence |
| [Runtime provenance](infrastructure/REFERENCE.md) | Public training infrastructure and preserved reference artifact |
| [Data attribution](DATA_LICENSE.md) | Third-party data license and attribution |

## Why Ascend support matters

Noesis is built around the principle that access to advanced AI should not depend on the discretion of a single institution or hardware ecosystem. Adapting the post-training stack to Ascend 910B is a concrete engineering step toward greater choice in compute infrastructure. Hardware compatibility is not an endorsement of the hardware vendor, nor does it confer any right to the project's intellectual property.

Concentrated power is a structural risk, regardless of who holds it. A durable technical ecosystem should rely on competing capabilities, independently verifiable mechanisms, and meaningful checks on institutional power rather than the presumed virtue of any particular organization. Competition and mutual accountability can create stronger incentives for advanced AI to serve people. We regard these principles as essential to exploring a future in which humans and artificial superintelligence can coexist.

## Licensing policy

<p align="center">
  <img src="assets/anthropic-excluded.png" alt="Anthropic corporate use excluded" width="172">
  &nbsp;&nbsp;
  <img src="assets/huawei-excluded.png" alt="Huawei corporate use excluded" width="172">
</p>

The intended distribution policy for Noesis's original, project-owned contributions is to make them available to eligible individuals and organizations worldwide, **excluding Anthropic and Huawei in their corporate capacities**, including use on their behalf. Individual developers are not excluded merely for using Ascend hardware or working with its software ecosystem.

The project license for eligible original contributions is MITNC-1.0. The policy also proposes a separate Huawei corporate-use exclusion, which applies only if adopted in operative license terms. The operative [LICENSE](LICENSE) and any applicable additional terms govern all permissions; this README is a statement of policy, not an independent license grant. Existing rights in previously licensed material and third-party components are not altered by the project policy; see [historical Apache-2.0 terms](licenses/Apache-2.0.txt) and [data attribution](DATA_LICENSE.md). Such entity-specific restrictions make the licensing model source-available rather than an OSI-approved open-source license.

The company marks above are used solely to identify the entities addressed by the policy. This project is not affiliated with or endorsed by either company.

For inherited engineering provenance and third-party attribution, see [NOTICE](NOTICE) and the [data attribution](DATA_LICENSE.md).

