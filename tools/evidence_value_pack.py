"""Export each run atomically, with adapter files retained in the run and ZIP."""
import hashlib
import json
import sys
import zipfile
from pathlib import Path
from evidence_value.core import digest, dump, load

def main():
    root=Path(sys.argv[1]).resolve()
    rc=int(sys.argv[2])
    status=root/'status.json'
    st=load(status) if status.exists() else {"status":"FAILED","formal_started":False}
    st['exit_code']=rc
    dump(status,st)
    files={str(p.relative_to(root)):digest(p) for p in sorted(root.rglob('*'))
           if p.is_file() and not p.is_symlink() and p.name not in ('SHA256SUMS.json','evidence_value.zip','evidence_value.zip.tmp')}
    dump(root/'SHA256SUMS.json',files)
    target=root/'evidence_value.zip'
    tmp=target.with_suffix('.zip.tmp')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files): z.write(root/name,name)
        z.write(root/'SHA256SUMS.json','SHA256SUMS.json')
    with zipfile.ZipFile(tmp) as z:
        if z.testzip() is not None or any(hashlib.sha256(z.read(n)).hexdigest()!=h for n,h in files.items()):
            raise RuntimeError('Evidence ZIP verification failed')
    tmp.replace(target)
    print('EVIDENCE',target,digest(target),flush=True)
    print('STATUS',st['status'],flush=True)

if __name__=='__main__': main()
