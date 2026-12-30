"""Use a prepared runtime for pinned model acquisition, without modifying it."""
import os
import subprocess
import sys
from runtime_profile import ROOT,from_profile,direct_python


def main():
    profile=ROOT/"runtime/profile.json"
    if os.environ.get("PYTHON"):
        rt=direct_python(os.environ["PYTHON"])
    elif profile.is_file():
        rt=from_profile(profile)
    else:
        rt=direct_python("python3")
    env=rt.environment()
    # Model acquisition is explicitly opt-in; training always overrides these
    # variables to offline, even after a download.
    if "--download" in sys.argv[1:]:
        env["HF_HUB_OFFLINE"]="0"
        env["TRANSFORMERS_OFFLINE"]="0"
        env["MODEL_OFFLINE"]="0"
    return subprocess.call([str(rt.python),str(ROOT/"tools/prepare_model.py"),*sys.argv[1:]],env=env,cwd=ROOT)

if __name__=="__main__":sys.exit(main())
