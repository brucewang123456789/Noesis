# Evidence-Guided Post-Training with Runtime Verification: infrastructure integration

**LOCAL_COMPLETE_INFRASTRUCTURE_INTEGRATION_PASS**

The preceding independent source package was used as the immutable base.
37 files in its algorithm/data directory and 111 previous
release files in total (including the relocated original application launcher)
are byte-identical. Only the README documentation and the outer entrypoint
were revised. New infrastructure supplies verified-runtime reuse, a fresh
isolated CANN-compatible preparation route, exact reference model identity,
and integration checks. The exact successful 194 KiB preflight source archive
is retained separately for original-source reproduction; no failed strategy
from earlier experiments is included or imported.

| Local check | Result |
|---|---|
| Verification after fresh ZIP extraction | PASS |
| Existing runtime selection / failed-profile rejection / model lock / dispatch | 4 tests PASS |
| Exact supervision reconstruction | 1,597 PASS |
| Bellman/exhaustive and robust prior checks | 540 and 196,236 PASS |
| Matched training in three seeds, full CPU result JSON | Identical to original |
| Learned policy replay | 24 source pairs PASS |
| NPU historical row recomputation | 72 rows PASS |
| Actual independent replay of saved NPU root decisions | 132 trajectories identical, 50 verified, 82 deferred, 0 rejected |
| Actual tiny HF Qwen2/PEFT forward, backward and update | PASS |
| Independent wheel/data installation | PASS |

For the same accelerator environment, use the original verified runtime
via the new read-only resolver. Native bootstrap and the merged 7B NPU
preflight are pending actual hardware execution. Neither this integration
nor the archived preflight is a completed formal multi-model experiment.
No guarantee is made that device kernels are bitwise deterministic.
