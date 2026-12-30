"""CPU reference for the learned root policy. No teacher-label access during inference."""
from .math_policy import *
from .strategy import Session
from pathlib import Path
PACKAGE = Path(__file__).resolve().parent
import numpy as np
class RegretRoot:
 def __init__(self,path=PACKAGE/'regret_17_weights.npz'):
  with np.load(path,allow_pickle=False) as w:
   self.W,self.b,self.V,self.c,self.mean,self.sd=(w[k] for k in ('W','b','V','c','mean','sd'))
 def features(self,p):
  s=p.full;st=p.stop(s)[0];solver=CompactPlanner(p);actions=[];feat=[]
  for parts,q in solver.representatives(s):
   probs=[p.mass(t)/p.mass(s) for t in parts]
   q1=sum(a*solver.value(t,0)[0] for a,t in zip(probs,parts))-p.cost[q]
   q2=sum(a*solver.value(t,1)[0] for a,t in zip(probs,parts))-p.cost[q]
   f=[float(p.cost[q]),len(parts),float(max(probs)),float(-sum(float(x)*math.log2(float(x)) for x in probs)),
    float(st),float(solver.terminal_ceiling(s)),float(q1),float(q2),float(q2-q1),p.n,p.q,
    sum(float(a) for a,t in zip(probs,parts) if p.stop(t)[1][0]=='commit'),
    sum(float(a)*len(inds(t,p.n)) for a,t in zip(probs,parts)),1.]
   actions.append(q);feat.append(f)
  actions.append(None);feat.append([0.]*14)
  return actions,np.array(feat)
 def distribution(self,p):
  a,x=self.features(p);z=(np.tanh(((x-self.mean)/self.sd)@self.W+self.b)@self.V+self.c).ravel()
  assert np.isfinite(z).all()
  prob=np.exp(z-z.max());return a,prob/prob.sum()
 def propose(self,p,seed=None):
  actions,pr=self.distribution(p)
  i=int(pr.argmax()) if seed is None else int(np.random.default_rng(seed).choice(len(pr),p=pr))
  return actions[i]
class LearnedRootSession(Session):
 def __init__(self,p,weights=PACKAGE/'regret_17_weights.npz',seed=None):
  super().__init__(p,3);self.root=RegretRoot(weights);self.seed=seed;self.root_done=False
 def next(self):
  if self.root_done:return super().next()
  self.root_done=True
  q=self.root.propose(self.problem,self.seed)
  if q is None:
   self.done=True
   _,(kind,i)=self.problem.stop(self.support)
   if kind=='commit':
    return {'action':'nominate','candidate':i,'robust_correct_lower_bound':str(self.problem.lb(self.support,i)),'requires_independent_verification':True}
   return {'action':'defer','reason':'LEARNER_STOP'}
  self.pending=q;return {'action':'query','query':q,'cost':str(self.problem.cost[q]),'proposed_by':'CPU regret learner; exact continuation'}
