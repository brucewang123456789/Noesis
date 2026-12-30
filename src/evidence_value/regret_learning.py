"""Direct expected decision-regret objective and matched oracle-imitation CPU control."""
from .core import *
from .learn_policy import build_pairs,root_values,execute_root
import numpy as np
from fractions import Fraction
def examples(pairs):
 result=[]
 for pair in pairs:
  p,rows,stop=root_values(pair)
  fs=[r['features']+[1.] for r in rows]+[[0.]*13+[0.]]
  qs=[r['q3'] for r in rows]+[stop]
  result.append(dict(id='+'.join(c['id'] for c in pair),p=p,features=fs,q=np.array(qs),actions=[r['q'] for r in rows]+[None]))
 return result
def tensor(rows,mean,sd):
 n=len(rows);k=max(len(r['q']) for r in rows);d=len(mean)
 X=np.zeros((n,k,d));mask=np.zeros((n,k),bool);Q=np.zeros((n,k));T=np.zeros((n,k))
 for i,r in enumerate(rows):
  m=len(r['q']);X[i,:m]=(r['features']-mean)/sd;mask[i,:m]=1;Q[i,:m]=r['q']
  opt=np.isclose(r['q'],max(r['q']),rtol=0,atol=1e-10);T[i,:m]=opt/opt.sum()
 return X,mask,Q,T
def softmax(z,mask):
 z=np.where(mask,z,-1e9);z=z-np.max(z,axis=1,keepdims=True);p=np.exp(z)*mask;return p/p.sum(axis=1,keepdims=True)
def fit(data,seed,mode):
 X,mask,Q,T=data;n,k,d=X.shape;rng=np.random.default_rng(seed);par=[rng.normal(0,.15,(d,32)),np.zeros(32),rng.normal(0,.15,(32,1)),np.zeros(1)]
 m=[np.zeros_like(x) for x in par];v=[np.zeros_like(x) for x in par];logs=[]
 for step in range(1,401):
  W,b,V,c=par;H=np.tanh(X@W+b);Z=(H@V+c).squeeze(-1);P=softmax(Z,mask)
  reg=np.max(np.where(mask,Q,-1e9),axis=1,keepdims=True)-Q
  if mode=='regret':
   loss=(P*reg).sum(axis=1).mean();Dz=P*(reg-(P*reg).sum(axis=1,keepdims=True))/n
  else:
   loss=-(T*np.log(np.maximum(P,1e-15))).sum(axis=1).mean();Dz=(P-T)/n
  assert np.isfinite(loss);Dz*=mask
  gV=H.reshape(-1,32).T@Dz.reshape(-1,1);gc=np.array([Dz.sum()])
  dh=Dz[:,:,None]*V.T*(1-H**2);gW=X.reshape(-1,d).T@dh.reshape(-1,32);gb=dh.sum(axis=(0,1))
  for j,g in enumerate([gW,gb,gV,gc]):
   # Same optimizer schedule, initialization and features across objectives.
   g+=1e-4*par[j];m[j]=.9*m[j]+.1*g;v[j]=.999*v[j]+.001*g*g
   par[j]-=.003*(m[j]/(1-.9**step))/(np.sqrt(v[j]/(1-.999**step))+1e-8)
  if step in (1,100,200,400):logs.append(dict(step=step,loss=float(loss),expected_regret=float((P*reg).sum(axis=1).mean())))
 return par,logs
def prediction(par,X,mask):
 W,b,V,c=par;return softmax((np.tanh(X@W+b)@V+c).squeeze(-1),mask)
def evaluate(par,data,rows):
 P=prediction(par,data[0],data[1]);out=[]
 for i,r in enumerate(rows):
  v=r['q'];p=P[i,:len(v)];j=int(np.argmax(p))
  # Real utility for each root decision is exact, with exact posterior gate for the remaining steps.
  outcomes=[execute_root(r['p'],a) for a in r['actions']]
  for q,m in zip(v,outcomes):assert abs(float(q)-m['utility'])<1e-8
  expected={k:float(sum(x*m[k] for x,m in zip(p,outcomes))) for k in ('correct','wrong','defer','cost','utility')}
  assert expected['wrong']<1e-12 and outcomes[j]['wrong']==0
  regret=float(max(v)-expected['utility']);assert abs(regret-float(np.dot(p,max(v)-v)))<1e-8
  out.append(dict(id=r['id'],stochastic=expected,greedy=outcomes[j],oracle=float(max(v)),expected_regret=regret))
 return out
def summary(rows):
 return {k:{m:float(np.mean([r[k][m] for r in rows])) for m in ('utility','correct','wrong','cost')} for k in ('stochastic','greedy')}
def main():
 panel=load('panel.json');dev=build_pairs(panel['development']);test=build_pairs(panel['heldout'])
 train=examples(dev[18:]);cal=examples(dev[:18]);held=examples(test)
 f=np.concatenate([r['features'] for r in train],axis=0);mean=f.mean(axis=0);sd=f.std(axis=0);sd[sd<1e-8]=1.
 tr,ca,te=[tensor(r,mean,sd) for r in (train,cal,held)]
 # Analytic gradient cross-check for direct expected regret, independent central difference.
 z=np.array([.1,-.6,.5]);r=np.array([0.,.2,.8]);p=np.exp(z)/np.exp(z).sum();g=p*(r-p@r)
 def loss(z):
  p=np.exp(z)/np.exp(z).sum();return p@r
 fd=np.array([(loss(z+np.eye(3)[i]*1e-5)-loss(z-np.eye(3)[i]*1e-5))/2e-5 for i in range(3)])
 assert np.max(np.abs(g-fd))<1e-8
 results=[]
 for s in (17,29,43):
  row={'seed':s}
  for mode in ('imitation','regret'):
   par,logs=fit(tr,s,mode);np.savez_compressed(f'{mode}_{s}_weights.npz',W=par[0],b=par[1],V=par[2],c=par[3],mean=mean,sd=sd);a=evaluate(par,ca,cal);b=evaluate(par,te,held)
   dump(f'{mode}_{s}_heldout.json',b);dump(f'{mode}_{s}_training.json',logs)
   row[mode]=dict(calibration=summary(a),heldout=summary(b),train=logs)
  results.append(row);print('SEED',row,flush=True)
 report=dict(train=len(train),calibration=len(cal),heldout=len(held),gradient_error=float(np.max(np.abs(g-fd))),seeds=results,
  aggregate={mode:{kind:float(np.mean([r[mode]['heldout'][kind]['utility'] for r in results])) for kind in ('stochastic','greedy')} for mode in ('imitation','regret')})
 dump('regret_results.json',report);print('REGRET_RESULT',report['aggregate'],flush=True)
if __name__=='__main__':main()
