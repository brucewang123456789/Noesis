"""Prepare a byte-identity model lock without contacting the network."""
import argparse
import hashlib
import json
from pathlib import Path
from evidence_value.core import load, dump, ROOT

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--slug',required=True)
    ap.add_argument('--repo',required=True)
    ap.add_argument('--revision',required=True)
    ap.add_argument('--model',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    path=args.model.resolve()
    if not path.is_dir() or not (path/'config.json').is_file(): ap.error('local model is incomplete')
    files={}
    for p in sorted(path.rglob('*')):
        if p.is_file():
            with p.open('rb') as f: files[str(p.relative_to(path))]=hashlib.file_digest(f,'sha256').hexdigest()
    if not any(n.endswith('.safetensors') for n in files): ap.error('no safetensors weights')
    if args.slug=='qwen25-coder-7b':
        ref=load(ROOT/'qwen_reference_model.json')
        if args.repo!='Qwen/Qwen2.5-Coder-7B-Instruct' or args.revision!=ref['revision'] or files!=ref['files']:
            ap.error('Qwen reference checkpoint does not match the validated original')
    records=load(args.output) if args.output.exists() else {}
    entry=dict(repo=args.repo,revision=args.revision,path=str(path),files=files)
    if args.slug in records and records[args.slug]!=entry: ap.error('existing lock entry differs; use a separate lock file')
    records[args.slug]=entry
    dump(args.output,records)
    print('MODEL_LOCK_VERIFIED',args.slug,len(files))
if __name__=='__main__': main()
