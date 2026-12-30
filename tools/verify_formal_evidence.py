#!/usr/bin/env python3
"""Verify and replay original results without loading undistributed weights."""
import hashlib,json,math,shutil,sys,tempfile,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from evidence_value.formal_analysis import aggregate
from evidence_value.core import load,digest

def equal(a,b,path=''):
    if isinstance(a,dict):
        assert isinstance(b,dict) and set(a)==set(b),path
        for k,v in a.items():equal(v,b[k],path+'/'+str(k))
    elif isinstance(a,list):
        assert isinstance(b,list) and len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)):equal(x,y,path+'/'+str(i))
    elif type(a) is float:
        assert isinstance(b,(int,float)) and math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12),(path,a,b)
    else:assert a==b,(path,a,b)

def verify(replay=True):
    assert not sys.flags.optimize
    src=ROOT/'provenance/original_source.zip'
    arc=ROOT/'provenance/original_results.zip'
    assert digest(src)=='ac7840e6409e12213b6a9be3556e20676ed21ec40ba61f190442fc35a1b3c035'
    assert digest(arc)=='3c77279ddb94037bd82148ed94622b0cdf5a4a93b3f1d593ee9ef74324788e04'
    assert digest(ROOT/'Weight_Provenance_Report.md')=='7926f37556a21b488e2fb4f32be9116caeb8e1788793a1b376d863cce204ad43'
    r=ROOT/'results/formal'
    b=load(r/'study_binding.json');m=load(r/'release_manifest.json');a=load(r/'ARCHIVE_SHA256SUMS.json');ex=load(r/'ARCHIVE_EXCLUDED_WEIGHTS.json')
    assert len(m)==153 and len(a)==169 and len(ex)==12
    prefix='Evidence_Guided_Post_Training_Runtime_Verification_Formal/'
    exceptions={'README.md','README_ZH.md','LICENSE','pyproject.toml','.github/workflows/ci.yml','results/README.md',
                'tools/formal_run.py','src/evidence_value/formal_analysis.py'}
    with zipfile.ZipFile(src) as z:
        assert z.testzip() is None
        raw=z.read(prefix+'MANIFEST.json');assert hashlib.sha256(raw).hexdigest()==b['release_sha'] and json.loads(raw)==m
        assert len(z.namelist())==154
        for n,h in m.items():
            assert hashlib.sha256(z.read(prefix+n)).hexdigest()==h,n
            if n not in exceptions:assert digest(ROOT/n)==h,n
    with zipfile.ZipFile(arc) as z:
        assert z.testzip() is None and len(z.namelist())==171
        for n in z.namelist():assert z.read(n)==(r/n).read_bytes(),n
    assert set(str(p.relative_to(r)) for p in r.rglob('*') if p.is_file())==set(a)|{'ARCHIVE_SHA256SUMS.json','ARCHIVE_EXCLUDED_WEIGHTS.json'}
    for n,h in a.items():assert digest(r/n)==h,n
    assert digest(ROOT/'formal/protocol.json')==b['study_sha']
    assert digest(ROOT/'formal/supervision_formal.json')==b['data_sha']
    assert (ROOT/'formal/formal_source_manifest.json').read_bytes()==(r/'formal_source_manifest.json').read_bytes()
    jobs=load(r/'completed_jobs.json')
    assert len(jobs)==6 and len({(j['model'],j['seed']) for j in jobs})==6
    assert load(r/'study_status.json')=={'status':'FORMAL_COMPLETE','confirmatory_success':True,'jobs':6}
    seen=set()
    for j in jobs:
        p=r/j['path'];done=load(p/'DONE.json');assert len(done)==27
        identity=load(p/'identity.json'); base=b['models'][j['model']]
        assert identity['revision']==base['revision'] and identity['files']==base['files']
        for n,h in done.items():
            if (p/n).is_file():assert digest(p/n)==h,n
            else:
                k=j['path']+'/'+n;assert ex[k]==h;seen.add(k)
        for arm in ('imitation','regret'):
            k=f"{j['path']}/{arm}/adapter/adapter_model.safetensors"
            assert load(p/arm/'train_status.json')['adapter_hashes']['adapter_model.safetensors']==ex[k]
    assert seen==set(ex)
    print('ORIGINAL_SOURCE_AND_RESULTS_PASS 153 169 12',flush=True)
    if replay:
        # Recompute in a private temporary copy; nothing in results/formal is overwritten.
        with tempfile.TemporaryDirectory() as t:
            work=Path(t)/'formal';shutil.copytree(r,work)
            aggregate(work,jobs,archived_weight_hashes=ex)
            for n in ('formal_summary.json','formal_per_source.json','baseline_outcomes.json'):
                equal(load(work/n),load(r/n),n)
    print('ARCHIVED_FORMAL_REPLAY_PASS (weight receipts only; no NPU re-training)',flush=True)
if __name__=='__main__':verify('--integrity-only' not in sys.argv)
