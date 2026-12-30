from .core import *
import copy,random
def fingerprint(code):
 tree=ast.parse(code)
 for n in ast.walk(tree):
  if isinstance(n,ast.Name):n.id='v'
  elif isinstance(n,ast.arg):n.arg='v'
  elif isinstance(n,ast.FunctionDef):n.name='f'
  elif isinstance(n,ast.Constant):n.value='c'
 return sha(ast.dump(tree,include_attributes=False))
def ops(tree):
 ans=[]
 for i,n in enumerate(ast.walk(tree)):
  if isinstance(n,ast.Constant) and type(n.value) is int and abs(n.value)<100:
   ans.extend((i,'value',n.value+d) for d in (-1,1,2))
  elif isinstance(n,ast.BinOp) and type(n.op) in (ast.Add,ast.Sub,ast.Mult,ast.Mod,ast.FloorDiv):
   ans.extend((i,'op',t) for t in (ast.Add,ast.Sub,ast.Mult,ast.Mod,ast.FloorDiv) if type(n.op)!=t)
  elif isinstance(n,ast.Compare) and len(n.ops)==1 and type(n.ops[0]) in (ast.Eq,ast.NotEq,ast.Lt,ast.Gt,ast.LtE,ast.GtE):
   ans.extend((i,'ops',t) for t in (ast.Eq,ast.NotEq,ast.Lt,ast.Gt,ast.LtE,ast.GtE) if type(n.ops[0])!=t)
 return ans
def mutate(tree,edits):
 t=copy.deepcopy(tree);nodes=list(ast.walk(t))
 for i,k,v in edits:setattr(nodes[i],k,v if k=='value' else v() if k=='op' else [v()])
 return ast.unparse(t)
def new_tests(ref,old,rng):
 """Generate fresh input expressions only; obtain outcomes by actual reference execution."""
 names={n.name for n in ast.parse(ref).body if isinstance(n,ast.FunctionDef)}
 exprs=[];oldexpr=set()
 for test in old:
  t=ast.parse(test)
  if len(t.body)!=1 or not isinstance(t.body[0],ast.Assert):continue
  a=t.body[0].test
  if not isinstance(a,ast.Compare) or len(a.ops)!=1 or not isinstance(a.ops[0],ast.Eq):continue
  for expr in [a.left,a.comparators[0]]:
   if not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in names for n in ast.walk(expr)):continue
   oldexpr.add(ast.unparse(expr))
   for i,n in enumerate(ast.walk(expr)):
    if isinstance(n,ast.Constant) and type(n.value) is int and abs(n.value)<500:
     vals=[n.value-1,n.value+1,0,1,-1,n.value*2]
    elif isinstance(n,ast.Constant) and type(n.value) is str and len(n.value)<=100:
     vals=[n.value[::-1],n.value.lower(),n.value.upper(),n.value+'a',n.value[:-1]]
    elif isinstance(n,ast.List) and 1<len(n.elts)<=20:
     vals=[list(reversed(n.elts)),n.elts[:-1],n.elts+[n.elts[0]]]
    else:continue
    for v in vals:
     c=copy.deepcopy(expr);m=list(ast.walk(c))[i]
     if isinstance(m,ast.List):m.elts=copy.deepcopy(v)
     else:m.value=v
     exprs.append(ast.unparse(c))
 exprs=sorted(set(exprs)-oldexpr);rng.shuffle(exprs);exprs=exprs[:18]
 if not exprs:return []
 try:
  p=subprocess.run([sys.executable,'-I','-S',str(ROOT/'worker.py')],input=json.dumps(['oracle',ref,exprs]),text=True,capture_output=True,timeout=5)
  if p.returncode:return []
  vals=json.loads(p.stdout);assert len(vals)==len(exprs)
 except (ValueError,AssertionError,subprocess.TimeoutExpired):return []
 out=[]
 for x,y in zip(exprs,vals):
  if y is None:continue
  test=f'assert ({x}) == ({y})'
  if len(test)<=700 and test not in old:out.append(test)
 return out
