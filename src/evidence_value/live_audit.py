"""Independent actual execution replay of fixed heldout model-selected roots."""
from .core import *
from .math_policy import *
from .policy_data import reconstruct
from .fidelity import build,projections
from .factor_policy import joint
from .strategy import Session,verify_nomination
def verify(root,results,heldout):
 panels={c['group']:c for c in load(ROOT/'panel.json')['heldout']};out=[]
 for rr,choice in zip(heldout[:4],results[:4]):
  cs=[panels[g] for g in rr['groups']];p1,n1=build(cs[0],F(4));p2,n2=build(cs[1],F(4));p=joint(p1,p2);saved=reconstruct(rr)
  assert p.M==saved.M and p.cost==saved.cost and p.candidates==saved.candidates
  names=[(0,x) for x in n1]+[(1,x) for x in n2]
  for i,j in itertools.product(range(p1.n),range(p2.n)):
   world=i*p2.n+j;tw=(i,j);session=Session(p,3)
   q=choice['selected'];first=True
   while True:
    if first:
     first=False
     if q is None:
      _,(kind,k)=p.stop(p.full);d={'action':'nominate','candidate':k} if kind=='commit' else {'action':'defer'}
     else:session.pending=q;d={'action':'query','query':q}
    else:d=session.next()
    if d['action']!='query':break
    idx=d['query'];axis,(jdx,prop)=names[idx];c=cs[axis]
    full=oracle(c['worlds'][tw[axis]]['code'],[c['queries'][jdx]])[0]
    val=full if prop=='full' else projections(full)[prop]
    assert val==p.M[world][idx];assert session.observe(val)['status']=='OBSERVED'
   def check(k):
    cand=(k//p2.n,k%p2.n)
    return all(oracle(c['worlds'][cand[a]]['code'],c['audit_expressions'])==oracle(c['worlds'][tw[a]]['code'],c['audit_expressions']) for a,c in enumerate(cs))
   receipt=verify_nomination(d,check)
   out.append(dict(id=rr['id'],target=world,decision=d,receipt=receipt,observations=session.log))
 dump(Path(root)/'live_audit_rows.json',out)
 report=dict(episodes=len(out),verified=sum(r['receipt']['status']=='VERIFIED' for r in out),wrong=sum(r['receipt']['status']=='REJECTED' for r in out),queries=sum(len(r['observations']) for r in out))
 dump(Path(root)/'live_audit_summary.json',report);print('LIVE_MODEL_ROOT_AUDIT',report,flush=True)
 return report
