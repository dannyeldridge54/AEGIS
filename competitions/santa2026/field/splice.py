"""Connection-point splice: for an unused near-multiple edge a->b (b = k*a + r), drop everything only b needs
(DCE with b not required), then build b from a right where a, k, r are available: tmp = a*k (or k built first), b = tmp +/- r.
k and |r| may each be in registers or one op away. Exact: accept only if the full program replays and is shorter."""
import sys, json, csv, collections, copy
sys.path.insert(0,'src'); from scorer import load_puzzles, run
from polish import dce
csv.field_size_limit(10**9)
def ev(op,a,b,L=None):
    if a is None or b is None: return None
    v = a+b if op=='+' else (a-b if a>b else None) if op=='-' else a*b if op=='*' else (a//b if b and a%b==0 else None)
    return v if (v is not None and (L is None or v<=L)) else None
def states(p,prog):
    R=[None]*48
    for k,v in enumerate(p['start']): R[k]=v
    S=[list(R)]
    for op,i,j,d in prog: R[d]=ev(op,R[i],R[j]); S.append(list(R))
    return S
def live_after(prog):
    live=[set() for _ in range(len(prog)+1)]; cur=set()
    for n in range(len(prog)-1,-1,-1):
        live[n+1]=set(cur); op,i,j,d=prog[n]; cur.discard(d); cur.add(i); cur.add(j)
    live[0]=set(cur); return live
def one_op(R,v):
    pos={}
    for q,x in enumerate(R):
        if x is not None: pos.setdefault(x,q)
    if v in pos: return []
    for x,qa in pos.items():
        for y,qb in pos.items():
            for o in '+-*/':
                if ev(o,x,y)==v: return [(o,qa,qb)]
    return None
def try_edge(p,prog,a,b,k,r):
    q=dict(p); q['targets']=[t for t in p['targets'] if t!=b]
    base=dce(q,prog)
    if len(base)>=len(prog)-1: return None   # removing b saves < 2 -> via-a chain (>=2 ops) cannot win
    S=states(p,base); live=live_after(base)
    for n in range(len(base)+1):
        R=S[n]
        if a not in R: continue
        free=[x for x in range(48) if x not in live[n]]
        plan=[]; regs=list(R); ok=True; tmpregs=[x for x in free if R[x] not in (a,k,abs(r))]
        for need in ([k] + ([abs(r)] if r else [])):
            ops=one_op(regs,need)
            if ops is None: ok=False; break
            for o,qa,qb in ops:
                if not tmpregs: ok=False; break
                d=tmpregs.pop(0); plan.append([o,qa,qb,d]); regs[d]=ev(o,regs[qa],regs[qb])
        if not ok: continue
        if not tmpregs: continue
        if a not in regs or k not in regs or (r and abs(r) not in regs): continue
        ra=regs.index(a); rk=regs.index(k); d=tmpregs.pop(0)
        plan.append(['*',ra,rk,d]); regs[d]=a*k
        if r:
            rr=regs.index(abs(r)); plan.append(['+' if r>0 else '-',d,rr,d])
        cand=base[:n]+plan+base[n:]
        if len(cand)>=len(prog): return None
        okk,m,_=run(p,cand)
        if okk: return cand
    return None
if __name__=='__main__':
    P=load_puzzles('data/puzzles.csv')
    src=sys.argv[1]; out=sys.argv[2]
    progs={r['id']:json.loads(r['program']) for r in csv.DictReader(open(src))}
    edges=json.load(open('field/cheap_edges.json')); by=collections.defaultdict(list)
    for pid,a,b,k,r,est,priv,_ in edges: by[pid].append((priv-est,a,b,k,r))
    saved=0
    for pid,lst in by.items():
        for _,a,b,k,r in sorted(lst,reverse=True):
            c=try_edge(P[pid],progs[pid],a,b,k,r)
            if c:
                saved+=len(progs[pid])-len(c); print('GAIN',pid,a,b,k,r,len(progs[pid]),'->',len(c),'cum',saved,flush=True); progs[pid]=c
    with open(out,'w',newline='') as f:
        w=csv.writer(f); w.writerow(['id','program'])
        for i in P: w.writerow([i,json.dumps(progs[i],separators=(',',':'))])
    print('total saved',saved)
