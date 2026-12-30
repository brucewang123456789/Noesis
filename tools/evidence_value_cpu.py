"""Run mathematical and matched-training reference in an isolated writable directory."""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from evidence_value import __path__ as package

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--live',action='store_true',help='Re-execute the archived NPU-selected root decisions on the controlled world panel')
    ap.add_argument('--output',type=Path,help='New output directory (default: tests/_artifacts/evidence_value)')
    args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]
    if args.output:
        out=args.output.resolve()
        out.mkdir(parents=True,exist_ok=False)
    else:
        base=root/'runs'
        base.mkdir(parents=True,exist_ok=True)
        out=Path(tempfile.mkdtemp(prefix='cpu-',dir=base))
    for f in Path(package[0]).glob('*'):
        if f.suffix in ('.json','.npz'): shutil.copy2(f,out/f.name)
    env=dict(os.environ,PYTHONPATH=str(root/'src'),PYTHONDONTWRITEBYTECODE='1')
    for module in ('math_check','regret_learning','learned_check'):
        subprocess.run([sys.executable,'-B','-m','evidence_value.'+module],
                       cwd=out,env=env,check=True)
    if args.live:
        import json
        from evidence_value.core import probe
        from evidence_value.live_audit import verify
        from evidence_value.policy_data import loadsplit
        probe()
        recorded=root/'results/npu_preflight'
        rows=json.loads((recorded/'regret/rows.json').read_text())
        report=verify(out,rows,loadsplit('heldout'))
        assert report==json.loads((recorded/'live_audit_summary.json').read_text())
        assert json.loads((out/'live_audit_rows.json').read_text())==json.loads((recorded/'live_audit_rows.json').read_text())
        print('LIVE_EXECUTION_REPLAY_EXACT_PASS',report)
    print('EVIDENCE_VALUE_CPU_PASS',out)
if __name__=='__main__': main()
