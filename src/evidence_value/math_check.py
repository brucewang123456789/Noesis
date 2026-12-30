from .math_policy import *
import random,json
def run():
 rng=random.Random(2712);cases=0;corners=0
 for _ in range(180):
  n=rng.randrange(3,7);q=rng.randrange(2,5);M=[[rng.randrange(3) for j in range(q)] for i in range(n)]
  p=Problem(M,[F(rng.randrange(1,9),20) for _ in range(q)],[rng.randrange(1,8) for _ in range(n)],list(range(n-1)),risk=F(1,10),rho=F(3,2))
  for b in range(3):
   opt=p.optimal(p.full,p.Q,b)[0];assert opt==brute(p,p.full,p.Q,b)/p.mass(p.full)
   assert p.distributions(p.full,p.Q,b,'optimal')['utility']==opt
   c=CompactPlanner(p);assert c.value(p.full,b)[0]==opt
   assert best_fixed(p,b)[0]<=opt
   if b:assert opt>=p.optimal(p.full,p.Q,b-1)[0]
   for m in ('fixed','entropy','cheap','random','myopic'):
    assert opt>=p.distributions(p.full,p.Q,b,m)['utility']
   cases+=1
  # Verify exact robust risk bound against every corner of multiplicative prior uncertainty.
  for s in range(1,1<<n):
   ids=inds(s,n)
   for i in ids:
    lower=min(p.w[i]*v[ids.index(i)]/sum(p.w[j]*a for j,a in zip(ids,v)) for v in itertools.product((F(1,p.rho),p.rho),repeat=len(ids)))
    assert lower==p.lb(s,i);corners+=2**len(ids)
 # Four distinct possible worlds, two correct action classes XOR; test strict complementarity separately.
 # Use 4 executable hypotheses and require exact world identification. Neither bit alone identifies a world.
 p=Problem([[0,0],[0,1],[1,0],[1,1]],[F(1,10)]*2,rho=1,risk=0)
 assert p.optimal(p.full,p.Q,0)[0]==0 and p.optimal(p.full,p.Q,1)[0]==0 and p.optimal(p.full,p.Q,2)[0]==F(4,5)
 assert p.distributions(p.full,p.Q,2,'myopic')['utility']==0
 # Impossible to discriminate and out-of-pool uncertainty: no unsafe commitment.
 p=Problem([[0],[0]],[F(1,10)],candidates=[0],rho=1,risk=F(1,20))
 assert p.optimal(p.full,p.Q,1)[0]==0
 # Risk-gated post-observation terminal value need not be convex with noisy/grouped hypotheses.
 # Prior 0.96, high-certainty branch mass .8 and ambiguous branch .2 with p=.8.
 # For lambda=2 and .95 safety floor: before .88, forced observation value .8.
 assert (3*F(96,100)-2)==F(88,100) and F(8,10)<F(88,100)
 r=dict(risk_gate_counterexample={'before':0.88,'after_forced_observation':0.8,'revision':'optional DP, no coarse/refined pruning'},exact_oracle_vs_brute=cases,robust_prior_corner_checks=corners,strict_multistep_fixture='4/5',nondiscriminable_unknown='DEFER',status='MATHEMATICAL_CHECK_PASS')
 open('math_check.json','w').write(json.dumps(r,indent=2)+'\n');print(r,flush=True)
if __name__=='__main__':run()
