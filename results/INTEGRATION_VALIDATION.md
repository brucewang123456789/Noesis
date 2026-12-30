# Independent integration validation

Status: **LOCAL_INTEGRATION_PASS**. The tests below were executed from a fresh
unpacked source archive, with no pre-existing project files needed.

| Check | Result |
|---|---|
| Exact Bellman vs exhaustive recursion | 540 cases passed |
| Robust prior corner checks | 196,236 passed |
| Frozen action labels and feature values | 1,597 reconstructed exactly |
| Actual CPU direct-regret/imitation training, seeds 17/29/43 | All train and evaluation JSON identical to the original |
| CPU learned-policy live replay | 24 source pairs matched |
| Recorded NPU evaluation rows | 72 recomputed |
| Real execution of original model-selected root trajectories | 132 observations/decisions/receipts matched exactly; 50 verified, 82 deferred, 0 rejected, 157 queries |
| Actual tiny Qwen2 + PEFT CPU forward / backward / update | Passed both objectives, identical initial weights, chunk and order checks |
| Clean source install / independent import | Passed |
| Archive fixture with adapter bytes | Passed |

The exact mathematical solver, execution worker, source panel, frozen
protocol and three supervision splits are byte-identical to the successful
NPU source archive. The model initialization, train loop, parameter hash,
evaluation and result aggregation functions match the original Python AST.
The shared model score and loss implementations have been exercised by a
real CPU model. The returned NPU run files are byte-preserved.

The integrated 7B NPU entrypoint itself still requires a hardware rerun.
No claim of bitwise 7B accelerator reproducibility or completed formal
multi-model training is made. The original NPU preflight actually passed
all seven gates. The public source package does not redistribute base
weights, proprietary credentials or prior experiment frameworks.
