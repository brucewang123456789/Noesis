"""Select runtime and invoke the frozen, previously tested application launcher."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from runtime_profile import ROOT, direct_python, from_profile, verified_reuse, require


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode",choices=("preflight","replication"))
    group=ap.add_mutually_exclusive_group()
    group.add_argument("--reuse-root",help="Existing independently validated Ascend project root (read-only)")
    group.add_argument("--runtime-profile",help="Profile produced by tools/bootstrap_ascend.sh")
    group.add_argument("--python",help="Already prepared local accelerator Python")
    ap.add_argument("--model-lock")
    args, remainder=ap.parse_known_args(argv)
    if args.reuse_root:
        rt=verified_reuse(args.reuse_root)
    elif args.runtime_profile:
        rt=from_profile(args.runtime_profile)
    elif args.python or os.environ.get("PYTHON"):
        rt=direct_python(args.python or os.environ["PYTHON"])
    elif (ROOT/"runtime/profile.json").is_file():
        rt=from_profile(ROOT/"runtime/profile.json")
    else:
        rt=direct_python("python3")
    lock=Path(args.model_lock).expanduser().absolute() if args.model_lock else rt.model_lock
    if lock is None and (ROOT/"models/models.lock.json").is_file():
        lock=ROOT/"models/models.lock.json"
    require(lock is not None and lock.is_file(),"Specify --model-lock, reuse a proven runtime, or prepare the pinned model first")
    env=rt.environment()
    # Prohibit user options that could override the wrapper's output or stage.
    for token in remainder:
        require(token.split("=",1)[0] not in ("--output","--stage","--model-lock"),"Launcher owns output, stage and model lock")
    print("RUNTIME_SELECTED",rt.origin,flush=True)
    return subprocess.call(["bash",str(ROOT/"run_verified.sh"),args.mode,"--model-lock",str(lock),*remainder],
                           cwd=ROOT,env=env)

if __name__=="__main__":
    try: sys.exit(main())
    except RuntimeError as exc: sys.exit(str(exc))
