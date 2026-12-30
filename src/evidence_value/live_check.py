from .core import *
from .math_policy import *
from .strategy import *
from .fidelity import build,projections
from .factor_policy import joint
import itertools
def main():
 probe();rows=sorted(load('panel.json')['heldout'],key=lambda r:sha(['factor-pair',r['group']]))
 pairs=list(zip(rows[::2],rows[1::2]))[:4];out=[]
 for ca,cb in pairs:
  pa,na=build(ca,F(4));pb,nb=build(cb,F(4));p=joint(pa,pb)
  names=[(0,x) for x in na]+[(1,x) for x in nb]
  for i,j in itertools.product(range(pa.n),range(pb.n)):
   target=i*pb.n+j;session=Session(p,3);cs=(ca,cb);tw=(i,j)
   while True:
    d=session.next()
    if d['action']!='query':break
    q=d['query'];axis,(idx,prop)=names[q]
    c=cs[axis];world=c['worlds'][tw[axis]]
    full=oracle(world['code'],[c['queries'][idx]])[0]
    observed=full if prop=='full' else projections(full)[prop]
    assert observed==p.M[target][q]
    assert session.observe(observed)['status']=='OBSERVED'
   def check(k):
    cand=(k//pb.n,k%pb.n)
    return all(oracle(c['worlds'][cand[a]]['code'],c['audit_expressions'])==oracle(c['worlds'][tw[a]]['code'],c['audit_expressions']) for a,c in enumerate(cs))
   receipt=verify_nomination(d,check);assert receipt['status']!='REJECTED'
   if receipt['status']=='VERIFIED':assert receipt['candidate']==target and target in p.candidates
   out.append(dict(pair=ca['id']+'+'+cb['id'],target=target,observations=session.log,decision=d,receipt=receipt))
 # Unexpected observation must not result in nomination.
 p=Problem([[0,0],[1,1]],[F(1,20)]*2)
 s=Session(p,2);assert s.next()['action']=='query' and s.observe('out-of-model')['status']=='OUTSIDE_MODEL_DEFER' and s.next()['action']=='defer'
 dump('live_rows.json',out);report=dict(episodes=len(out),queries=sum(len(r['observations']) for r in out),verified=sum(r['receipt']['status']=='VERIFIED' for r in out),wrong=sum(r['receipt']['status']=='REJECTED' for r in out),out_of_model='DEFER')
 print('LIVE_EXECUTION_PASS',report,flush=True);dump('live_results.json',report)
if __name__=='__main__':main()
