# Runtime provenance

The live reference preflight used the public stack on Ascend 910B2. Its
original, successful source ZIP is retained byte-for-byte under
`reference/` (SHA-256
`636d52d734c341e3711aed47ddb63c3ae8e8d84452893fa8a928f9123bb469af`).
It is a historical reproducibility artifact and is not imported by the
active project.

The CANN 8.5 dependency inventory and isolated overlay approach are carried
forward from the earlier successfully used Ascend runtime infrastructure.
The original operator probes validated BF16 depthwise Conv1d, backward and
common linear-attention operations. This standalone package incorporates
the runtime/model-lock *infrastructure*, not any of the older experiments,
model/repair strategies, TRL trainers or private framework.

CANN 8.5.0 dependency reference:
https://www.hiascend.com/doc_center/source/en/canncommercial/850/softwareinst/instg/instg_0045.html

For access to an existing verified environment, explicitly point the launcher
at that environment. It does not write to that checkout, replace its
packages or redownload its models. Other users can prepare a fresh isolated
venv on a compatible Ascend host and acquire the exact pinned checkpoint
using the included commands. The fresh setup path must itself be validated
on a real Ascend host; it is not a claim of new hardware acceptance.
