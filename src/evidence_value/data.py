"""Build finite evidence-acquisition instances using real, sandboxed program execution."""
from .core import *
from .mutations import *
import concurrent.futures,random
def construct(r):
 try:
  ref=ast.unparse(ast.parse(r['code']));g=fingerprint(ref)
  if len(ref)>650 or execute(ref,r['test_list'])!='1'*len(r['test_list']):return
  rng=random.Random('evidence-value-source-v1-'+str(r['task_id']))
  tests=r['test_list']+new_tests(ref,r['test_list'],rng)
  exprs=sorted({v[0] for t in tests if (v:=parse_test(t,ref))},key=lambda x:sha(['query-split',r['task_id'],x]))
  if len(exprs)<10:return
  queries=exprs[:6];audit=exprs[6:12];assert len(audit)>=4
  all_expr=queries+audit
  base=oracle(ref,all_expr)
  if any(x is None for x in base):return
  states=[dict(code=ref,query=base[:len(queries)],audit=base[len(queries):])]
  seen={tuple(states[0]['audit'])};tree=ast.parse(ref);edits=ops(tree);rng.shuffle(edits)
  for op in edits[:35]:
   code=mutate(tree,[op])
   if not edit_text(ref,code):continue
   v=oracle(code,all_expr)
   if any(x is None for x in v):continue
   sig=tuple(v[len(queries):])
   if sig in seen:continue
   seen.add(sig);states.append(dict(code=code,query=v[:len(queries)],audit=list(sig)))
   if len(states)>=6:break
  if len(states)<4:return
  # Fixed state ordering, no policy outcome inspected. Audit signatures are distinct.
  states.sort(key=lambda x:sha(['world-order',x['code']]))
  # One represented, noncommittable hypothesis to test candidate-set incompleteness.
  unknown=int(sha(['withheld',g])[:8],16)%len(states)
  if len(set(tuple(x['query']) for x in states))<2:return
  costs=[str(5+min(5,len(expr)//18)) for expr in queries] # units: 1/100 utility; not measured seconds
  return dict(id=f"mbpp-{r['task_id']}",source_id=r['task_id'],group=g,queries=queries,audit_expressions=audit,
    worlds=states,unknown=unknown,cost_cent=costs)
 except (SyntaxError,ValueError,TypeError,AttributeError,RecursionError,IndexError):return
def main():
 probe();source=load('source_mbpp.json')
 source.sort(key=lambda r:sha(['evidence-v1-source',r['task_id']]))
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:all_cases=list(pool.map(construct,source))
 unique={}
 for r in all_cases:
  if r and r['group'] not in unique:unique[r['group']]=r
 ids=sorted(unique,key=lambda x:sha(['evidence-v1-split',x]));n=len(ids)
 assert n>=24,n
 nd=max(12,n//4)
 panel=dict(development=[unique[k] for k in ids[nd:]],heldout=[unique[k] for k in ids[:nd]])
 dump('panel.json',panel);print('DATA',len(source),n,len(panel['development']),len(panel['heldout']),flush=True)
if __name__=='__main__':main()
