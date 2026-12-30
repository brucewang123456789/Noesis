"""Real torch/Transformers/PEFT CPU forward/backward, no 7B weight download.

Run under requirements.evidence-value.txt with a CPU torch installation.
The tiny randomly initialized HF model is strictly a software test, not a
stand-in for the observed Ascend performance result.
"""
import math
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
import torch
from transformers import Qwen2Config, Qwen2ForCausalLM
from peft import LoraConfig,get_peft_model
from evidence_value.model_policy import score_tokens,losses,ModelRootScorer
from evidence_value import Problem,RootSession


class TinyTokenizer:
    pad_token_id=0
    def encode(self,text,add_special_tokens=False):
        if text in ('Yes','No'):return [7 if text=='Yes' else 8]
        return [1]+[3+(ord(c)%27) for c in text[:40]]
    def apply_chat_template(self,msgs,tokenize=False,add_generation_prompt=True):
        return msgs[0]['content']+'\nAssistant:'

def init():
    torch.manual_seed(17)
    model=Qwen2ForCausalLM(Qwen2Config(vocab_size=64,hidden_size=32,intermediate_size=64,
      num_hidden_layers=2,num_attention_heads=4,num_key_value_heads=2,max_position_embeddings=256,
      attention_dropout=0.,pad_token_id=0,bos_token_id=1,eos_token_id=2))
    return get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],bias='none',task_type='CAUSAL_LM'))

def main():
    torch.set_num_threads(1)
    z=torch.tensor([.2,-.4,.7],requires_grad=True)
    q=torch.tensor([.4,.1,.8])
    l,_,_=losses(z,q.tolist(),'regret','cpu')
    g=torch.autograd.grad(l,z)[0]
    p=z.softmax(0);r=q.max()-q
    torch.testing.assert_close(g,p*(r-(p*r).sum()),atol=1e-6,rtol=1e-6)
    tok=TinyTokenizer();ids=[[1,3,4,6],[1,8],[1,9,10],[1,5,2,9,3]]
    weights=[]
    for mode in ('imitation','regret'):
        model=init();model.eval()
        z=score_tokens(model,tok,(7,8),ids,'cpu',2)
        reverse=score_tokens(model,tok,(7,8),ids,'cpu',2,[3,2,1,0]).flip(0)
        torch.testing.assert_close(z,reverse,atol=1e-6,rtol=1e-5)
        full=score_tokens(model,tok,(7,8),ids,'cpu',4)
        torch.testing.assert_close(z,full,atol=1e-6,rtol=1e-5)
        params=[p for p in model.parameters() if p.requires_grad]
        before=[p.detach().clone() for p in params]
        opt=torch.optim.AdamW(params,lr=3e-5,weight_decay=0.)
        l,_,_=losses(z,[.5,.3,.7,0],mode,'cpu');l.backward()
        grad=torch.nn.utils.clip_grad_norm_(params,1.)
        assert torch.isfinite(grad) and grad>0
        opt.step()
        assert any(not torch.equal(a,b) for a,b in zip(before,params))
        weights.append(before)
        # Also exercise installed public inference API against actual model logits.
        scorer=ModelRootScorer(model,tok,'cpu',action_chunk=2)
        problem=Problem([[0,0],[0,1],[1,0],[1,1]],[.1,.1],rho=1,risk=0)
        session=RootSession(problem,scorer)
        assert session.next()['action'] in ('query','defer')
    assert all(torch.equal(a,b) for a,b in zip(*weights))
    print('EVIDENCE_VALUE_REAL_MODEL_CPU_PASS',torch.__version__)
if __name__=='__main__':main()
