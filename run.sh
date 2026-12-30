#!/usr/bin/env bash
# Standalone front door. The successful application launcher remains unchanged.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"
mode=${1:-check}
if [[ $# -gt 0 ]]; then shift; fi
case "$mode" in
 check) bash "$ROOT/run_verified.sh" check "$@"; exec "${PYTHON:-python3}" -B "$ROOT/tests/test_infrastructure.py" ;;
 cpu) exec bash "$ROOT/run_verified.sh" "$mode" "$@" ;;
 preflight|replication) exec "${LAUNCH_PYTHON:-python3}" "$ROOT/tools/launch.py" "$mode" "$@" ;;
 bootstrap) exec bash "$ROOT/tools/bootstrap_ascend.sh" "$@" ;;
 model) exec "${LAUNCH_PYTHON:-python3}" "$ROOT/tools/model_launch.py" "$@" ;;
 help|-h|--help)
   echo "Usage: bash run.sh {check|cpu|bootstrap|model|preflight|replication}"
   echo "Use --reuse-root for a previously verified Ascend runtime."
   ;;
 *) echo "Unknown command: $mode" >&2; exit 2 ;;
esac
