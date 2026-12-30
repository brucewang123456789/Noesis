"""Read and independently audit the frozen confirmatory dataset."""
from pathlib import Path
import json,hashlib,math,itertools
from .policy_data import loadsplit,reconstruct,root_outcome,prompt_for
from .runtime import action_features
from .core import load,digest,dump
from .math_policy import F,CompactPlanner
from .fidelity import build
from .factor_policy import joint

ROOT=Path(__file__).resolve().parents[2]/'formal'

def formal_rows():
    rows=load(ROOT/'supervision_formal.json')
    assert rows
    return rows

def validate_formal():
    rows=formal_rows()
    panel=load(ROOT/'panel.json')['heldout']
    manifest=load(ROOT/'formal_source_manifest.json')
    assert 48<=len(rows)<=64 and len(panel)==2*len(rows)==manifest['eligible_sources']
    assert len(rows)==manifest['pairs']
    ids=[s['source_id'] for s in panel];groups=[s['group'] for s in panel]
    assert len(ids)==len(set(ids)) and len(groups)==len(set(groups))
    assert ids==manifest['eligible_source_ids']
    assert not set(ids)&set(manifest['excluded_prior_source_ids'])
    assert not set(groups)&set(manifest['excluded_prior_fingerprints'])
    if (ROOT/'mbpp.jsonl').exists():
        assert digest(ROOT/'mbpp.jsonl')==manifest['source_sha256']
    for split in ('train','calibration','heldout'):
        old=loadsplit(split)
        assert not set(ids)&{x for r in old for x in r['source_ids']}
        assert not set(groups)&{x for r in old for x in r['groups']}
    total=0
    for i,row in enumerate(rows):
        a,b=panel[2*i:2*i+2]
        assert row['source_ids']==[a['source_id'],b['source_id']]
        assert row['groups']==[a['group'],b['group']]
        p1,_=build(a,F(4));p2,_=build(b,F(4));p=joint(p1,p2)
        saved=reconstruct(row)
        assert (p.M,p.w,p.cost,p.candidates,p.risk,p.rho,p.loss)==(saved.M,saved.w,saved.cost,saved.candidates,saved.risk,saved.rho,saved.loss)
        acts,features=action_features(p)
        assert acts==row['action_ids']
        assert len(acts)==len(row['exact_q'])==len(row['decision_features'])
        for a,feat,q,recorded in zip(acts,features,row['exact_q'],row['decision_features']):
            assert all(abs(x-y)<1e-10 for x,y in zip(feat,recorded)) and len(feat)==len(recorded)==14
            assert 'oracle q3' not in prompt_for(feat).lower()
            out=root_outcome(p,a);assert out['utility']==F(q)
            assert out['wrong']==0
            total+=1
        assert max(map(F,row['exact_q']))==F(row['exact_optimal'])==CompactPlanner(p).value(p.full,3)[0]
    assert total==manifest['exact_actions']
    return dict(status='FORMAL_DATA_PASS',pairs=len(rows),sources=len(panel),exact_actions=total,source_id_and_fingerprint_disjoint=True)
if __name__=='__main__':print(validate_formal(),flush=True)
