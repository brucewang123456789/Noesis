"""Create an isolated runtime, keeping preinstalled Ascend Torch read-only.

Explicit --install permits downloading the fixed public Python dependencies.
Use the verified-reuse path instead for the already successful NPU environment.
"""
import argparse
import importlib.metadata as md
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from runtime_profile import ROOT, dump_json, require, Runtime


def execute(args, env=None):
    return subprocess.run([str(x) for x in args],env=env,check=True)


def host_identity():
    # Packaging metadata is read without importing native libraries at this stage.
    require(sys.version_info[:2]==(3,11),"Run bootstrap with the provider's Python 3.11")
    versions={name:md.version(name) for name in ("torch","torch-npu")}
    require(all(v.split("+")[0].startswith("2.9.") for v in versions.values()),"Expected provider-installed Torch 2.9 and torch-npu 2.9")
    locations={name:str(Path(md.distribution(name).locate_file("")).resolve()) for name in versions}
    return versions,locations


def verify_inherited(py,expected,locations,env=None):
    command="""import json,importlib.metadata as m,pathlib
print(json.dumps({n:[m.version(n),str(pathlib.Path(m.distribution(n).locate_file('')).resolve())] for n in ('torch','torch-npu')}))"""
    raw=subprocess.check_output([str(py),"-c",command],env=env,text=True)
    got=json.loads(raw)
    require(all(got[k]==[expected[k],locations[k]] for k in expected),"Accelerator packages would be replaced or shadowed")


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--install",action="store_true",help="Create a new venv and install pinned public dependencies")
    ap.add_argument("--cann85-overlay",action="store_true",help="Install the validated CANN 8.5 compatibility dependency pins into an isolated overlay")
    ap.add_argument("--index-url",help="Explicit package mirror (defaults to pip configuration)")
    ap.add_argument("--profile",type=Path,default=ROOT/"runtime/profile.json")
    ap.add_argument("--model-lock",type=Path)
    args=ap.parse_args(argv)
    require(args.install,"Bootstrap installs only when explicitly requested with --install; use --reuse-root for an existing successful environment")
    versions,locations=host_identity()
    args.profile=args.profile.expanduser().resolve()
    require(not args.profile.exists(),"Runtime profile already exists; use it or choose a different --profile")
    work=args.profile.parent
    work.mkdir(parents=True,exist_ok=True)
    staging=Path(tempfile.mkdtemp(prefix="ascend-",dir=work))
    envdir=staging/"venv"
    execute([sys.executable,"-m","venv","--system-site-packages",str(envdir)])
    py=envdir/"bin/python"
    pkg=next((envdir/"lib").glob("python*/site-packages"))
    host_paths=sorted({str(Path(p).resolve()) for p in sys.path if p and ("site-packages" in p or "dist-packages" in p) and Path(p).is_dir()}|set(locations.values()))
    (pkg/"ascend-host.pth").write_text("\n".join(host_paths)+"\n",encoding="utf-8")
    constraint=staging/"host-constraints.txt"
    constraint.write_text("\n".join(f"{k}=={v}" for k,v in versions.items())+"\n")
    verify_inherited(py,versions,locations)
    pip=[py,"-m","pip","install","--disable-pip-version-check","--only-binary=:all:"]
    if args.index_url: pip+=["--index-url",args.index_url]
    execute([*pip,"-r",ROOT/"infrastructure/requirements-ascend.txt","-c",constraint])
    verify_inherited(py,versions,locations)
    overlay=None
    if args.cann85_overlay:
        # Same reviewed candidates as the historical CANN 8.5 overlay; no host writes.
        overlay=staging/"python-overlay"
        overlay.mkdir()
        dep=json.loads((ROOT/"infrastructure/cann85-dependencies.json").read_text())
        # Pins are generic public wheels; the native torch packages are never targets.
        execute([*pip,"--no-deps","--target",overlay,*[x[3] for x in dep]])
    rt=Runtime(py,overlay,(pkg,),args.model_lock.expanduser().resolve() if args.model_lock else None,"prepared-profile")
    env=rt.environment()
    verify_inherited(py,versions,locations,env)
    if overlay:
        names=[x[1] for x in dep]
        execute([py,"-c","import importlib,sys; [importlib.import_module(n) for n in sys.argv[1:]]",*names],env=env)
    report=staging/"operator_report.json"
    execute([py,ROOT/"tools/ascend_probe.py",report],env=env)
    require(report.is_file(),"Missing operator proof")
    dump_json(args.profile,dict(status="PASSED",python=str(py),overlay=str(overlay) if overlay else None,
        extra_paths=[str(pkg)],model_lock=str(rt.model_lock) if rt.model_lock else None,
        host_versions=versions,host_locations=locations,operator_report=json.loads(report.read_text())))
    print("STANDALONE_ASCEND_RUNTIME_READY",args.profile,flush=True)

if __name__=="__main__":
    try: main()
    except (RuntimeError,ValueError,OSError,md.PackageNotFoundError) as exc: sys.exit(str(exc))
