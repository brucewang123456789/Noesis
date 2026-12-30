"""Frozen exact-Q supervision for a future model-level preflight. No target-world labels in prompts."""
from .core import *
from .math_policy import *
from .fidelity import build
from .factor_policy import joint
from .learn_policy import build_pairs
from .learned_strategy import RegretRoot
def export(pair):
 a,b=pair;p1,n1=build(a,F(4));p2,n2=build(b,F(4));p=joint(p1,p2);s=p.full
 actions,features=RegretRoot().features(p);teacher=CompactPlanner(p);q=[]
 for i in actions:
  if i is None:q.append(p.stop(s)[0]);continue
  parts=p.split(s,i);q.append(sum(p.mass(t)/p.mass(s)*teacher.value(t,2)[0] for t in parts)-p.cost[i])
 assert max(q)==teacher.value(s,3)[0]
 queries=[]
 for axis,(source,names) in enumerate(((a,n1),(b,n2))):
  queries.extend(dict(component=axis,input=source['queries'][j],observation=prop) for j,prop in names)
 return dict(id=a['id']+'+'+b['id'],groups=[a['group'],b['group']],source_ids=[a['source_id'],b['source_id']],
  hypothetical_world_observations=p.M,world_weights=[str(w) for w in p.w],candidate_worlds=list(p.candidates),query_costs=[str(x) for x in p.cost],query_descriptions=queries,
  action_ids=actions,decision_features=features.tolist(),exact_q=[str(x) for x in q],exact_optimal=str(max(q)),budget=3,risk=str(p.risk),rho=str(p.rho),loss=str(p.loss))
def main():
 p=load('panel.json');dev=build_pairs(p['development']);held=build_pairs(p['heldout'])
 data={k:[export(x) for x in rows] for k,rows in [('train',dev[18:]),('calibration',dev[:18]),('heldout',held)]}
 groups=lambda rows:{g for r in rows for g in r['groups']}
 assert not groups(data['train'])&groups(data['calibration']) and not groups(data['train'])&groups(data['heldout']) and not groups(data['calibration'])&groups(data['heldout'])
 for k,rows in data.items():
  dump('supervision_'+k+'.json',rows);print('EXACT_Q_SUPERVISION',k,len(rows),sum(len(x['action_ids']) for x in rows),flush=True)
if __name__=='__main__':main()
