from .core import *
from .math_policy import *
from .experiment import fl,aggregate
import time,ast
def projections(s):
 try:v=ast.literal_eval(s)
 except Exception:return {}
 out={}
 if type(v) in (int,float):
  out['sign']=str((v>0)-(v<0));out['magnitude10']=str(abs(v)>=10);out['zero']=str(v==0)
  if type(v) is int:out['parity']=str(v%2);out['mod3']=str(v%3)
 elif type(v) is bool:out['boolean']=str(v)
 elif isinstance(v,(list,tuple,str,dict,set)):
  out['length']=str(len(v));out['len_parity']=str(len(v)%2);out['empty']=str(not v)
  if isinstance(v,(list,tuple,str)) and v:
   if type(v[0]) in (int,float):out['first_sign']=str((v[0]>0)-(v[0]<0))
   if type(v[-1]) in (int,float):out['last_sign']=str((v[-1]>0)-(v[-1]<0))
   if isinstance(v,str):out['first_case']=str(v[0].islower())
  if isinstance(v,(list,tuple)) and all(type(x) in (int,float) for x in v):
   out['sum_sign']=str((sum(v)>0)-(sum(v)<0));out['has_zero']=str(0 in v)
   out['ordered']=str(all(v[i]<=v[i+1] for i in range(len(v)-1)))
 return out
def build(c,ratio):
 n=len(c['worlds']);cols=[];names=[];costs=[]
 for j,expr in enumerate(c['queries']):
  values=[w['query'][j] for w in c['worlds']]
  cols.append(values);names.append((j,'full'));costs.append(F(int(c['cost_cent'][j]),100)*ratio)
  pv=[projections(x) for x in values]
  for k in sorted(set.intersection(*(set(x) for x in pv))):
   col=[x[k] for x in pv]
   if len(set(col))<=1:continue
   cols.append(col);names.append((j,k));costs.append(F(int(c['cost_cent'][j]),100))
 # Collapse identical partitions globally, retaining lowest cost. All query properties remain actual outputs.
 by={}
 for i,col in enumerate(cols):
  p={}
  for j,v in enumerate(col):p.setdefault(v,[]).append(j)
  sig=tuple(sorted(tuple(x) for x in p.values()))
  if len(sig)<2:continue
  if sig not in by or (costs[i],i)<(costs[by[sig]],by[sig]):by[sig]=i
 ids=sorted(by.values(),key=lambda i:(costs[i],names[i]))
 mat=[[cols[i][j] for i in ids] for j in range(n)]
 return Problem(mat,[costs[i] for i in ids],candidates=[i for i in range(n) if i!=c['unknown']]),[names[i] for i in ids]
def eval_one(c,b,ratio):
 p,names=build(c,ratio);t=time.perf_counter();o=p.optimal(p.full,p.Q,b)[0];full_s=time.perf_counter()-t
 cp=CompactPlanner(p);t=time.perf_counter();assert cp.value(p.full,b)[0]==o;compact_s=time.perf_counter()-t
 metrics={m:fl(p.distributions(p.full,p.Q,b,m)) for m in ('optimal','myopic','entropy','cheap','fixed','random')}
 v,arg=best_fixed(p,b);metrics['best_open_loop']={'utility':float(v),'order':list(arg)}
 assert o>=v and metrics['optimal']['wrong']==0
 return dict(id=c['id'],group=c['group'],worlds=p.n,queries=p.q,metrics=metrics,synergy=p.optimal(p.full,p.Q,1)[0]==p.stop(p.full)[0] and o>p.stop(p.full)[0],
   compact_states=cp.calls,merged=cp.merged,pruned=cp.pruned,full_seconds=full_s,compact_seconds=compact_s)
if __name__=='__main__':
 panel=load('panel.json');results={}
 for ratio in (1,2,4,8):
  rows=[eval_one(c,3,F(ratio)) for c in panel['heldout']]
  dump('fidelity_heldout_'+str(ratio)+'.json',rows)
  a=aggregate(rows);a['query_mean']=sum(x['queries'] for x in rows)/len(rows)
  results[str(ratio)]=a;print('FIDELITY',ratio,a,flush=True)
 dump('fidelity_results.json',results)
