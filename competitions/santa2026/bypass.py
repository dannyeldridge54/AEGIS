"""Hand-off filtration: delete a bridge step X by rerouting every reader of X to a 1-op alternative
that yields the same value without X. Cascades (feeders lose readers). Exact; validated by scorer."""
import sys,json,csv,time,random
sys.path.insert(0,'src'); from scorer import load_puzzles, run
from polish import dce
csv.field_size_limit(10**9)
def ev(op,a,b,L):
    if a is None or b is None: return None
    if op=='+': v=a+b
    elif op=='-':
        if a<=b: return None
        v=a-b
    elif op=='*': v=a*b
    else:
        if a%b: return None
        v=a//b
    return v if v<=L else None
def try_delete(p,prog,x):
    L=p['limit']; R=[None]*p['regs']
    for k,v in enumerate(p['start']): R[k]=v
    orig=[]  # original values per instruction
    for op,i,j,d in prog:
        R[d]=ev(op,R[i],R[j],L); orig.append(R[d])
    # readers of x: instructions after x reading dest(x) before it is overwritten
    dx=prog[x][3]; readers=[]
    for n in range(x+1,len(prog)):
        op,i,j,d=prog[n]
        if i==dx or j==dx: readers.append(n)
        if d==dx: break
    new=[list(ins) for ins in prog]; R=[None]*p['regs']
    for k,v in enumerate(p['start']): R[k]=v
    rs=set(readers)
    for n,ins in enumerate(new):
        if n==x: continue
        op,i,j,d=ins
        if n in rs:
            want=orig[n]; found=None
            regs=[(q,v) for q,v in enumerate(R) if v is not None and q!=dx or (q==dx and v is not None)]
            # registers valid now: dx holds its pre-x value (x removed)
            for qi,a in regs:
                for qj,b in regs:
                    for o in '+-*/':
                        if ev(o,a,b,p['limit'])==want: found=[o,qi,qj,d];break
                    if found:break
                if found:break
            if not found: return None
            new[n]=found; op,i,j,d=found
        R[d]=ev(op,R[i],R[j],L)
    cand=new[:x]+new[x+1:]
    ok,_,_=run(p,cand)
    return cand if ok else None
def sideways(p,prog,k):
    """warm turn: rewrite k random steps to other ops giving the same value from the same state"""
    L=p['limit']; prog=[list(x) for x in prog]
    for _ in range(k):
        n=random.randrange(len(prog)); R=[None]*p['regs']
        for q,v in enumerate(p['start']): R[q]=v
        for op,i,j,d in prog[:n]: R[d]=ev(op,R[i],R[j],L)
        op,i,j,d=prog[n]; want=ev(op,R[i],R[j],L)
        alts=[[o,a,b,d] for a in range(len(R)) for b in range(len(R)) if R[a] is not None and R[b] is not None
              for o in '+-*/' if ev(o,R[a],R[b],L)==want and [o,a,b,d]!=prog[n]]
        if alts:
            c=prog[:n]+[random.choice(alts)]+prog[n+1:]
            if run(p,c)[0]: prog=c
    return prog
def filt(p,prog,tlimit):
    t0=time.time(); best=prog; cur=prog
    while time.time()-t0<tlimit:
        c2=filt1(p,cur,tlimit-(time.time()-t0))
        if len(c2)<len(best): best=c2
        cur=sideways(p,c2,6)
    return best
def filt1(p,prog,tlimit):
    t0=time.time(); best=prog; improved=True
    while improved and time.time()-t0<tlimit:
        improved=False
        T=set(p['targets'])
        order=list(range(len(best))); random.shuffle(order)
        for x in order:
            if time.time()-t0>tlimit: break
            c=try_delete(p,best,x)
            if c is not None:
                c=dce(p,c) if True else c
                ok,n,_=run(p,c)
                if ok and n<len(best): best=c; improved=True; break
    return best
if __name__=='__main__':
    P=load_puzzles('data/puzzles.csv'); src,lo,hi,out,tl=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],float(sys.argv[5])
    rows=[(r['id'],json.loads(r['program'])) for r in csv.DictReader(open(src))][lo:hi]
    random.seed(lo); res={}; tot=0
    for pid,prog in rows:
        b=filt(P[pid],prog,tl); s=len(prog)-len(b); tot+=s; res[pid]=b
        print(pid,len(prog),len(b),'saved',s,'cum',tot,flush=True)
        json.dump(res,open(out,'w'))
