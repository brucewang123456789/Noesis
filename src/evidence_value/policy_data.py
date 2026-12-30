"""Permutation-equivariant per-action prompt builder and exact-regret supervision."""
from .core import *
from .math_policy import *
import math, random
P=load(ROOT/'protocol.json')
NAMES=('query cost','observation partitions','largest branch probability','observation entropy',
       'stop value now','perfect-information utility upper bound','one-step action value',
       'two-step action value','two-step minus one-step value','possible worlds','available queries',
       'probability of immediate admissible commitment','expected remaining worlds','query indicator')
def prompt_for(f):
 assert len(f)==14 and all(math.isfinite(x) for x in f)
 # No action ID, source ID, target world or horizon-3 oracle label can enter this prompt.
 header=('Assess the utility of selecting this evidence action with a total budget of three queries. '
         'The listed features are current observable planning statistics and at most two-step lower bounds. '
         'A separate verifier controls commitment; choose evidence to maximize correct decisions minus costs. '
         'Is this a desirable next decision? Respond Yes or No.\n')
 if f[-1]==0:return header+'Action: STOP (use the independently certified terminal decision).'
 return header+'Action: QUERY\n'+'\n'.join(f'{k}: {v:.6g}' for k,v in zip(NAMES,f))
def reconstruct(r):
 return Problem(r['hypothetical_world_observations'],list(map(F,r['query_costs'])),list(map(F,r['world_weights'])),
  r['candidate_worlds'],risk=F(r['risk']),rho=F(r['rho']),loss=F(r['loss']))
def root_outcome(p,q):
 if q is None:
  v,a=p.stop(p.full)
  if a[0]=='defer':return dict(correct=F(0),wrong=F(0),defer=F(1),cost=F(0),utility=F(0))
  i=a[1];prob=p.w[i]/p.mass(p.full)
  return dict(correct=prob,wrong=1-prob,defer=F(0),cost=F(0),utility=v)
 parts=p.split(p.full,q);res={k:F(0) for k in ('correct','wrong','defer','cost')}
 for s in parts:
  a=p.mass(s)/p.mass(p.full);out=p.distributions(s,p.Q^(1<<q),2,'optimal')
  for k in res:res[k]+=a*out[k]
 res['cost']+=p.cost[q];res['utility']=res['correct']-p.loss*res['wrong']-res['cost'];return res
def loadsplit(name):
 rows=load(ROOT/('supervision_'+name+'.json'))
 for r in rows:
  assert len(r['action_ids'])==len(r['exact_q'])==len(r['decision_features'])
  assert r['action_ids'].count(None)==1
  assert r['exact_optimal']==str(max(map(F,r['exact_q'])))
 return rows
def validate(full=True):
 splits={k:loadsplit(k) for k in ('train','calibration','heldout')}
 assert [len(splits[k]) for k in splits]==[54,18,24]
 groups={k:{g for r in v for g in r['groups']} for k,v in splits.items()}
 assert all(not groups[a]&groups[b] for a,b in itertools.combinations(groups,2))
 count=0
 for split,rows in splits.items():
  for r in rows:
   p=reconstruct(r);c=CompactPlanner(p);s=p.full
   assert r['budget']==3 and c.value(s,3)[0]==F(r['exact_optimal'])
   assert [q for _,q in c.representatives(s)]+[None]==r['action_ids']
   for q,feat,v in zip(r['action_ids'],r['decision_features'],r['exact_q']):
    # Rebuild all observable features independently of the label; prevent teacher-Q leakage.
    if q is None:
     assert feat==[0.]*14;val=p.stop(s)[0]
    else:
     parts=p.split(s,q);probs=[p.mass(t)/p.mass(s) for t in parts]
     q1=sum(a*c.value(t,0)[0] for a,t in zip(probs,parts))-p.cost[q]
     q2=sum(a*c.value(t,1)[0] for a,t in zip(probs,parts))-p.cost[q]
     expected=[float(p.cost[q]),len(parts),float(max(probs)),float(-sum(float(x)*math.log2(float(x)) for x in probs)),
       float(p.stop(s)[0]),float(c.terminal_ceiling(s)),float(q1),float(q2),float(q2-q1),p.n,p.q,
       sum(float(a) for a,t in zip(probs,parts) if p.stop(t)[1][0]=='commit'),
       sum(float(a)*len(inds(t,p.n)) for a,t in zip(probs,parts)),1.]
     assert all(abs(a-b)<1e-10 for a,b in zip(expected,feat))
     val=sum(a*c.value(t,2)[0] for a,t in zip(probs,parts))-p.cost[q]
    assert val==F(v)
    assert 'oracle q3' not in prompt_for(feat).lower()
    if full and split=='heldout':
     out=root_outcome(p,q);assert out['utility']==val
    count+=1
 return dict(train=54,calibration=18,heldout=24,exact_actions=count,feature_replay=True)
if __name__=='__main__':
 print('NPU_DATA_GATE_PASS',validate(),flush=True)
