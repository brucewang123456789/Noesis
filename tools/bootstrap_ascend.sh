#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
# Source host CANN just like the original validated runner. Never install drivers.
found=0
for f in /usr/local/Ascend/cann/set_env.sh /usr/local/Ascend/ascend-toolkit/set_env.sh /usr/local/Ascend/ascend-toolkit/latest/set_env.sh; do
  if [[ -f "$f" ]]; then set +u; source "$f"; set -u; found=1; break; fi
done
if [[ $found == 0 && -z "${ASCEND_HOME_PATH:-}" ]]; then
  echo "CANN environment not found; select a compatible Ascend host." >&2
  exit 2
fi
export ASCEND_RT_VISIBLE_DEVICES="${ASCEND_RT_VISIBLE_DEVICES:-0}" PYTHONNOUSERSITE=1
exec "${PYTHON_BIN:-python3}" "$ROOT/tools/bootstrap_ascend.py" "$@"
