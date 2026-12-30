"""Isolated bounded function execution. Linux seccomp, no network or filesystem syscalls."""
import ast, builtins, ctypes as C, json, os, resource, signal, sys
SAFE_NAMES = "abs all any bool bin bytes chr dict divmod enumerate filter float format frozenset hex int isinstance len list map max min oct ord pow range reversed round set slice sorted str sum tuple zip iter next ValueError TypeError IndexError KeyError ZeroDivisionError Exception".split()
class Deadline(BaseException): pass
def expire(*a): raise Deadline()
def lock():
    lib=C.CDLL("libseccomp.so.2")
    lib.seccomp_init.argtypes=[C.c_uint32];lib.seccomp_init.restype=C.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes=[C.c_char_p];lib.seccomp_syscall_resolve_name.restype=C.c_int
    lib.seccomp_rule_add.argtypes=[C.c_void_p,C.c_uint32,C.c_int,C.c_uint]
    lib.seccomp_load.argtypes=[C.c_void_p]
    ctx=lib.seccomp_init(0)
    if not ctx:raise RuntimeError("seccomp_init")
    for name in "write exit exit_group brk mmap mremap munmap mprotect madvise futex rt_sigreturn rt_sigaction rt_sigprocmask setitimer clock_gettime gettid getpid".split():
        n=lib.seccomp_syscall_resolve_name(name.encode())
        if n>=0 and lib.seccomp_rule_add(ctx,0x7fff0000,n,0):raise RuntimeError(name)
    resource.setrlimit(resource.RLIMIT_AS,(256<<20,256<<20))
    resource.setrlimit(resource.RLIMIT_CPU,(2,2))
    resource.setrlimit(resource.RLIMIT_FSIZE,(0,0))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    if lib.seccomp_load(ctx):raise RuntimeError("seccomp_load")
def compile_candidate(code):
    if not isinstance(code,str) or len(code)>6000:raise ValueError("length")
    tree=ast.parse(code)
    if not tree.body or any(not isinstance(n,ast.FunctionDef) for n in tree.body):raise ValueError("functions only")
    if len(list(ast.walk(tree)))>1400:raise ValueError("size")
    for n in ast.walk(tree):
        if isinstance(n,(ast.Import,ast.ImportFrom,ast.ClassDef,ast.Global,ast.Nonlocal,ast.With,ast.AsyncWith,ast.Try,ast.AsyncFunctionDef,ast.Delete)):
            raise ValueError("forbidden node")
        if isinstance(n,ast.Attribute) and n.attr.startswith("_"):raise ValueError("attribute")
        if isinstance(n,ast.Name) and n.id.startswith("_"):raise ValueError("name")
        if isinstance(n,ast.FunctionDef) and (n.decorator_list or n.name.startswith("_")):raise ValueError("decorator or name")
    return compile(tree,"<candidate>","exec"),[n.name for n in tree.body]
def evaluate(code,tests):
    try: prog, names=compile_candidate(code)
    except (ValueError,SyntaxError,TypeError,RecursionError):return dict(valid=False,bits="0"*len(tests))
    if len(set(names))!=len(names) or set(names)&set(SAFE_NAMES):return dict(valid=False,bits="0"*len(tests))
    compiled=[compile(t,"<trusted-test>","exec") for t in tests]
    safe={k:getattr(builtins,k) for k in SAFE_NAMES}
    bits=""
    for test in compiled:
        ns={"__builtins__":dict(safe)}
        try:
            signal.setitimer(signal.ITIMER_VIRTUAL,0.12)
            exec(prog,ns)
            env={"__builtins__":dict(safe),**{n:ns[n] for n in names}}
            exec(test,env);bits+="1"
        except (Exception,Deadline):bits+="0"
        finally:signal.setitimer(signal.ITIMER_VIRTUAL,0)
    return dict(valid=True,bits=bits)
def oracle(code,exprs):
    prog,names=compile_candidate(code)
    safe={k:getattr(builtins,k) for k in SAFE_NAMES}
    def simple(v,depth=0):
        if depth>8:return False
        if type(v) in (int,bool,float,str,type(None)):return True
        if type(v) in (tuple,list):return len(v)<=100 and all(simple(x,depth+1) for x in v)
        if type(v) is dict:return len(v)<=100 and all(simple(k,depth+1) and simple(x,depth+1) for k,x in v.items())
        return False
    out=[]
    for expr in exprs:
        try:
            signal.setitimer(signal.ITIMER_VIRTUAL,0.12)
            ns={"__builtins__":dict(safe)}
            exec(prog,ns)
            value=eval(compile(expr,"<trusted-input>","eval"),ns)
            rep=repr(value) if simple(value) else None
            if rep is None or len(rep)>500:out.append(None)
            else:
                ast.literal_eval(rep)
                out.append(rep)
        except (Exception,Deadline):out.append(None)
        finally:signal.setitimer(signal.ITIMER_VIRTUAL,0)
    return out
def observe(code,exprs):
    try: prog,names=compile_candidate(code)
    except (ValueError,SyntaxError,TypeError,RecursionError):
        return [dict(kind="INVALID_PROGRAM",value=None) for _ in exprs]
    safe={k:getattr(builtins,k) for k in SAFE_NAMES}
    out=[]
    for expr in exprs:
        try:
            signal.setitimer(signal.ITIMER_VIRTUAL,0.12)
            ns={"__builtins__":dict(safe)}
            exec(prog,ns)
            value=eval(compile(expr,"<trusted-input>","eval"),ns)
            rep=repr(value)
            # Keep the same representation bound as the original oracle.
            if len(rep)>500:
                out.append(dict(kind="UNAVAILABLE",value=None))
            else:
                try: ast.literal_eval(rep)
                except (ValueError,SyntaxError,TypeError,RecursionError):out.append(dict(kind="UNAVAILABLE",value=None))
                else:out.append(dict(kind="VALUE",value=rep))
        except Deadline:out.append(dict(kind="TIMEOUT",value=None))
        except Exception as e:out.append(dict(kind=type(e).__name__,value=None))
        finally:signal.setitimer(signal.ITIMER_VIRTUAL,0)
    return out
if __name__=="__main__":
    data=json.load(sys.stdin)
    signal.signal(signal.SIGVTALRM,expire)
    lock()
    if data==["probe"]:
        # open() would get this process killed; probe separate.
        print(json.dumps({"ready":True}))
    elif data==["deny_open"]:
        os.open("/etc/passwd",os.O_RDONLY)
        raise RuntimeError("seccomp failed")
    elif len(data)==3 and data[0]=="observe":print(json.dumps(observe(data[1],data[2])))
    elif len(data)==3 and data[0]=="oracle":print(json.dumps(oracle(data[1],data[2])))
    else:print(json.dumps(evaluate(*data)))
