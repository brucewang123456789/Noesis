#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")" && pwd)
cd "$ROOT"
# Integrity check before touching accelerator
python3 -B tools/check.py --integrity-only
mkdir -p runs
exec 9>runs/.lock
flock -n 9 || { echo "Another experiment is running"; exit 2; }
exec "${LAUNCH_PYTHON:-python3}" "$ROOT/tools/formal_launch.py" "$@"
