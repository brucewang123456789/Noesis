"""Real Ascend operator/runtime check. No CPU fallback or training/model download."""
import ctypes
import importlib.metadata as md
import json
import sys
from pathlib import Path

STACK={
 "transformers":"5.3.0",
 "peft":"0.18.1",
 "accelerate":"1.12.0",
 "huggingface-hub":"1.33.0",
 "tokenizers":"0.22.2",
}


def require(ok,msg):
    if not ok: raise RuntimeError(msg)


def probe():
    import torch,torch_npu
    import torch.nn.functional as F
    require(sys.version_info[:2]==(3,11),"Reference Ascend profile requires Python 3.11")
    for name,want in STACK.items(): require(md.version(name)==want, "Unexpected "+name+" version")
    require(torch.__version__.split("+")[0].startswith("2.9.") and torch_npu.__version__.split("+")[0].startswith("2.9."),"Expected CANN-compatible Torch 2.9")
    require(torch.npu.is_available() and torch.npu.device_count()==1,"Exactly one visible real NPU required")
    torch.npu.set_device(0)
    dev="npu:0"
    ctypes.CDLL("libseccomp.so.2")
    a=torch.ones((16,16),device=dev,dtype=torch.bfloat16,requires_grad=True)
    y=a@a
    require(y.device.type=="npu" and float(y[0,0])==16,"BF16 matmul failed")
    y.float().mean().backward()
    require(a.grad is not None and torch.isfinite(a.grad).all().item(),"BF16 gradient failed")
    for c,length,kernel in [(64,1,4),(64,128,4),(1024,128,4),(64,64,3)]:
        x=torch.randn(1,c,length,device=dev,dtype=torch.bfloat16,requires_grad=True)
        w=torch.randn(c,1,kernel,device=dev,dtype=torch.bfloat16,requires_grad=True)
        y=F.silu(F.conv1d(x,w,padding=kernel-1,groups=c)[...,:length])
        require(y.device.type=="npu" and tuple(y.shape)==(1,c,length),"Unexpected depthwise Conv1d result")
        y.float().square().mean().backward();torch.npu.synchronize()
        require(all(t is not None and torch.isfinite(t).all().item() for t in (y,x.grad,w.grad)),"Non-finite Conv1d gradient")
        print("NPU_CONV1D_FORWARD_BACKWARD_PASS",c,length,kernel,flush=True)
    q=torch.randn(1,4,32,16,device=dev,dtype=torch.bfloat16,requires_grad=True)
    k=torch.randn_like(q,requires_grad=True)
    y=(q@k.transpose(-2,-1)).float().softmax(-1).cumsum(-1)
    y.square().mean().backward();torch.npu.synchronize()
    require(torch.isfinite(q.grad).all().item() and torch.isfinite(k.grad).all().item(),"Attention gradient failed")
    print("NPU_OPERATOR_PREFLIGHT_PASS",torch.npu.get_device_name(0),flush=True)
    return {"device":torch.npu.get_device_name(0),"torch":torch.__version__,"torch_npu":torch_npu.__version__,"versions":{k:md.version(k) for k in STACK}}

if __name__=="__main__":
    result=probe()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+"\n")
