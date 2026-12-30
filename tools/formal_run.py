"""One-card formal matrix. Resume only verified completed jobs; never select by efficacy."""
import argparse,fcntl,hashlib,json,os,subprocess,sys,time,traceback,zipfile,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from evidence_value.core import load,dump,digest
from evidence_value.formal_data import validate_formal,formal_rows
from evidence_value.formal_analysis import aggregate
from formal_pack import pack
from runtime_profile import verified_reuse,from_profile,direct_python,require

def release_check():
    receipt=ROOT/'reference/verified_merged_preflight_results.zip'
    assert digest(receipt)=='f2654c720ab315ec257827858457bc1d4674b5b9cfd929444b773509eb7cf8d8'
    with zipfile.ZipFile(receipt) as z:
        assert z.testzip() is None
        s=json.loads(z.read('status.json'));assert s['status']=='PREFLIGHT_PASS' and all(s['gates'].values())
        m=json.loads(z.read('SHA256SUMS.json'))
        assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in m.items())
        original=json.loads(z.read('source_manifest.json'))
        # Original scientific core and runtime must be unchanged. New formal files are additive.
        # Published documentation and licensing metadata differ from the frozen
        # preflight distribution. Only these non-executable paths may be checked
        # against the immutable historical source ZIP. All executable and data
        # paths in the preflight manifest must match the active checkout.
        metadata = {'README.md', 'README_ZH.md', 'LICENSE', 'pyproject.toml',
                    '.github/workflows/ci.yml', 'results/README.md'}
        snapshot = ROOT/'provenance/original_source.zip'
        assert digest(snapshot)=='ac7840e6409e12213b6a9be3556e20676ed21ec40ba61f190442fc35a1b3c035'
        with zipfile.ZipFile(snapshot) as frozen:
            assert frozen.testzip() is None
            prefix = 'Evidence_Guided_Post_Training_Runtime_Verification_Formal/'
            for n,h in original.items():
                if n in metadata:
                    assert hashlib.sha256(frozen.read(prefix+n)).hexdigest()==h,n
                else:
                    assert digest(ROOT/n)==h,n
    print('VERIFIED_FROZEN_NPU_PREFLIGHT_SOURCE_BINDING_PASS',flush=True)

def logrun(cmd,env,log):
    with log.open('a',encoding='utf-8') as f:
        p=subprocess.Popen([str(x) for x in cmd],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
            text=True,errors='replace',bufsize=1,env=env,cwd=ROOT)
        for line in p.stdout:
            print(line,end='',flush=True);f.write(line);f.flush()
        return p.wait()

def files(folder):
    return {str(p.relative_to(folder)):digest(p) for p in sorted(folder.rglob('*'))
            if p.is_file() and not p.is_symlink() and p.name!='DONE.json'}

def verified_completed(folder):
    done=folder/'DONE.json'
    if not done.is_file():return False
    d=load(done)
    assert d==files(folder)
    assert load(folder/'status.json')['status']=='FORMAL_RUN_COMPLETE'
    return True

def npu_env():
    # CANN sourced in wrapper; launcher passes same old overlay and venv settings.
    env=dict(os.environ,PYTHONPATH=str(ROOT/'src')+os.pathsep+os.environ.get('PYTHONPATH',''),
      HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1',TOKENIZERS_PARALLELISM='false',
      PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1',OMP_NUM_THREADS='2')
    return env

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--model-lock',required=True)
    ap.add_argument('--run-dir',required=True)
    a=ap.parse_args()
    assert not sys.flags.optimize
    root=Path(a.run_dir).resolve();root.mkdir(parents=True,exist_ok=True)
    lockfile=Path(a.model_lock).resolve();lock=load(lockfile)
    protocol=load(ROOT/'formal/protocol.json')
    # Lock all model file identities and study sources before looking at model outcomes.
    modelids={}
    for c in protocol['models']:
        e=lock[c['slug']]
        assert e['repo']==c['repo'] and re.fullmatch('[0-9a-f]{40}',e['revision'])
        assert any(n.endswith('.safetensors') for n in e['files'])
        modelids[c['slug']]={k:e[k] for k in ('repo','revision','files')}
    ref=load(ROOT/'src/evidence_value/qwen_reference_model.json')
    assert modelids['qwen25-coder-7b']['revision']==ref['revision'] and modelids['qwen25-coder-7b']['files']==ref['files']
    binding=dict(study_sha=digest(ROOT/'formal/protocol.json'),data_sha=digest(ROOT/'formal/supervision_formal.json'),
        release_sha=digest(ROOT/'MANIFEST.json'),models=modelids)
    with (root/'run.lock').open('a') as fd:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        state=root/'study_binding.json'
        if state.exists():assert load(state)==binding,'Study definition/model identity changed; use a new run directory'
        else:
            dump(state,binding)
            dump(root/'formal_protocol.json',protocol)
            dump(root/'formal_source_manifest.json',load(ROOT/'formal/formal_source_manifest.json'))
            dump(root/'release_manifest.json',load(ROOT/'MANIFEST.json'))
        env=npu_env()
        try:
            release_check()
            print(validate_formal(),flush=True)
            envcheck="import torch,torch_npu,transformers,peft; assert torch.__version__=='2.9.0+cpu' and torch_npu.__version__=='2.9.0'; assert transformers.__version__=='5.3.0' and peft.__version__=='0.18.1' and torch.npu.device_count()==1; print('FORMAL_ENV_READY',torch.__version__,torch_npu.__version__,transformers.__version__,peft.__version__,torch.npu.get_device_name(0))"
            if logrun([sys.executable,'-c',envcheck],env,root/'environment.log'): raise RuntimeError('Actual accelerator environment differs from validated stack')
            # Technical ABI probe for the previously untested model only.
            # No formal test inputs or results are used by this probe.
            abi=root/'olmo_abi.json'
            if not abi.exists():
                rc=logrun([sys.executable,'-B',ROOT/'tools/formal_abi_probe.py','--model-lock',lockfile,
                     '--model','olmo-hybrid-7b','--repo','allenai/Olmo-Hybrid-Instruct-SFT-7B','--output',abi],
                     env,root/'olmo_abi.log')
                if rc:raise RuntimeError('Olmo technical ABI check failed; no formal jobs started')
            ast=load(abi);assert ast['status']=='FORMAL_MODEL_ABI_PASS' and ast['revision']==modelids['olmo-hybrid-7b']['revision']
            completed=[]
            for cfg in protocol['models']:
                for seed in protocol['seeds']:
                    key=f"{cfg['slug']}/seed-{seed}"
                    folder=root/key;folder.mkdir(parents=True,exist_ok=True)
                    prior=[p for p in sorted(folder.glob('attempt-*')) if verified_completed(p)]
                    assert len(prior)<=1
                    if prior:
                        job=prior[0];print('FORMAL_JOB_REUSED',key,flush=True)
                    else:
                        job=folder/f'attempt-{time.time_ns()}';job.mkdir()
                        print('FORMAL_JOB_START',key,flush=True)
                        rc=logrun([sys.executable,'-B','-u','-m','evidence_value.formal_train',
                             '--output',job,'--model-lock',lockfile,'--model',cfg['slug'],'--repo',cfg['repo'],'--seed',str(seed)],
                             env,job/'console.log')
                        if rc:raise RuntimeError(f'Formal job failed: {key}. Evidence preserved; resume same directory after fixing technical issue.')
                        assert load(job/'status.json')['status']=='FORMAL_RUN_COMPLETE'
                        dump(job/'DONE.json',files(job))
                    completed.append(dict(model=cfg['slug'],seed=seed,path=str(job.relative_to(root))))
                    dump(root/'completed_jobs.json',completed)
                    print('FORMAL_PROGRESS',len(completed),6,flush=True)
            result=aggregate(root,completed)
            dump(root/'study_status.json',dict(status='FORMAL_COMPLETE',jobs=len(completed),confirmatory_success=result['confirmatory_success']))
        except BaseException as e:
            dump(root/'study_status.json',dict(status='FORMAL_INCOMPLETE',error=str(e)))
            traceback.print_exc()
            pack(root)
            raise
        pack(root)
        print('ALL_FORMAL_EXPERIMENTS_COMPLETE',root,flush=True)

if __name__=='__main__':main()
