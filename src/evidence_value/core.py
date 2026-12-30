"""Only trusted tests are executed in the inherited isolated worker. Model emits text edits."""
import ast,hashlib,json,re,subprocess,sys,signal
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def load(p):return json.loads(Path(p).read_text())
def dump(p,obj):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\n');t.replace(p)
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def sha(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
def exec_worker(payload):
 try:
  p=subprocess.run([sys.executable,'-I','-S',str(ROOT/'worker.py')],input=json.dumps(payload),text=True,capture_output=True,timeout=5)
  if p.returncode:return None
  return json.loads(p.stdout)
 except (ValueError,subprocess.TimeoutExpired):return None
def execute(code,tests):
 r=exec_worker([code,tests])
 if not isinstance(r,dict) or not r.get('valid') or len(r.get('bits',''))!=len(tests):return None
 return r['bits']
def oracle(code,exprs):
 r=exec_worker(['oracle',code,exprs])
 return r if isinstance(r,list) and len(r)==len(exprs) else [None]*len(exprs)
def monotone(b,a):
 return a is not None and len(b)==len(a) and all(x!='1' or y=='1' for x,y in zip(b,a)) and a.count('1')>b.count('1')
def parse_test(test,code):
 try:
  names={n.name for n in ast.parse(code).body if isinstance(n,ast.FunctionDef)}
  a=ast.parse(test).body[0].test
  if not isinstance(a,ast.Compare) or len(a.ops)!=1 or not isinstance(a.ops[0],ast.Eq):return None
  for e,v in ((a.left,a.comparators[0]),(a.comparators[0],a.left)):
   if any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in names for n in ast.walk(e)):
    # Only independently evaluable candidate-side expression, not expected value.
    return ast.unparse(e),ast.unparse(v)
 except (SyntaxError,AttributeError,IndexError):pass
 return None
def receipts(code,tests,bits):
 parsed=[parse_test(t,code) for t in tests];exprs=[v[0] for v in parsed if v]
 observed=iter(oracle(code,exprs) if exprs else [])
 return [dict(test=t,status='PASS' if b=='1' else 'FAIL',actual=next(observed) if p else None,expected=p[1] if p else None) for t,b,p in zip(tests,bits,parsed)]
def prompt(desc,code,rs):
 numbered='\n'.join(f'{i+1}: {x}' for i,x in enumerate(code.splitlines()))
 rec='\n'.join(f'{r["test"]} -> {r["status"]}; observed candidate output: {r["actual"] if r["actual"] is not None else "unavailable"}' for r in rs)
 return ('Repair the faulty Python function using these measured test results. Preserve tests already passing. Return only one or more existing-line replacements, each as LINE <number>: <replacement text>. Use original line numbers, no deletion, insertion, markdown, explanation or NOCHANGE. At most three distinct lines per attempt. Partial improvement is allowed.\nSpecification:\n'+desc+'\nCurrent code:\n'+numbered+'\nExecuted test receipts:\n'+rec)
def edit_text(old,new):
 a=old.splitlines();b=new.splitlines()
 if len(a)!=len(b):return None
 diff=[(i,x) for i,(old,x) in enumerate(zip(a,b)) if old!=x]
 if not 0<len(diff)<=3:return None
 if any(len(x)-len(x.lstrip())!=len(a[i])-len(a[i].lstrip()) or not x.strip() for i,x in diff):return None
 return '\n'.join(f'LINE {i+1}: {x.strip()}' for i,x in diff)
def patch(code,raw):
 raw=raw.strip()
 # Accept only complete explicitly numbered edits. No inferred repairs.
 lines=code.splitlines();edits={}
 for s in raw.splitlines():
  m=re.fullmatch(r'LINE\s+(\d{1,4}):\s*(\S.*)',s.strip())
  if not m:return None
  i=int(m[1])-1;v=m[2].strip()
  if i in edits or not 0<=i<len(lines) or len(v)>500:return None
  edits[i]=v
 if not 0<len(edits)<=3:return None
 for i,v in edits.items():lines[i]=lines[i][:len(lines[i])-len(lines[i].lstrip())]+v
 result='\n'.join(lines)
 try:ast.parse(result)
 except SyntaxError:return None
 return result
def probe():
 for item,rc in [('probe',0),('deny_open',-signal.SIGSYS)]:
  p=subprocess.run([sys.executable,'-I','-S',str(ROOT/'worker.py')],input=json.dumps([item]),text=True,capture_output=True,timeout=5)
  assert p.returncode==rc,(item,p.returncode)
