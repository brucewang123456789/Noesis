from .policy_data import *
from .model_policy import scoring_tokens, encode_features, score_tokens, losses as shared_losses
from .formal_data import formal_rows, ROOT as FORMAL_ROOT
import os,gc,inspect,time
from pathlib import Path
PACKAGE = Path(__file__).resolve().parent
DEFAULT_PROTOCOL = P

def main():
 import argparse
 import torch, torch_npu
 from transformers import AutoModelForCausalLM, AutoTokenizer, set_seed
 from peft import LoraConfig,get_peft_model
 ap=argparse.ArgumentParser(description="Frozen confirmatory experiment on previously unseen source pairs; one model and seed per isolated run.")
 ap.add_argument("--output",required=True)
 ap.add_argument("--model-lock",required=True)
 ap.add_argument("--model-path")
 ap.add_argument("--model",default="qwen25-coder-7b")
 ap.add_argument("--repo",default="Qwen/Qwen2.5-Coder-7B-Instruct")
 ap.add_argument("--seed",type=int,choices=[17,29,43],default=17)
 ap.add_argument("--stage",choices=["formal"],default="formal")
 args=ap.parse_args()
 if sys.flags.optimize: raise RuntimeError("Run without Python -O")

 ROOT=Path(args.output).resolve();ROOT.mkdir(exist_ok=True)
 P=dict(DEFAULT_PROTOCOL,seed=args.seed,model=args.model,repo=args.repo)
 P['formal_enabled']=True
 P['formal_panel_sha256']=digest(FORMAL_ROOT/'supervision_formal.json')
 P['formal_study_protocol_sha256']=digest(FORMAL_ROOT/'protocol.json')
 dump(ROOT/'protocol.json',P)
 assert torch.npu.device_count()==1
 torch.npu.set_device(0);DEV='npu:0'
 lock=Path(args.model_lock).resolve();entry=load(lock)[P['model']];assert entry['repo']==P['repo']
 path=Path(args.model_path or entry['path']).resolve()
 if not path.is_dir():path=lock.parent/'hf'/('models--'+P['repo'].replace('/','--'))/'snapshots'/entry['revision']
 assert path.is_dir()
 files={str(p.relative_to(path)):digest(p) for p in path.rglob('*') if p.is_file()};assert files==entry['files']
 if P['model']=='qwen25-coder-7b':
  reference=load(PACKAGE/'qwen_reference_model.json')
  assert entry['revision']==reference['revision'] and files==reference['files'], 'reference Qwen checkpoint changed'
 dump(ROOT/'identity.json',dict(model=P['model'],revision=entry['revision'],files=files))
 print('MODEL_VERIFIED',P['model'],flush=True)
 tok=AutoTokenizer.from_pretrained(path,local_files_only=True,trust_remote_code=False)
 if tok.pad_token is None:tok.pad_token=tok.eos_token
 assert tok.pad_token_id is not None
 yes,no,labels=scoring_tokens(tok)
 print('SCORING_TOKENS',yes,no,labels,flush=True)
 def encode(r):
  return encode_features(tok,r['decision_features'],P['max_prompt_tokens'])
 train_rows=loadsplit('train');heldout=formal_rows()
 inputs={r['id']:encode(r) for r in train_rows+heldout}
 dump(ROOT/'token_manifest.json',dict(scoring_tokens=labels,train=[dict(id=r['id'],tokens=inputs[r['id']],actions=r['action_ids']) for r in train_rows],heldout=[dict(id=r['id'],tokens=inputs[r['id']],actions=r['action_ids']) for r in heldout]))
 def init(train):
  set_seed(P['seed'])
  m,info=AutoModelForCausalLM.from_pretrained(path,local_files_only=True,trust_remote_code=False,dtype=torch.bfloat16,attn_implementation='eager',output_loading_info=True)
  assert not any(info.get(k) for k in ('missing_keys','unexpected_keys','mismatched_keys','error_msgs'))
  m=m.to(DEV)
  if train:
   m=get_peft_model(m,LoraConfig(r=P['rank'],lora_alpha=P['alpha'],lora_dropout=0.,target_modules=['q_proj','v_proj'],bias='none',task_type='CAUSAL_LM'))
   for layer in m.modules():
    if isinstance(layer,torch.nn.Dropout):layer.p=0.0
   m.enable_input_require_grads();m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});m.train()
  else:m.eval()
  m.config.use_cache=False
  return m
 def param_hash(m):
  h=hashlib.sha256()
  for n,p in sorted(m.named_parameters()):
   if p.requires_grad:h.update(n.encode());h.update(p.detach().float().cpu().contiguous().numpy().tobytes())
  return h.hexdigest()
 def scores(m,record,order=None):
  return score_tokens(m,tok,labels,inputs[record['id']],DEV,P['action_chunk'],order)
 def losses(z,q,mode):
  return shared_losses(z,q,mode,DEV)
 # Exact analytic objective check on actual NPU; tests gradient, not just import.
 z=torch.tensor([.2,-.4,.7],device=DEV,requires_grad=True);q=torch.tensor([.4,.1,.8],device=DEV)
 p=z.softmax(0);r=q.max()-q;loss=(p*r).sum();g=torch.autograd.grad(loss,z)[0]
 assert torch.allclose(g,p*(r-(p*r).sum()),atol=1e-6,rtol=1e-6)
 print('NPU_REGRET_GRADIENT_PASS',flush=True)
 def train(m,mode,folder):
  before=param_hash(m);params=[p for p in m.parameters() if p.requires_grad];assert params and all('lora_' in n for n,p in m.named_parameters() if p.requires_grad)
  opt=torch.optim.AdamW(params,lr=P['learning_rate'],weight_decay=0.);step=0
  for epoch in range(P['epochs']):
   ids=list(range(len(train_rows)));random.Random(P['seed']+epoch).shuffle(ids)
   for j in range(0,len(ids),P['gradient_accumulation']):
    chunk=ids[j:j+P['gradient_accumulation']];opt.zero_grad(set_to_none=True);stats=[]
    for k in chunk:
     row=train_rows[k];order=list(range(len(row['exact_q'])));random.Random(P['seed']+epoch*101+k).shuffle(order)
     z=scores(m,row,order);qq=[float(F(row['exact_q'][i])) for i in order]
     loss,reg,ce=losses(z,qq,mode);vals=[float(x.detach()) for x in (loss,reg,ce)];assert all(math.isfinite(x) for x in vals)
     (loss/len(chunk)).backward();stats.append(vals)
    norm=float(torch.nn.utils.clip_grad_norm_(params,P['grad_clip']));assert math.isfinite(norm)
    opt.step();step+=1;log=dict(step=step,epoch=epoch+1,loss=sum(x[0] for x in stats)/len(stats),expected_regret=sum(x[1] for x in stats)/len(stats),imitation_ce=sum(x[2] for x in stats)/len(stats),grad_norm=norm)
    with (folder/'loss.jsonl').open('a') as f:print(json.dumps(log),file=f)
    print('FIT',mode,log,flush=True)
  after=param_hash(m);assert before!=after
  m.save_pretrained(folder/'adapter')
  dump(folder/'train_status.json',dict(init=before,end=after,steps=step,input_sha256=digest(ROOT/'token_manifest.json'),adapter_hashes={x.name:digest(x) for x in (folder/'adapter').iterdir() if x.is_file()}))
  m.gradient_checkpointing_disable();m.eval()
 @torch.inference_mode()
 def evaluate(m,mode,folder):
  m.eval();out=[]
  for row in heldout:
   z=scores(m,row);probs=z.softmax(0).cpu().tolist();zv=z.cpu().tolist();idx=int(z.argmax())
   p=reconstruct(row);metrics=[root_outcome(p,q) for q in row['action_ids']]
   assert all(a['utility']==F(q) for a,q in zip(metrics,row['exact_q']))
   expected={k:sum(prob*float(v[k]) for prob,v in zip(probs,metrics)) for k in ('correct','wrong','defer','cost','utility')}
   greedy={k:float(v) for k,v in metrics[idx].items()}
   assert expected['wrong']<1e-8 and greedy['wrong']==0
   # Independently check ordering on four fixed held-out scenes, score same feature records reversed.
   equiv=None
   if len(out)<4:
    order=list(reversed(range(len(zv))));z2=scores(m,row,order).flip(0).cpu().tolist()
    equiv=max(abs(a-b) for a,b in zip(zv,z2));assert math.isfinite(equiv)
   r=dict(id=row['id'],groups=row['groups'],action_ids=row['action_ids'],probabilities=probs,scores=zv,selected=row['action_ids'][idx],
     expected=expected,greedy=greedy,regret=float(F(row['exact_optimal']))-expected['utility'],order_score_delta=equiv)
   out.append(r);dump(folder/'rows.json',out);print('EVAL',mode,row['id'],round(expected['utility'],4),round(greedy['utility'],4),flush=True)
  return out
 def summary(rows):
  return dict(n=len(rows),expected={k:sum(x['expected'][k] for x in rows)/len(rows) for k in ('utility','correct','wrong','defer','cost')},
    greedy={k:sum(x['greedy'][k] for x in rows)/len(rows) for k in ('utility','correct','wrong','defer','cost')},
    mean_regret=sum(x['regret'] for x in rows)/len(rows),max_order_score_delta=max(x['order_score_delta'] for x in rows if x['order_score_delta'] is not None))
 results={};timings={}
 for mode in ('base','imitation','regret'):
  folder=ROOT/mode;folder.mkdir()
  torch.npu.synchronize();begin=time.monotonic()
  m=init(mode!='base');torch.npu.synchronize();loaded=time.monotonic()
  try:
   if hasattr(torch.npu,'reset_peak_memory_stats'):torch.npu.reset_peak_memory_stats()
  except (RuntimeError,AttributeError):pass
  if mode!='base':train(m,mode,folder)
  torch.npu.synchronize();trained=time.monotonic()
  results[mode]=evaluate(m,mode,folder);torch.npu.synchronize();evaluated=time.monotonic()
  def read_memory(name):
   try:return int(getattr(torch.npu,name)())
   except (RuntimeError,AttributeError):return None
  timing=dict(load_seconds=loaded-begin,train_seconds=trained-loaded,eval_seconds=evaluated-trained,
   peak_allocated_bytes=read_memory('max_memory_allocated'),
   peak_reserved_bytes=read_memory('max_memory_reserved'),
   device=torch.npu.get_device_name(0),backbone_dtype='bfloat16',training_updates=54 if mode!='base' else 0,
   training_pairs=len(train_rows),eval_pairs=len(heldout))
  timings[mode]=timing;dump(folder/'timing.json',timing);print('METRICS',mode,summary(results[mode]),flush=True)
  del m;gc.collect();torch.npu.empty_cache()
 a,b=[load(ROOT/k/'train_status.json') for k in ('imitation','regret')];assert (a['init'],a['input_sha256'],a['steps'])==(b['init'],b['input_sha256'],b['steps'])
 metrics={k:summary(v) for k,v in results.items()}
 # Formal efficacy never changes the run schedule; all predeclared arms are reported.
 from . import live_audit
 live_audit.ROOT=FORMAL_ROOT
 live={}
 for arm in ('base','imitation','regret'):
  began=time.monotonic();live[arm]=live_audit.verify(ROOT/arm,results[arm],heldout)
  timings[arm]['live_audit_seconds']=time.monotonic()-began;dump(ROOT/arm/'timing.json',timings[arm])
 for a in ('base','imitation','regret'):
  assert live[a]['wrong']==0
 status=dict(status='FORMAL_RUN_COMPLETE',metrics=metrics,live_audits=live,matched=True,formal_started=True,study_stage='formal',seed=P['seed'],model=P['model'])
 dump(ROOT/'status.json',status);print('FORMAL_RUN_COMPLETE',P['model'],P['seed'],flush=True)

if __name__=="__main__": main()
