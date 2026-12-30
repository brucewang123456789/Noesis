# Noesis

![Ascend 910B](https://img.shields.io/badge/Accelerator-Ascend%20910B-0052CC)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/Training-PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![PEFT](https://img.shields.io/badge/Post--training-LoRA-6D28D9)
[![MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-555555)](LICENSE)

[Quick start](#quick-start) · [Core mechanisms](#core-mechanisms) · [Model support](#model-support) · [Validation](#validation-and-reproducibility) · [Licensing policy](#licensing-policy)

Noesis is an LLM post-training and evaluation framework adapted for Ascend NPUs. Built on the public PyTorch, Transformers and PEFT stack, it provides isolated accelerator runtime preparation, pinned model loading, parameter-efficient training, and independent execution verification. Its reference experiments were completed on a single Ascend 910B2. Noesis integrates evidence-guided post-training with runtime verification, teaching models to acquire useful evidence under finite budgets while preserving independent authority over the acceptance of their decisions.

## Highlights

- **Evidence-guided decision learning.** Optimize the expected decision value of acquiring evidence or stopping, rather than learning to reproduce evidence text or imitate one optimal action.
- **Direct expected-regret objective.** Supervise the complete legal action set with exact finite-budget action values. The loss penalizes the expected opportunity cost of a selected action.
- **Independent runtime verification.** Execute selected evidence queries externally, update the decision state from observed outcomes, and verify eligible terminal nominations before acceptance.
- **Ascend NPU adaptation.** Reuse a verified PyTorch, torch_npu and CANN environment, or prepare an isolated compatible runtime without replacing the host accelerator stack.
- **Matched post-training.** Train LoRA adapters with frozen backbones, preserving model identity, input tokens, initialization, optimizer schedule and evaluation conditions across the two training objectives.
- **Reproducible infrastructure.** Bind source code, frozen data, model revisions, training traces and evaluation records using SHA-256 manifests; retain original evidence without overwriting completed runs.

## Quick start

### 1. Verify the release

Extract the source distribution into an empty directory or use a clean checkout. Run the following commands from its root on Linux with Python 3.11+ and Bash.

```bash
bash run.sh check
```

This checks the shipped manifest, mathematical supervision, archived evidence and source-level integration without requiring model weights or an accelerator. Look for `EVIDENCE_GUIDED_POST_TRAINING_RELEASE_CHECK_PASS`.

### 2. Run the CPU reference

```bash
python3 -m pip install ".[cpu]"
bash run.sh cpu --live
```

The CPU reference exercises the exact planner, matched three-seed decision learning and independent execution replay. The worker requires Linux and `libseccomp.so.2`. New results are written under `runs/`.

### 3. Prepare the accelerator environment

The verified reference environment uses Python 3.11, PyTorch 2.9.0+cpu, torch_npu 2.9.0, Transformers 5.3.0 and PEFT 0.18.1 on Ascend 910B2. The host CANN and driver stack must be compatible with its Torch-NPU runtime.

```bash
# Reuse an already verified Ascend runtime and its locked model.
bash run.sh preflight --reuse-root /path/to/verified-project

# Alternatively, prepare an isolated runtime on a compatible provider image.
PYTHON_BIN=/path/to/provider/python3.11 bash run.sh bootstrap --install

# Lock a local Qwen reference snapshot.
bash run.sh model --model-path /path/to/pinned/snapshot
# To explicitly acquire the pinned snapshot instead:
# bash run.sh model --download
```

Reuse does not modify the existing environment or download model weights. Fresh setup retains the host accelerator packages and must pass a real NPU operator and gradient check. For the formal study, both reference backbones must be present in the verified model lock.

### 4. Run the formal experimental pipeline

```bash
bash run_formal.sh --reuse-root /path/to/verified-project
```

The formal launcher uses the frozen protocol and source-disjoint panel, evaluates both specified 7B models at seeds 17, 29 and 43, and records the base, matched imitation and direct-regret arms. The source and model identities are checked before training. A resumed run must preserve the same binding; completed jobs are reused only after manifest verification.

See the [runtime guide](docs/ASCEND_RUNTIME.md), [formal protocol](formal/README.md), and [data reproduction guide](docs/REPRODUCE_DATA.md) for environment preparation, model locks and resumption.

## Core mechanisms

The framework separates model-level decision learning from runtime-level evidence execution and acceptance.

```mermaid
flowchart TB
    subgraph T["Post-training"]
        direction TB
        A["Frozen decision tasks"] --> B["Exact finite-budget Bellman planner"]
        A --> C["Observable action features"]
        C --> D["Frozen LM + trainable LoRA"]
        D --> E["Action probability distribution"]
        B --> F["Expected decision-regret loss"]
        E --> F
        F -->|"Adapter update"| D
    end
    subgraph R["Runtime verification"]
        direction TB
        G["Observed state and legal actions"] --> H["Trained root-action scorer"]
        H --> I{"Selected root action"}
        I -->|"Acquire evidence"| J["Independent query executor"]
        J --> K["Belief update"]
        I -->|"Stop"| L["Risk-qualified terminal decision"]
        K --> P{"Exact continuation"}
        P -->|"Next query"| J
        P -->|"Stop"| L
        L -->|"Eligible nomination"| M["Independent verifier"]
        L -->|"Insufficient evidence"| N["Defer"]
        M -->|"Pass"| O["Accept verified nomination"]
        M -->|"Fail"| N
    end
    D -->|"Learned adapter"| H
```

### Evidence-guided decision modeling

Each task is represented by a finite hypothesis set, observable evidence, query costs and a remaining budget. A risk-qualified terminal decision can nominate a candidate or abstain. A finite-horizon Bellman planner evaluates the expected utility of each admissible query, including the value of subsequent evidence acquisition, and compares it with stopping. This captures cases in which two pieces of evidence are jointly valuable even when neither is individually sufficient.

### Direct expected decision-regret learning

An exact planner constructs action-value supervision over every legal root action. The model receives 14 observable decision features, including information available through at most two-step lookahead, and uses the Yes/No next-token logit difference to score each action. The logits are normalized over the legal action set.

```text
L = sum_a pi(a | s) * [max_b Q(s, b) - Q(s, a)]
```

The objective is the expected opportunity cost of the model's decision. It rewards probability mass assigned to actions with higher net decision value, rather than treating every non-optimal action as equally wrong. The comparison arm uses cross-entropy against the uniform distribution over optimal actions. Both arms share their training examples, initial trainable state, token inputs and optimization schedule.

Only the root action is learned; subsequent evidence choices use exact continuation. The current implementation does not train a new backbone architecture or learn an unrestricted multi-step policy.

### Runtime evidence execution and verification

The runtime executes the selected query independently of the model and updates the hypothesis distribution using the actual observation. A risk-qualified terminal action may nominate a candidate or defer. The nominee is checked by a separate verifier; nomination itself does not authorize acceptance. Observations outside the modeled hypothesis space trigger deferral.

This design assigns different responsibilities to the learned policy and the runtime: the policy proposes an evidence-acquisition action, while the runtime owns evidence execution, risk qualification and independent verification.

### Framework composition

| Component | Responsibility |
|---|---|
| Mathematical planner | Exact finite-budget action values and decision-regret supervision |
| Model policy | Observable-feature scoring and LoRA-based root-action learning |
| Runtime session | Query execution coordination, observation handling and exact continuation |
| Independent verifier | Evidence-based acceptance or deferral |
| Ascend infrastructure | Isolated runtime preparation, model locking and validated launch |
| Evaluation pipeline | Matched controls, source-disjoint testing and result provenance |

See the [mathematical method](docs/METHOD.md) and [formal protocol](formal/README.md) for the exact formulation and experimental boundaries.

## Model support

| Evaluation scope | Coverage |
|---|---|
| Ascend accelerator runs | Olmo-Hybrid-Instruct-SFT-7B and Qwen2.5-Coder-7B-Instruct |
| Post-training | LoRA with frozen model parameters; rank 8, alpha 16, query/value projections |
| Formal runs | Two 7B backbones × three seeds × three evaluation arms; 12 matched adapter trainings |
| CPU reference | Exact planner, NumPy policy, independent execution replay and small-model integration tests |

The formal study used a single Ascend 910B2. Additional models or accelerator configurations require their own loading, tokenizer, LoRA-target and operator validation. No multi-NPU scaling or unrestricted architecture-compatibility claim is made.

## Formal experimental results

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

## Validation and reproducibility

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

The distributed source retains the successful formal protocol and training implementation. The historical run's 153-file source manifest, supervision and protocol are bound to the original formal results; the 169 archived result entries are independently hash-verifiable. The supplied CI workflow defines offline, CPU, small-model and formal-evidence checks; these do not substitute for accelerator validation. Results depend on the pinned model revision, tokenizer, runtime and evaluation protocol.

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

## Documentation

| Guide | Description |
|---|---|
| [Mathematical method](docs/METHOD.md) | Decision values, regret objective and runtime semantics |
| [Ascend runtime](docs/ASCEND_RUNTIME.md) | Verified environment reuse, isolated preparation and model locking |
| [Formal protocol](formal/README.md) | Matched study design, execution and statistical interpretation |
| [Data reproduction](docs/REPRODUCE_DATA.md) | Source selection and reproducible supervision |
| [Validation guide](docs/VALIDATION.md) | CPU, model and archive checks |
| [Archived results](results/README.md) | Original CPU and NPU preflight evidence |
| [Runtime provenance](infrastructure/REFERENCE.md) | Public training infrastructure and preserved reference artifact |
| [Data attribution](DATA_LICENSE.md) | Third-party data license and attribution |
