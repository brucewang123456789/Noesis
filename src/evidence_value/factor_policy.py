"""Exact factorized Bellman solver: independent local worlds, local evidence, conjunctive commitment."""
from .math_policy import *
class FactorPlanner:
 def __init__(self,p1,p2):
  assert p1.rho==p2.rho and p1.risk==p2.risk and p1.loss==p2.loss
  self.ps=(p1,p2);self.rho=p1.rho;self.risk=p1.risk;self.loss=p1.loss;self.calls=0;self.pruned=0
  self.blocks=[CompactPlanner(p) for p in self.ps]
 @lru_cache(None)
 def stop(self,s1,s2):
  p1,p2=self.ps;best=(F(0),('defer',-1))
  for i in p1.candidates:
   if not (s1>>i&1):continue
   for j in p2.candidates:
    if not (s2>>j&1):continue
    p=p1.w[i]*p2.w[j]/(p1.mass(s1)*p2.mass(s2))
    lower=p/(p+self.rho*self.rho*(1-p))
    if lower>=1-self.risk:
     u=(1+self.loss)*p-self.loss
     if u>best[0]:best=(u,('commit',(i,j)))
  return best
 @lru_cache(None)
 def upper(self,s1,s2):return self.blocks[0].terminal_ceiling(s1)*self.blocks[1].terminal_ceiling(s2)
 @lru_cache(None)
 def value(self,s1,s2,b):
  self.calls+=1;best=self.stop(s1,s2)
  if not b:return best
  masks=(s1,s2)
  for k,p in enumerate(self.ps):
   s=masks[k]
   for parts,q in self.blocks[k].representatives(s):
    if self.upper(s1,s2)-p.cost[q]<=best[0]:
     self.pruned+=1;continue
    total=F(0)
    for t in parts:
     new=(t,s2) if k==0 else (s1,t)
     total+=p.mass(t)/p.mass(s)*self.value(*new,b-1)[0]
    total-=p.cost[q]
    if total>best[0]:best=(total,('query',(k,q)))
  return best
def joint(p1,p2):
 matrix=[list(a)+list(b) for a in p1.M for b in p2.M]
 weights=[a*b for a in p1.w for b in p2.w]
 cand=[i*p2.n+j for i in p1.candidates for j in p2.candidates]
 return Problem(matrix,p1.cost+p2.cost,weights,cand,risk=p1.risk,rho=p1.rho,loss=p1.loss)
