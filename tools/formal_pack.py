"""Publish evidence only, retaining local adapter bytes and their recorded hashes."""
import hashlib,json,zipfile,sys
from pathlib import Path
from evidence_value.core import digest,dump

SUFFIXES={'.safetensors','.bin','.pt','.pth','.ckpt','.npz'}

def pack(root):
    root=Path(root).resolve()
    target=root/'formal_results_only.zip';tmp=root/'formal_results_only.tmp'
    kept={};excluded={}
    for p in sorted(root.rglob('*')):
        if not p.is_file() or p.is_symlink() or p in (target,tmp):continue
        n=str(p.relative_to(root))
        if p.suffix.lower() in SUFFIXES:excluded[n]=digest(p)
        else:kept[n]=digest(p)
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n in kept:z.write(root/n,n)
        z.writestr('ARCHIVE_SHA256SUMS.json',json.dumps(kept,indent=2))
        z.writestr('ARCHIVE_EXCLUDED_WEIGHTS.json',json.dumps(excluded,indent=2))
    with zipfile.ZipFile(tmp) as z:
        assert z.testzip() is None
        for n,h in kept.items():assert hashlib.sha256(z.read(n)).hexdigest()==h
        assert set(z.namelist())==set(kept)|{'ARCHIVE_SHA256SUMS.json','ARCHIVE_EXCLUDED_WEIGHTS.json'}
    tmp.replace(target)
    print('FORMAL_EVIDENCE',target,digest(target),len(kept),'excluded_weights',len(excluded),flush=True)
    return target
if __name__=='__main__':pack(sys.argv[1])
