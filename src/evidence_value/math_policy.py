"""Exact finite-hypothesis, cost-aware evidence acquisition. Fraction arithmetic throughout."""
from fractions import Fraction as F
from functools import lru_cache
import itertools,math
def inds(mask,n):return [i for i in range(n) if mask>>i&1]
class Problem:
 def __init__(self, matrix, costs, weights=None, candidates=None, risk=F(1,20), rho=F(3,2), loss=F(2)):
  self.M=tuple(tuple(r) for r in matrix);self.n=len(matrix);self.q=len(costs);assert self.n and all(len(r)==self.q for r in self.M)
  self.cost=tuple(F(c) for c in costs);self.w=tuple(F(w) for w in (weights or [1]*self.n));assert all(w>0 for w in self.w)
  self.candidates=tuple(range(self.n)) if candidates is None else tuple(candidates)
  self.risk=F(risk);self.rho=F(rho);self.loss=F(loss);assert 0<=self.risk<1 and self.rho>=1 and all(c>=0 for c in self.cost)
  self.full=(1<<self.n)-1;self.Q=(1<<self.q)-1
 @lru_cache(None)
 def mass(self,s):return sum(self.w[i] for i in inds(s,self.n))
 def lb(self,s,i):
  p=self.w[i]/self.mass(s) if s>>i&1 else F(0)
  return p/(p+self.rho*self.rho*(1-p))
 @lru_cache(None)
 def stop(self,s):
  best=(F(0),('defer',-1))
  for i in self.candidates:
   if self.lb(s,i)<1-self.risk:continue
   p=self.w[i]/self.mass(s);u=(1+self.loss)*p-self.loss
   if u>best[0]:best=(u,('commit',i))
  return best
 @lru_cache(None)
 def split(self,s,j):
  parts={}
  for i in inds(s,self.n):parts[self.M[i][j]]=parts.get(self.M[i][j],0)|(1<<i)
  return tuple(parts.values())
 @lru_cache(None)
 def optimal(self,s,qs,b):
  best=self.stop(s)
  if b:
   for j in inds(qs,self.q):
    parts=self.split(s,j)
    if len(parts)<=1:continue
    v=sum(self.mass(t)/self.mass(s)*self.optimal(t,qs^(1<<j),b-1)[0] for t in parts)-self.cost[j]
    if v>best[0]:best=(v,('query',j))
  return best
 def policy(self,s,qs,b,mode):
  if mode=='optimal':return self.optimal(s,qs,b)[1]
  best=self.stop(s);v=best[0]
  if not b or best[1][0]=='commit':return best[1]
  choices=[]
  for j in inds(qs,self.q):
   parts=self.split(s,j)
   if len(parts)<=1:continue
   a=[self.mass(t)/self.mass(s) for t in parts]
   if mode=='myopic':score=sum(p*self.stop(t)[0] for p,t in zip(a,parts))-self.cost[j]-v
   elif mode=='entropy':score=-sum(float(p)*math.log2(float(p)) for p in a)/max(float(self.cost[j]),1e-6)
   elif mode=='fixed':score=-j
   elif mode=='cheap':score=-float(self.cost[j])
   elif mode=='random':score=0
   else:raise ValueError(mode)
   choices.append((score,j))
  if not choices:return best[1]
  if mode=='random':return ('random',tuple(j for _,j in choices))
  score,j=max(choices,key=lambda x:(x[0],-x[1]))
  if mode=='myopic' and score<=0:return best[1]
  return ('query',j)
 def distributions(self,s,qs,b,mode):
  # Exact expected trajectory metrics conditioned on each possible world, random comparator integrated exactly.
  def walk(world,s,qs,b,mode):
   kind,j=self.policy(s,qs,b,mode)
   if kind=='commit':return (F(j==world),F(j!=world),F(0),F(0))
   if kind=='defer':return (F(0),F(0),F(1),F(0))
   if kind=='random':
    metrics=[]
    for q in j:
     t=next(t for t in self.split(s,q) if t>>world&1)
     a=walk(world,t,qs^(1<<q),b-1,mode);metrics.append(a[:3]+(a[3]+self.cost[q],))
    return tuple(sum(x[k] for x in metrics)/len(metrics) for k in range(4))
   t=next(t for t in self.split(s,j) if t>>world&1)
   a=walk(world,t,qs^(1<<j),b-1,mode);return a[:3]+(a[3]+self.cost[j],)
  r=[walk(i,s,qs,b,mode) for i in inds(s,self.n)]
  correct,wrong,defer,cost=[sum(self.w[i]/self.mass(s)*v[k] for i,v in zip(inds(s,self.n),r)) for k in range(4)]
  return dict(correct=correct,wrong=wrong,defer=defer,cost=cost,utility=correct-self.loss*wrong-cost)
def brute(p,s,qs,b):
 # Independent exhaustive recursion on raw world lists and unnormalized weights.
 worlds=inds(s,p.n);z=sum(p.w[i] for i in worlds)
 possible=[F(0)]
 for i in p.candidates:
  if i not in worlds:continue
  wi=p.w[i];others=z-wi
  if wi/(wi+p.rho*p.rho*others)>=1-p.risk:
   possible.append(wi-p.loss*others)
 if b:
  for j in inds(qs,p.q):
   parts={}
   for i in worlds:parts.setdefault(p.M[i][j],[]).append(i)
   if len(parts)<2:continue
   possible.append(sum(brute(p,sum(1<<i for i in a),qs^(1<<j),b-1) for a in parts.values())-z*p.cost[j])
 return max(possible)

class CompactPlanner:
 """Exact history-free policy for deterministic finite worlds.
 Only identical partitions are merged; no unsafe coarse/refined pruning assumption.
 """
 def __init__(self,p):
  self.p=p;self.calls=0;self.merged=0;self.pruned=0
 @lru_cache(None)
 def terminal_ceiling(self,s):
  p=self.p;return sum(p.w[i] for i in p.candidates if s>>i&1)/p.mass(s)
 @lru_cache(None)
 def representatives(self,s):
  p=self.p;by={}
  for q in range(p.q):
   parts=tuple(sorted(p.split(s,q)))
   if len(parts)<=1:continue
   if parts in by:self.merged+=1
   if parts not in by or (p.cost[q],q)<(p.cost[by[parts]],by[parts]):by[parts]=q
  return tuple(sorted(by.items(),key=lambda a:(p.cost[a[1]],a[1])))
 @lru_cache(None)
 def value(self,s,b):
  self.calls+=1;p=self.p;best=p.stop(s)
  if b:
   for parts,q in self.representatives(s):
    # Perfect information can do no better than existing committable-world mass.
    if self.terminal_ceiling(s)-p.cost[q]<=best[0]:
     self.pruned+=1;continue
    v=sum(p.mass(t)/p.mass(s)*self.value(t,b-1)[0] for t in parts)-p.cost[q]
    if v>best[0]:best=(v,('query',q))
  return best

def best_fixed(p,b):
 # Strong open-loop oracle: optimal fixed order, but may stop adaptively at any prefix.
 @lru_cache(None)
 def evaluate(s,order):
  v=p.stop(s)[0]
  if not order:return v
  j=order[0];parts=p.split(s,j)
  if len(parts)<=1:return max(v,evaluate(s,order[1:]))
  return max(v,sum(p.mass(t)/p.mass(s)*evaluate(t,order[1:]) for t in parts)-p.cost[j])
 best=F(0);arg=()
 for order in itertools.permutations(range(p.q),min(b,p.q)):
  v=evaluate(p.full,order)
  if v>best:best,arg=v,order
 if not arg:return p.stop(p.full)[0],()
 return best,arg
