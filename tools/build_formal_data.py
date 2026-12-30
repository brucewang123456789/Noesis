"""No model scores used. Select unseen source tasks with unchanged construction."""
import json, pathlib, hashlib, concurrent.futures,sys,ast
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from evidence_value.core import probe,sha,dump
from evidence_value.mutations import fingerprint
from evidence_value.data import construct
from evidence_value.fidelity import build
from evidence_value.factor_policy import joint
from evidence_value.math_policy import F,CompactPlanner
from evidence_value.runtime import action_features
from evidence_value.policy_data import root_outcome

def fp(code):
 try:return fingerprint(ast.unparse(ast.parse(code)))
 except (SyntaxError,ValueError,TypeError,RecursionError):return None
def main():
 probe()
 import argparse
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',required=True,type=pathlib.Path)
 args=ap.parse_args();folder=args.output.resolve();folder.mkdir(parents=True,exist_ok=False)
 raw_path=ROOT/'formal/mbpp.jsonl'
 allrows=[json.loads(x) for x in raw_path.read_text().splitlines() if x.strip()]
 prior=json.loads((ROOT/'formal/prior_source_universe.json').read_text())
 old=json.loads((ROOT/'src/evidence_value/source_mbpp.json').read_text())
 excluded_ids={r['task_id'] for r in prior+old}
 excluded_groups={fp(r['code']) for r in prior+old}-{None}
 candidates=[];seen_groups=set(excluded_groups)
 for r in sorted(allrows,key=lambda r:sha(['confirmatory-source-selection-v1',r['task_id']])):
  if r['task_id']<=10 or r['task_id'] in excluded_ids:continue
  g=fp(r['code'])
  if g is None or g in seen_groups:continue
  seen_groups.add(g)
  candidates.append(dict(source_file='mbpp/mbpp.jsonl',task_id=r['task_id'],prompt=r['text'],code=r['code'],
      test_imports=[],test_list=r['test_list']))
 print('FRESH_CANDIDATE_SOURCES',len(candidates),flush=True)
 # Fixed target 128 independent source functions; include at least 96 if exhausted.
 # Only code execution/eligibility determines selection; no model output.
 chosen=[];fail=[];processed=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  for offset in range(0,len(candidates),32):
   batch=candidates[offset:offset+32]
   for raw,c in zip(batch,pool.map(construct,batch)):
    processed.append(raw['task_id'])
    if c is None:fail.append(raw['task_id'])
    else:chosen.append(c)
   print('FRESH_BUILD',len(processed),'eligible',len(chosen),flush=True)
   if len(chosen)>=128:break
 chosen=chosen[:128];chosen=chosen[:2*(len(chosen)//2)]
 assert len(chosen)>=96,('insufficient fresh source count',len(chosen))
 assert not {c['source_id'] for c in chosen}&excluded_ids
 assert not {c['group'] for c in chosen}&excluded_groups
 assert len({c['group'] for c in chosen})==len(chosen)
 pairs=list(zip(chosen[::2],chosen[1::2]))
 rows=[]
 for a,b in pairs:
  p1,n1=build(a,F(4));p2,n2=build(b,F(4));p=joint(p1,p2)
  actions,features=action_features(p)
  qs=[root_outcome(p,q)['utility'] for q in actions]
  assert max(qs)==CompactPlanner(p).value(p.full,3)[0]
  queries=[]
  for axis,(source,names) in enumerate(((a,n1),(b,n2))):
   queries.extend(dict(component=axis,input=source['queries'][j],observation=prop) for j,prop in names)
  rows.append(dict(id=a['id']+'+'+b['id'],groups=[a['group'],b['group']],source_ids=[a['source_id'],b['source_id']],
   hypothetical_world_observations=p.M,world_weights=[str(w) for w in p.w],candidate_worlds=list(p.candidates),query_costs=[str(x) for x in p.cost],query_descriptions=queries,
   action_ids=actions,decision_features=features,exact_q=[str(q) for q in qs],exact_optimal=str(max(qs)),budget=3,risk=str(p.risk),rho=str(p.rho),loss=str(p.loss)))
  if len(rows)%8==0: print('EXACT_FRESH_LABELS',len(rows),flush=True)
 dump(folder/'panel.json',{'heldout':chosen})
 dump(folder/'supervision_formal.json',rows)
 dump(folder/'formal_source_manifest.json',dict(source_url='https://raw.githubusercontent.com/google-research/google-research/master/mbpp/mbpp.jsonl',
   source_sha256=hashlib.sha256(raw_path.read_bytes()).hexdigest(),source_rows=len(allrows),excluded_prior_source_ids=sorted(excluded_ids),
   excluded_prior_fingerprints=sorted(excluded_groups),candidate_count=len(candidates),processed_source_ids=processed,
   eligible_source_ids=[c['source_id'] for c in chosen],unconstructable_source_ids=fail,selection_rule='Fixed SHA order, exclude prior task IDs and normalized AST fingerprints, choose first 128 constructable sources, pair consecutively; no model scores used',
   pairs=len(rows),eligible_sources=len(chosen),exact_actions=sum(len(r['action_ids']) for r in rows)))
 print('FORMAL_FRESH_PANEL_READY',len(rows),sum(len(r['action_ids']) for r in rows),flush=True)
if __name__=='__main__':main()
