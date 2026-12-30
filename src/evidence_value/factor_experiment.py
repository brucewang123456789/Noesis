from .core import *
from .math_policy import *
from .factor_policy import *
from .fidelity import build
from .experiment import aggregate,fl
import random,time
def check():
 rng=random.Random(311);n=0
 for _ in range(100):
  p=[]
  for z in range(2):
   nworld=rng.randrange(2,5);nq=rng.randrange(2,4)
   p.append(Problem([[rng.randrange(3) for j in range(nq)] for i in range(nworld)],[F(rng.randrange(1,5),20) for j in range(nq)],[rng.randrange(1,5) for i in range(nworld)],list(range(nworld-1))))
  flat=joint(*p);fact=FactorPlanner(*p);comp=CompactPlanner(flat)
  for b in range(4):assert fact.value(p[0].full,p[1].full,b)[0]==comp.value(flat.full,b)[0];n+=1
 print('FACTOR_FLAT_EXACT_PASS',n,flush=True)
 return n
def evaluate(a,b,budget):
 p1,_=build(a,F(4));p2,_=build(b,F(4))
 # Limit each factor to its actual, unique query partitions; fixed cost order from build, no outcome-based pruning.
 flat=joint(p1,p2);compact=CompactPlanner(flat);fact=FactorPlanner(p1,p2)
 t=time.perf_counter();u=compact.value(flat.full,budget)[0];ft=time.perf_counter()-t
 t=time.perf_counter();f=fact.value(p1.full,p2.full,budget)[0];st=time.perf_counter()-t
 assert u==f
 metrics={m:fl(flat.distributions(flat.full,flat.Q,budget,m)) for m in ('optimal','myopic','entropy','cheap','fixed','random')}
 # Exact open-loop sequence comparator. If very many queries, use a lower budget in the main experiment.
 v,arg=best_fixed(flat,budget);assert u>=v and metrics['optimal']['wrong']==0
 metrics['best_open_loop']={'utility':float(v),'order':list(arg)}
 return dict(id=a['id']+'+'+b['id'],group=a['group']+'+'+b['group'],worlds=flat.n,queries=flat.q,metrics=metrics,
  synergy=flat.optimal(flat.full,flat.Q,1)[0]==flat.stop(flat.full)[0] and u>flat.stop(flat.full)[0],
  compact_states=fact.calls,merged=sum(c.merged for c in fact.blocks),pruned=fact.pruned,full_seconds=ft,compact_seconds=st,flat_states=compact.calls)
if __name__=='__main__':
 n=check();p=load('panel.json');rows=sorted(p['heldout'],key=lambda c:sha(['factor-pair',c['group']]))
 pairs=list(zip(rows[::2],rows[1::2]));results={}
 for budget in ((3,4) if "--budget4" in sys.argv else (3,)):
  out=[evaluate(a,b,budget) for a,b in pairs];dump(f'factor_budget{budget}_rows.json',out)
  s=aggregate(out);s['flat_states']=sum(r['flat_states'] for r in out);results[str(budget)]=s;print('FACTOR',budget,s,flush=True)
 results['factor_check']=n;dump('factor_results.json',results)
