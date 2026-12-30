"""Resolve the validated immutable Qwen checkpoint. Offline by default."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ROOT / "src/evidence_value/qwen_reference_model.json"
REPO = "Qwen/Qwen2.5-Coder-7B-Instruct"
SLUG = "qwen25-coder-7b"


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def inventory(path):
    path = Path(path)
    if not path.is_dir():
        raise ValueError("Model snapshot is absent: " + str(path))
    return {str(p.relative_to(path)): digest(p) for p in sorted(path.rglob("*")) if p.is_file()}


def reference():
    return json.loads(REFERENCE.read_text())


def verify_reference(path, expected=None):
    expected = reference() if expected is None else expected
    got = inventory(path)
    missing = sorted(set(expected["files"]) - set(got))
    extra = sorted(set(got) - set(expected["files"]))
    bad = sorted(k for k in expected["files"].keys() & got.keys() if got[k] != expected["files"][k])
    if missing or extra or bad:
        raise ValueError(f"Snapshot identity mismatch: missing={missing}, extra={extra}, changed={bad}")
    return got


def atomic_lock(lock, entry):
    lock=Path(lock)
    lock.parent.mkdir(parents=True,exist_ok=True)
    old=json.loads(lock.read_text()) if lock.exists() else {}
    if SLUG in old:
        previous=old[SLUG]
        # Permit relocation of exactly the same bytes, never replace another model.
        if any(previous.get(k)!=entry[k] for k in ("repo","revision","files")):
            raise ValueError("Existing model lock is bound to different bytes")
    old[SLUG]=entry
    tmp=lock.with_suffix(".tmp")
    tmp.write_text(json.dumps(old,indent=2)+"\n",encoding="utf-8")
    tmp.replace(lock)


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--model-path",type=Path,help="Existing exact local snapshot (no HF import required)")
    ap.add_argument("--cache",type=Path,default=ROOT/"models/hf")
    ap.add_argument("--lock",type=Path,default=ROOT/"models/models.lock.json")
    ap.add_argument("--download",action="store_true",help="Explicitly allow network acquisition of only the pinned checkpoint")
    args=ap.parse_args(argv)
    ref=reference()
    if args.model_path:
        if args.download:
            ap.error("--model-path and --download are mutually exclusive")
        path=args.model_path.expanduser().resolve()
    else:
        # Direct cache lookup avoids requiring a client library for already available bytes.
        path=(args.cache.expanduser().resolve()/("models--"+REPO.replace("/","--"))/"snapshots"/ref["revision"])
        if not path.is_dir() or args.download:
            from huggingface_hub import snapshot_download
            path=Path(snapshot_download(repo_id=REPO,revision=ref["revision"],cache_dir=str(args.cache.resolve()),
                allow_patterns=sorted(ref["files"]),local_files_only=not args.download)).resolve()
    got=verify_reference(path,ref)
    atomic_lock(args.lock.expanduser().resolve(),dict(repo=REPO,revision=ref["revision"],path=str(path),files=got))
    print("REFERENCE_MODEL_LOCK_PASS",SLUG,ref["revision"],len(got),flush=True)

if __name__=="__main__":
    try: main()
    except (RuntimeError,ValueError,OSError) as e: sys.exit(str(e))
