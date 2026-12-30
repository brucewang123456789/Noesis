"""Verify the release manifest, syntax, frozen protocol and archival records."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--integrity-only',action='store_true')
    args=ap.parse_args()
    if sys.flags.optimize or sys.version_info<(3,11):
        raise SystemExit('Use Python 3.11+ without -O')
    manifest=json.loads((ROOT/'MANIFEST.json').read_text())
    for name,expected in manifest.items():
        p=ROOT/name
        if p.is_symlink() or p.resolve()!=p or not p.is_file():
            raise RuntimeError('Invalid source path: '+name)
        if hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
            raise RuntimeError('Source hash mismatch: '+name)
        if name.endswith('.py'):compile(p.read_bytes(),name,'exec')
        if name.endswith('.sh'):subprocess.run(['bash','-n',str(p)],check=True)
    print('SOURCE_INTEGRITY_PASS',len(manifest),flush=True)
    if not args.integrity_only:
        env=dict(os.environ,PYTHONPATH=str(ROOT/'src'),PYTHONDONTWRITEBYTECODE='1')
        subprocess.run([sys.executable,'-B',str(ROOT/'tests/evidence_value_offline.py')],cwd=ROOT,env=env,check=True)
        print('EVIDENCE_GUIDED_POST_TRAINING_RELEASE_CHECK_PASS',flush=True)

if __name__=='__main__':main()
