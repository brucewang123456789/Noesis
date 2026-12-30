"""Shared model scorer and losses used by training and inference.
Imports torch only when called, allowing the exact planner to run without it."""
import inspect
from .policy_data import prompt_for

def scoring_tokens(tokenizer):
    for yes, no in [('Yes', 'No'), (' Yes', ' No')]:
        y, n = tokenizer.encode(yes, add_special_tokens=False), tokenizer.encode(no, add_special_tokens=False)
        if len(y) == len(n) == 1 and y != n:
            return yes, no, (y[0], n[0])
    raise RuntimeError('No unambiguous single-token Yes/No scoring pair')


def encode_features(tokenizer, features, max_prompt_tokens=512):
    out = [tokenizer.encode(tokenizer.apply_chat_template(
        [{'role':'user','content':prompt_for(f)}], tokenize=False,
        add_generation_prompt=True), add_special_tokens=False) for f in features]
    if not out or not all(0 < len(x) <= max_prompt_tokens for x in out):
        raise ValueError('Invalid action prompt length')
    return out


def score_tokens(model, tokenizer, labels, ids, device, action_chunk=4, order=None):
    import torch
    order = list(range(len(ids))) if order is None else order
    if sorted(order) != list(range(len(ids))) or not ids or action_chunk < 1:
        raise ValueError('Invalid action ordering')
    width = max(map(len, ids))
    out = []
    target = model.get_base_model() if hasattr(model, 'get_base_model') else model
    sig = inspect.signature(target.forward).parameters
    kw = {}
    if 'logits_to_keep' in sig: kw['logits_to_keep'] = 1
    elif 'num_logits_to_keep' in sig: kw['num_logits_to_keep'] = 1
    for i in range(0, len(order), action_chunk):
        seqs = [ids[j] for j in order[i:i+action_chunk]]
        x = torch.tensor([[tokenizer.pad_token_id]*(width-len(s))+s for s in seqs],device=device,dtype=torch.long)
        mask = torch.tensor([[0]*(width-len(s))+[1]*len(s) for s in seqs],device=device,dtype=torch.long)
        pos=(mask.cumsum(-1)-1).masked_fill(mask==0,0)
        logits=model(input_ids=x,attention_mask=mask,position_ids=pos,use_cache=False,**kw).logits[:,-1,:]
        out.append(logits[:,labels[0]].float()-logits[:,labels[1]].float())
    z=torch.cat(out)
    if z.shape!=(len(ids),) or not torch.isfinite(z).all().item():
        raise RuntimeError('Non-finite or malformed root scores')
    return z


def losses(z, q, mode, device):
    import torch
    if mode not in ('regret', 'imitation'):
        raise ValueError(mode)
    q=torch.tensor(q,device=device,dtype=torch.float32)
    if q.shape != z.shape or not torch.isfinite(q).all().item():
        raise ValueError('Invalid target action values')
    pi=torch.softmax(z,dim=0)
    regret=q.max()-q;target=(regret.abs()<1e-7).float();target=target/target.sum()
    loss_r=(pi*regret).sum();loss_ce=-(target*torch.log_softmax(z,dim=0)).sum()
    return (loss_r if mode=='regret' else loss_ce),loss_r,loss_ce


class ModelRootScorer:
    """Wrap an already loaded base/PEFT model; no network access or weight merging."""
    def __init__(self, model, tokenizer, device, *, action_chunk=4, max_prompt_tokens=512):
        self.model, self.tokenizer, self.device = model, tokenizer, device
        self.action_chunk, self.max_prompt_tokens = action_chunk, max_prompt_tokens
        if tokenizer.pad_token_id is None: tokenizer.pad_token = tokenizer.eos_token
        if tokenizer.pad_token_id is None: raise ValueError('Missing padding token')
        self.labels=scoring_tokens(tokenizer)[2]
    def __call__(self, features):
        import torch
        self.model.eval()
        with torch.inference_mode():
            ids=encode_features(self.tokenizer,features,self.max_prompt_tokens)
            return score_tokens(self.model,self.tokenizer,self.labels,ids,self.device,self.action_chunk).cpu().tolist()
