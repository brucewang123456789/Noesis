"""Real hardware preflight for a new formal model: one training example only."""
import argparse,hashlib,json,sys
from pathlib import Path
from evidence_value.core import load,digest,dump
from evidence_value.policy_data import loadsplit,F
from evidence_value.model_policy import scoring_tokens,encode_features,score_tokens,losses


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--model-lock',required=True)
    ap.add_argument('--model',required=True)
    ap.add_argument('--repo',required=True)
    ap.add_argument('--output',required=True)
    a=ap.parse_args()
    import torch,torch_npu
    from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
    from peft import LoraConfig,get_peft_model
    assert torch.npu.device_count()==1
    torch.npu.set_device(0);device='npu:0'
    lock=Path(a.model_lock).resolve();entry=load(lock)[a.model];assert entry['repo']==a.repo
    path=Path(entry['path'])
    if not path.is_dir():path=lock.parent/'hf'/('models--'+a.repo.replace('/','--'))/'snapshots'/entry['revision']
    assert path.is_dir()
    files={str(p.relative_to(path)):digest(p) for p in path.rglob('*') if p.is_file()}
    assert files==entry['files']
    tok=AutoTokenizer.from_pretrained(path,local_files_only=True,trust_remote_code=False)
    if tok.pad_token is None:tok.pad_token=tok.eos_token
    assert tok.pad_token_id is not None
    labels=scoring_tokens(tok)[2]
    row=next(r for r in loadsplit('train') if len(set(r['exact_q']))>1)
    ids=encode_features(tok,row['decision_features'],512)
    set_seed(17)
    m,info=AutoModelForCausalLM.from_pretrained(path,local_files_only=True,trust_remote_code=False,dtype=torch.bfloat16,attn_implementation='eager',output_loading_info=True)
    assert not any(info.get(k) for k in ('missing_keys','unexpected_keys','mismatched_keys','error_msgs'))
    m=m.to(device)
    m=get_peft_model(m,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],bias='none',task_type='CAUSAL_LM'))
    for layer in m.modules():
        if isinstance(layer,torch.nn.Dropout):layer.p=0.0
    m.enable_input_require_grads();m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});m.train();m.config.use_cache=False
    params=[p for p in m.parameters() if p.requires_grad]
    assert params
    gradient={}
    for mode in ('imitation','regret'):
        m.zero_grad(set_to_none=True)
        z=score_tokens(m,tok,labels,ids,device,4)
        loss,_,_=losses(z,[float(F(q)) for q in row['exact_q']],mode,device)
        loss.backward()
        grad=float(torch.nn.utils.clip_grad_norm_(params,1.))
        assert grad>0 and torch.isfinite(torch.tensor(grad)).item()
        gradient[mode]=grad
    dump(a.output,dict(status='FORMAL_MODEL_ABI_PASS',model=a.model,revision=entry['revision'],labels=labels,gradient=gradient,training_source=row['id'],formal_test_read=False))
    print('FORMAL_MODEL_ABI_PASS',a.model,gradient,flush=True)

if __name__=='__main__': main()
