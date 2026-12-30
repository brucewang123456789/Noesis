"""CPU-only residual value learner. It orders first queries; subsequent decisions use exact certified DP."""
from .core import *
from .math_policy import *
from .fidelity import build
from .factor_policy import joint
from sklearn.ensemble import ExtraTreesRegressor
import numpy as np,math
def build_pairs(rows):
 a=sorted(rows,key=lambda c:sha(['factor-pair',c['group']]))
 return list(zip(a[::2],a[1::2]))
def root_values(pair):
 a,b=pair;p1,_=build(a,F(4));p2,_=build(b,F(4));p=joint(p1,p2);solver=CompactPlanner(p)
 s=p.full;st=p.stop(s)[0];rows=[]
 for parts,q in solver.representatives(s):
  probs=[p.mass(t)/p.mass(s) for t in parts]
  values=[]
  for budget in (1,2,3):
   values.append(sum(a*solver.value(t,budget-1)[0] for a,t in zip(probs,parts))-p.cost[q])
  q1,q2,q3=values;assert q3>=q2>=q1
  feature=[float(p.cost[q]),len(parts),float(max(probs)),float(-sum(float(x)*math.log2(float(x)) for x in probs)),
    float(st),float(solver.terminal_ceiling(s)),float(q1),float(q2),float(q2-q1),p.n,p.q,
    sum(float(a) for a,t in zip(probs,parts) if p.stop(t)[1][0]=='commit'),
    sum(float(a)*len(inds(t,p.n)) for a,t in zip(probs,parts))]
  rows.append(dict(q=q,features=feature,q2=float(q2),q3=float(q3),residual=float(q3-q2)))
 assert abs(max([float(st)]+[r['q3'] for r in rows])-float(solver.value(s,3)[0]))<1e-9
 return p,rows,float(st)
def execute_root(p,q):
 if q is None:return fl_stop(p)
 parts=p.split(p.full,q);r=[]
 for t in parts:r.append((p.mass(t)/p.mass(p.full),p.distributions(t,p.Q^(1<<q),2,'optimal')))
 result={k:sum(a*m[k] for a,m in r) for k in ('correct','wrong','defer','cost')}
 result['cost']+=p.cost[q];result['utility']=result['correct']-p.loss*result['wrong']-result['cost']
 return {k:float(v) for k,v in result.items()}
def fl_stop(p):
 v,a=p.stop(p.full);return dict(correct=0.,wrong=0.,defer=1.,cost=0.,utility=float(v)) # uniform joint worlds, no commit at root
def select(rows,est,stop):
 i=max(range(len(rows)),key=lambda k:(est[k],-rows[k]['q'])) if rows else None
 return rows[i]['q'] if i is not None and est[i]>stop else None
def main():
 panel=load('panel.json');dev=build_pairs(panel['development']);test=build_pairs(panel['heldout'])
 # Entire source-pair split before fitting. No heldout Q-values enter fit or calibration.
 train=dev[18:];cal=dev[:18];X=[];Y=[];W=[]
 for pair in train:
  p,r,st=root_values(pair)
  for row in r:X.append(row['features']);Y.append(row['residual']);W.append(1/len(r))
 reg=ExtraTreesRegressor(n_estimators=80,max_depth=6,min_samples_leaf=3,random_state=17,n_jobs=2)
 reg.fit(X,Y,sample_weight=W)
 def evaluate(pair):
  p,rs,st=root_values(pair)
  pred=[r['q2']+max(0,float(e)) for r,e in zip(rs,reg.predict([r['features'] for r in rs]))]
  err=max(abs(r['q3']-e) for r,e in zip(rs,pred))
  oq=select(rs,[r['q3'] for r in rs],st);lq=select(rs,pred,st);bq=select(rs,[r['q2'] for r in rs],st)
  vals={k:execute_root(p,q) for k,q in [('oracle',oq),('learned',lq),('truncated',bq)]}
  regret=vals['oracle']['utility']-vals['learned']['utility']
  assert regret>=-1e-9 and regret<=2*err+1e-9
  assert vals['learned']['wrong']==0
  return dict(id='+'.join(c['id'] for c in pair),max_error=err,regret=regret,query_match=lq==oq,metrics=vals)
 calibration=[evaluate(pair) for pair in cal];held=[evaluate(pair) for pair in test]
 alpha=.1;k=math.ceil((len(calibration)+1)*(1-alpha));delta=sorted(r['max_error'] for r in calibration)[k-1] if k<=len(calibration) else float('inf')
 def sm(rows):
  return dict(n=len(rows),utility={k:float(np.mean([r['metrics'][k]['utility'] for r in rows])) for k in ('oracle','learned','truncated')},
   correct={k:float(np.mean([r['metrics'][k]['correct'] for r in rows])) for k in ('oracle','learned','truncated')},
   wrong={k:float(np.mean([r['metrics'][k]['wrong'] for r in rows])) for k in ('oracle','learned','truncated')},
   mean_regret=float(np.mean([r['regret'] for r in rows])),match=sum(r['query_match'] for r in rows),
   calibrated_error_coverage=sum(r['max_error']<=delta for r in rows),regret_bound_coverage=sum(r['regret']<=2*delta+1e-9 for r in rows))
 dump('calibration_rows.json',calibration);dump('learner_heldout_rows.json',held)
 report=dict(train_pairs=len(train),train_queries=len(X),calibration_pairs=len(cal),delta=delta,alpha=alpha,theoretical_regret_bound=2*delta,calibration=sm(calibration),heldout=sm(held))
 dump('learner_results.json',report);print('CPU_VALUE_LEARNING',report,flush=True)
if __name__=='__main__':main()
