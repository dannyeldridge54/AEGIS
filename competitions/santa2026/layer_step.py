"""Layer stepper: each layer = bridge steps + the instruction that lands one target.
Need of a layer = registers read later (live-out). Exact MITM search for a shorter bridge (1/2/3 ops)
that lands the target while leaving every live-out register unchanged."""
import sys,json,csv,collections,time
sys.path.insert(0,'src'); from scorer import load_puzzles, run
csv.field_size_limit(10**9)
def ev(op,a,b,L):
    if op=='+': v=a+b
    elif op=='-':
        if a<=b: return None
        v=a-b
    elif op=='*': v=a*b
    else:
        if b==0 or a%b: return None
        v=a//b
    return v if 0<v<=L else None
def inv(t,vals,L):
    """x such that t = op(x, r) or op(r, x) for r in vals -> {x:(op, r, x_first)}"""
    out={}
    for r in vals:
        for x,o,f in ((t-r,'+',1),(t+r,'-',1),(r-t,'-',0)):
            if 0<x<=L: out.setdefault(x,(o,r,f))
        if t%r==0: out.setdefault(t//r,('*',r,1))
        if t*r<=L: out.setdefault(t*r,('/',r,1))
        if r%t==0: out.setdefault(r//t,('/',r,0))
    return out
def state_at(p,prog,s):
    R=[None]*p['regs']
    for k,v in enumerate(p['start']): R[k]=v
    for op,i,j,d in prog[:s]: R[d]=ev(op,R[i],R[j],p['limit'])
    return R
def liveness(prog,regs):
    live=[set() for _ in prog]; cur=set()
    for n in range(len(prog)-1,-1,-1):
        live[n]=set(cur); op,i,j,d=prog[n]; cur.discard(d); cur.add(i); cur.add(j)
    return live
def solve(R,t,L,free,maxops):
    """return list of ops (op, ('v',val) or reg idx...) producing t in <= maxops, using free regs for temps."""
    pos={}
    for k,v in enumerate(R):
        if v is not None: pos.setdefault(v,k)
    vals=list(pos)
    B1=inv(t,vals,L)
    def mk(x,o,r,f): return (o,x,r) if f else (o,r,x)   # value-level op
    for x,(o,r,f) in B1.items():
        if x in pos: return [mk(x,o,r,f)]
    if maxops<2: return None
    W={}
    for a in vals:
        for b in vals:
            for o in '+-*/':
                w=ev(o,a,b,L)
                if w is not None and w not in pos: W.setdefault(w,(o,a,b))
    for x,(o,r,f) in B1.items():
        if x in W: return [W[x],mk(x,o,r,f)]
    if maxops<3 or len(free)<2: return None
    for x,(o,r,f) in B1.items():
        if len(B1)*0 : pass
        for y,(o2,r2,f2) in inv(x,vals,L).items():
            if y in W: return [W[y],mk(y,o2,r2,f2),mk(x,o,r,f)]
    for w1 in W:
        for x,o,f in ((t-w1,'+',1),(t+w1,'-',1),(w1-t,'-',0)):
            if x in W: return [W[w1],W[x],(o,w1,x) if f else (o,x,w1)] if o!='-' or f else [W[w1],W[x],(o,x,w1)]
    return None
def improve_puzzle(p,prog,maxops=3,tlimit=20):
    t0=time.time(); saved=0; changed=True
    while changed and time.time()-t0<tlimit:
        changed=False
        T=set(p['targets'])-set(p['start'])
        # segment boundaries = first-hit instructions
        R=[None]*p['regs']
        for k,v in enumerate(p['start']): R[k]=v
        seen=set(v for v in R if v); hits=[]
        for n,(op,i,j,d) in enumerate(prog):
            v=ev(op,R[i],R[j],p['limit']); R[d]=v
            if v in T and v not in seen: hits.append(n)
            seen.add(v)
        live=liveness(prog,p['regs'])
        wins=[(e-w+1,e) for e in range(len(prog)) for w in range(2,6) if e-w+1>=0]
        for s,e in wins:
            Lseg=e-s+1
            Rs=state_at(p,prog,s); Re=state_at(p,prog,e+1); t=Re[prog[e][3]]
            written={prog[n][3] for n in range(s,e+1)}
            need=[r for r in written if r in live[e] and Re[r]!=Rs[r] and r!=prog[e][3]]
            if need or t in [x for x in Rs if x]: continue
            dest=prog[e][3]
            free=[r for r in range(p['regs']) if r not in live[e] and r!=dest]
            # temps must not clobber registers read by the new ops: choose free regs whose Rs value is not used
            sol=solve(Rs,t,p['limit'],free,min(maxops,Lseg-1))
            if not sol: continue
            # assemble with registers
            regval=list(Rs); newops=[]; tmp=[r for r in free]
            ok=True
            for k,(o,a,b) in enumerate(sol):
                def reg(v):
                    for q,x in enumerate(regval):
                        if x==v: return q
                    return None
                ia,ib=reg(a),reg(b)
                if ia is None or ib is None: ok=False;break
                last=(k==len(sol)-1)
                if last: d=dest
                else:
                    d=None
                    for q in tmp:
                        if regval[q] not in (a,b) and q not in (ia,ib): d=q;break
                    if d is None: ok=False;break
                    tmp.remove(d)
                newops.append([o,ia,ib,d]); regval[d]=ev(o,a,b,p['limit'])
            if not ok: continue
            cand=prog[:s]+newops+prog[e+1:]
            okk,n,_=run(p,cand)
            if okk and n<len(prog):
                saved+=len(prog)-n; prog=cand; changed=True; break
    return prog,saved
if __name__=='__main__':
    P=load_puzzles('data/puzzles.csv')
    src=sys.argv[1]; lo,hi=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]
    rows=[(r['id'],json.loads(r['program'])) for r in csv.DictReader(open(src))]
    tot=0; res=[]
    for pid,prog in rows[lo:hi]:
        new,sv=improve_puzzle(P[pid],prog); tot+=sv; res.append((pid,new))
        print(pid,len(prog),'->',len(new),'saved',sv,'cum',tot,flush=True)
    json.dump(res,open(out,'w'))
