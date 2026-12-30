"""New independently reusable evidence-seeking strategy. No LLM or historical repair checkpoint required."""
from .math_policy import *
class Session:
 def __init__(self,problem,budget):
  assert isinstance(budget,int) and budget>=0
  self.problem=problem;self.planner=CompactPlanner(problem);self.support=problem.full
  self.budget=budget;self.log=[];self.pending=None;self.done=False
 def next(self):
  if self.done:return {'action':'defer','reason':'SESSION_CLOSED'}
  if self.pending is not None:raise RuntimeError('unresolved query')
  v,(kind,i)=self.planner.value(self.support,self.budget)
  if kind=='query':
   self.pending=i;return {'action':'query','query':i,'value':str(v),'cost':str(self.problem.cost[i])}
  self.done=True
  if kind=='commit':
   lb=self.problem.lb(self.support,i);assert lb>=1-self.problem.risk
   return {'action':'nominate','candidate':i,'robust_correct_lower_bound':str(lb),'requires_independent_verification':True}
  return {'action':'defer','reason':'NO_POSITIVE_CERTIFIED_DECISION'}
 def observe(self,value):
  if self.done or self.pending is None:raise RuntimeError('no query pending')
  q=self.pending;before=self.support
  after=sum(1<<i for i in inds(before,self.problem.n) if self.problem.M[i][q]==value)
  self.pending=None;self.budget-=1
  self.log.append(dict(query=q,value=value,remaining=self.budget,before=before,after=after))
  if not after:self.done=True;self.support=0;return {'status':'OUTSIDE_MODEL_DEFER'}
  self.support=after;return {'status':'OBSERVED','support':after}
def verify_nomination(decision,verifier):
 if decision.get('action')!='nominate':return {'status':'DEFER'}
 # No submission is authorized by a predicted outcome alone.
 receipt=verifier(decision['candidate'])
 return {'status':'VERIFIED' if receipt is True else 'REJECTED','candidate':decision['candidate']}
