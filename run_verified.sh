#!/usr/bin/env bash
# A separate opt-in single-card strategy; never starts a different strategy.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"
export PYTHONPATH="$ROOT/src${PYTHONPATH:+:$PYTHONPATH}" PYTHONDONTWRITEBYTECODE=1
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1 PYTHONUNBUFFERED=1 OMP_NUM_THREADS=2
py=${PYTHON:-python3}

mode=${1:-check}
if [[ $# -gt 0 ]]; then shift; fi
case "$mode" in
 check)
   "$py" -B tools/check.py
   ;;
 cpu)
   "$py" -B tools/evidence_value_cpu.py "$@"
   ;;
 preflight|replication)
   # User selects a local, locked model and a correctly installed CANN/PyTorch environment.
   # This command does NOT modify either the base model or any existing run.
   for f in /usr/local/Ascend/cann/set_env.sh /usr/local/Ascend/ascend-toolkit/set_env.sh /usr/local/Ascend/ascend-toolkit/latest/set_env.sh; do
     if [[ -f "$f" ]]; then set +u; source "$f"; set -u; break; fi
   done
   export ASCEND_RT_VISIBLE_DEVICES="${ASCEND_RT_VISIBLE_DEVICES:-0}"
   outroot=${EVIDENCE_VALUE_RUNS:-"$ROOT/runs"}
   mkdir -p "$outroot"
   exec 9>"$outroot/.lock"
   flock -n 9 || { echo "Another EvidenceValue run is active"; exit 2; }
   out=$(mktemp -d "$outroot/$mode-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")
   cp MANIFEST.json "$out/source_manifest.json"
   sha256sum MANIFEST.json | cut -d' ' -f1 > "$out/release_manifest.sha256"
   # Preserve console and partial evidence even on failure.
   set +e
   (
     set -e
     "$py" -B tools/check.py --integrity-only
     "$py" -B -m evidence_value.policy_data
     "$py" -c 'import torch,torch_npu,transformers,peft; assert transformers.__version__=="5.3.0" and torch.npu.device_count()==1; x=torch.ones((16,16),device="npu:0",dtype=torch.bfloat16); assert float((x@x)[0,0])==16; print("ENV_READY",torch.__version__,torch_npu.__version__,transformers.__version__,peft.__version__,torch.npu.get_device_name(0))'
     "$py" -B -u -m evidence_value.train "$@" --output "$out" --stage "$mode"
   ) 2>&1 | tee "$out/console.log"
   rc=${PIPESTATUS[0]}
   "$py" -B tools/evidence_value_pack.py "$out" "$rc" || exit 3
   exit "$rc"
   ;;
 *) echo "Usage: $0 {check|cpu|preflight|replication} [options]" >&2; exit 2 ;;
esac
