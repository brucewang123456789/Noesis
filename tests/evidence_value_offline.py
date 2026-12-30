"""No torch or network: validate strategy, frozen labels, NPU records and install isolation."""
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from evidence_value import Problem, RootSession, Session, verify_nomination, action_features
from evidence_value.policy_data import validate, loadsplit, root_outcome, reconstruct, F


def close(a,b):
    assert abs(a-b)<1e-8,(a,b)


def runtime():
    p=Problem([[0,0],[0,1],[1,0],[1,1]],[F(1,10)]*2,rho=1,risk=0)
    a,features=action_features(p)
    session=RootSession(p,lambda x:[0,1,-1])
    d=session.next(); assert d['query']==a[1]
    try: session.next()
    except RuntimeError: pass
    else: raise AssertionError('pending query duplicated')
    assert session.observe(p.M[3][d['query']])['status']=='OBSERVED'
    d=session.next();assert d['action']=='query'
    session.observe(p.M[3][d['query']]);d=session.next()
    assert d['action']=='nominate' and d['candidate']==3 and d['requires_independent_verification']
    assert verify_nomination(d,lambda _:False)['status']=='REJECTED'
    assert verify_nomination(d,lambda i:i==3)['status']=='VERIFIED'
    assert session.next()['action']=='defer'
    s=RootSession(p,lambda x:[1,0,-1]);s.next()
    assert s.observe(999)['status']=='OUTSIDE_MODEL_DEFER'
    assert s.next()['action']=='defer'
    assert RootSession(p,lambda x:[0,float('nan'),0]).next()['action']=='defer'
    assert RootSession(p,lambda x:[0,0,1]).next()['action']=='defer'
    n=0
    for split in ('train','calibration','heldout'):
        for row in loadsplit(split):
            acts,feat=action_features(reconstruct(row))
            assert acts==row['action_ids']
            for x,y in zip(feat,row['decision_features']):
                assert len(x)==14
                for u,v in zip(x,y):close(u,v)
            n+=len(acts)
    assert n==1597
    print('EVIDENCE_VALUE_RUNTIME_PASS',n)


def records():
    p=ROOT/'results/npu_preflight'
    load=lambda name:json.loads((p/name).read_text())
    st=load('status.json')
    assert st['status']=='PREFLIGHT_PASS' and st['matched'] and st['formal_started'] is False and all(st['gates'].values())
    assert st['exit_code']==0
    held=loadsplit('heldout')
    allrows={}
    for mode in ('base','imitation','regret'):
        rr=load(mode+'/rows.json')
        assert len(rr)==len(held)==24
        for row,ref in zip(rr,held):
            assert row['id']==ref['id'] and row['groups']==ref['groups'] and row['action_ids']==ref['action_ids']
            probs=row['probabilities'];scores=row['scores'];assert len(probs)==len(scores)==len(row['action_ids'])
            calc=[math.exp(s-max(scores)) for s in scores];z=sum(calc)
            # NPU float32 softmax tolerance, not arbitrary decimal equality.
            assert max(abs(a-b/z) for a,b in zip(probs,calc))<2e-7
            assert abs(sum(probs)-1)<2e-7
            i=max(range(len(scores)),key=scores.__getitem__)
            assert row['selected']==row['action_ids'][i]
            problem=reconstruct(ref)
            values=[root_outcome(problem,q) for q in row['action_ids']]
            for k in ('utility','correct','wrong','defer','cost'):
                close(row['greedy'][k],float(values[i][k]))
                close(row['expected'][k],sum(a*float(v[k]) for a,v in zip(probs,values)))
            close(row['regret'],float(F(ref['exact_optimal']))-row['expected']['utility'])
        for kind in ('expected','greedy'):
            for k in ('utility','correct','wrong','defer','cost'):
                close(st['metrics'][mode][kind][k],sum(r[kind][k] for r in rr)/24)
        close(st['metrics'][mode]['mean_regret'],sum(r['regret'] for r in rr)/24)
        allrows[mode]=rr
    a,b=[load(x+'/train_status.json') for x in ('imitation','regret')]
    assert a['init']==b['init'] and a['input_sha256']==b['input_sha256'] and a['steps']==b['steps']==54
    assert a['end']!=a['init'] and b['end']!=b['init']
    assert hashlib.sha256((p/'token_manifest.json').read_bytes()).hexdigest()==a['input_sha256']
    for mode in ('base','imitation'):
        d=[a['expected']['utility']-b['expected']['utility'] for a,b in zip(allrows['regret'],allrows[mode])]
        assert sum(d)/24>=.015 and sum(x>1e-8 for x in d)==21
        assert st['metrics']['regret']['greedy']['utility']>=st['metrics'][mode]['greedy']['utility']
    live=load('live_audit_rows.json');s=load('live_audit_summary.json')
    assert len(live)==s['episodes']==132
    assert sum(r['receipt']['status']=='VERIFIED' for r in live)==s['verified']==50
    assert sum(r['receipt']['status']=='REJECTED' for r in live)==s['wrong']==0
    assert sum(len(r['observations']) for r in live)==s['queries']==157
    for mode in ('imitation','regret'):
        rows=[json.loads(x) for x in (p/mode/'loss.jsonl').read_text().splitlines()]
        assert [r['step'] for r in rows]==list(range(1,55))
        assert all(math.isfinite(r[k]) for r in rows for k in ('loss','grad_norm','expected_regret','imitation_ce'))
    print('EVIDENCE_VALUE_NPU_RECORDS_PASS',24*3,132)


def isolation():
    # Import from a clean directory without any of the preceding experiments.
    with tempfile.TemporaryDirectory() as t:
        env=dict(os.environ,PYTHONPATH=str(ROOT/'src'),PYTHONDONTWRITEBYTECODE='1')
        cmd=[sys.executable,'-B','-c',
             'from evidence_value import Problem,RootSession; from evidence_value.policy_data import loadsplit; assert len(loadsplit("train"))==54']
        subprocess.run(cmd,cwd=t,env=env,check=True)
    print('EVIDENCE_VALUE_STANDALONE_IMPORT_PASS')

if __name__=='__main__':
    print('EVIDENCE_VALUE_EXACT_LABELS_PASS',validate())
    runtime();records();isolation()
    print('EVIDENCE_VALUE_OFFLINE_PASS')
