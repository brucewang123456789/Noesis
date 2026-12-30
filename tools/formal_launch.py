"""Reuse the successful runtime and invoke the formal study with CANN sourced."""
import argparse,os,subprocess,sys,time
from pathlib import Path
from runtime_profile import ROOT,verified_reuse,from_profile,direct_python,require
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--reuse-root');g.add_argument('--runtime-profile');g.add_argument('--python')
    ap.add_argument('--model-lock');ap.add_argument('--run-dir')
    a=ap.parse_args()
    rt=verified_reuse(a.reuse_root) if a.reuse_root else from_profile(a.runtime_profile) if a.runtime_profile else direct_python(a.python)
    lock=Path(a.model_lock).resolve() if a.model_lock else rt.model_lock
    require(lock is not None and lock.is_file(),'Model lock absent')
    run=Path(a.run_dir).resolve() if a.run_dir else ROOT/'runs'/('formal-'+time.strftime('%Y%m%dT%H%M%SZ',time.gmtime()))
    print("FORMAL_RUN_DIRECTORY",run,flush=True)
    env=rt.environment()
    env['PYTHONPATH']=str(ROOT/'src')+os.pathsep+env.get('PYTHONPATH','')
    # CANN is sourced in this subprocess exactly as in the reference launcher.
    return subprocess.call(['bash',str(ROOT/'tools/formal_cann.sh'),str(rt.python),str(ROOT/'tools/formal_run.py'),'--model-lock',str(lock),'--run-dir',str(run)],cwd=ROOT,env=env)
if __name__=='__main__':sys.exit(main())
