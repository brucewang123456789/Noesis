from .core import *
from .math_policy import *
import time,statistics,concurrent.futures
def make(c,scale=F(1)):
 return Problem([x['query'] for x in c['worlds']],[F(int(x),100)*scale for x in c['cost_cent']],candidates=[i for i in range(len(c['worlds'])) if i!=c['unknown']])
def fl(x):return {k:float(v) for k,v in x.items()}
def replay(c):
 n=0
 for w in c['worlds']:
  assert oracle(w['code'],c['queries']+c['audit_expressions'])==w['query']+w['audit'],c['id']
  n+=len(c['queries'])+len(c['audit_expressions'])
 assert not set(c['queries'])&set(c['audit_expressions'])
 assert len({tuple(w['audit']) for w in c['worlds']})==len(c['worlds'])
 return n
def run(c,b=3,scale=F(1)):
 p=make(c,scale)
 start=time.perf_counter();full=p.optimal(p.full,p.Q,b)[0];full_s=time.perf_counter()-start
 # Full recursion cache is global per-instance; count delta only.
 compact=CompactPlanner(p)
 start=time.perf_counter();opt=compact.value(p.full,b)[0];compact_s=time.perf_counter()-start
 assert full==opt
 metrics={m:fl(p.distributions(p.full,p.Q,b,m)) for m in ('optimal','myopic','entropy','cheap','fixed','random')}
 vals=best_fixed(p,b);metrics['best_open_loop']={'utility':float(vals[0]),'order':list(vals[1])}
 assert opt>=vals[0]
 assert all(metrics['optimal']['utility']+1e-9>=m['utility'] for m in metrics.values())
 assert metrics['optimal']['wrong']==0
 root_stop=p.stop(p.full)[0];one=p.optimal(p.full,p.Q,1)[0]
 return dict(id=c['id'],group=c['group'],worlds=p.n,queries=p.q,metrics=metrics,synergy=one==root_stop and opt>root_stop,
      compact_states=compact.calls,merged=compact.merged,pruned=compact.pruned,full_seconds=full_s,compact_seconds=compact_s)
def aggregate(rows):
 a={}
 for k in rows[0]['metrics']:
  cols=[x for x in rows[0]['metrics'][k] if x!='order']
  a[k]={v:statistics.mean(r['metrics'][k][v] for r in rows) for v in cols}
 return dict(n=len(rows),means=a,synergy=sum(r['synergy'] for r in rows),strict_vs_open=sum(r['metrics']['optimal']['utility']>r['metrics']['best_open_loop']['utility']+1e-9 for r in rows),
    strict_vs_myopic=sum(r['metrics']['optimal']['utility']>r['metrics']['myopic']['utility']+1e-9 for r in rows),compact_states=sum(r['compact_states'] for r in rows),merged=sum(r['merged'] for r in rows),
    pruned=sum(r['pruned'] for r in rows),full_seconds=sum(r['full_seconds'] for r in rows),compact_seconds=sum(r['compact_seconds'] for r in rows))
if __name__=='__main__':
 probe();panel=load('panel.json')
 assert not {c['group'] for c in panel['heldout']}&{c['group'] for c in panel['development']}
 assert not {c['source_id'] for c in panel['heldout']}&{c['source_id'] for c in panel['development']}
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as t:replayed=sum(t.map(replay,panel['heldout']))
 print('HELDOUT_EXACT_EXECUTION_REPLAY',replayed,flush=True)
 results={}
 for name,rows in panel.items():
  out=[run(c) for c in rows];dump(name+'_rows.json',out);results[name]=aggregate(out);print(name,results[name],flush=True)
 for b,scale in [(2,F(1)),(3,F(1,2)),(3,F(2))]:
  results[f'heldout-budget{b}-cost{scale}']=aggregate([run(c,b,scale) for c in panel['heldout']]);print('SENSITIVITY',b,str(scale),results[f'heldout-budget{b}-cost{scale}'],flush=True)
 results['heldout_replayed_values']=replayed;dump('results.json',results)
