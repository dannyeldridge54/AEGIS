"""Hub splice: for an unbuilt common-factor hub g dividing >= 3 targets S, drop everything only S needs,
then at the best position build g (exact <= 3 ops) and each t = g*m with m in registers or one op away. Exact replay."""
import sys, json, csv, math, collections
sys.path.insert(0,'src'); sys.path.insert(0,'lns'); sys.path.insert(0,'field')
from scorer import load_puzzles, run
from polish import dce
from layer_step import solve
from splice import states, live_after, one_op, ev
csv.field_size_limit(10**9)
P=load_puzzles('data/puzzles.csv')
progs={r['id']:json.loads(r['program']) for r in csv.DictReader(open('public/best_merged.csv'))}
def prog_vals(p,prog):
    return set(v for R in states(p,prog) for v in R if v)
def hubs(p,prog):
    T=sorted(set(p['targets'])); V=prog_vals(p,prog); H={}
    for i,a in enumerate(T):
        for b in T[i+1:]:
            g=math.gcd(a,b)
            if g>=1024 and g not in V:
                S=[t for t in T if t%g==0 and t!=g]
                if len(S)>=2: H[g]=S
    return H
C=collections.Counter(); saved=0
for pid,p in P.items():
    prog=progs[pid]
    for g,S in sorted(hubs(p,prog).items(),key=lambda x:-len(x[1])):
        C['hubs']+=1
        q=dict(p); q['targets']=[t for t in p['targets'] if t not in S]; base=dce(q,prog); freed=len(prog)-len(base)
        C[('freed',min(freed,8),len(S))]+=1
        if freed < len(S)+1: continue          # need >= 1 op for g and >= 1 per target
        Sx=states(p,base); live=live_after(base); best=None
        for n in range(len(base)+1):
            R=list(Sx[n]); free=[x for x in range(48) if x not in live[n]]
            sol=solve(R,g,p['limit'],free,3) if g not in R else []
            if sol is None: continue
            plan=[]; regs=list(R); fr=list(free); ok=True
            def put(o,x,y):
                if not fr: return False
                qa=regs.index(x); qb=regs.index(y); d=fr.pop(0); plan.append([o,qa,qb,d]); regs[d]=ev(o,x,y); return True
            for o,x,y in sol:
                if x not in regs or y not in regs or not put(o,x,y): ok=False; break
            for t in S:
                if not ok: break
                m=t//g
                if m not in regs:
                    ops=one_op(regs,m)
                    if ops is None: ok=False; break
                    for o,qa,qb in ops:
                        if not put(o,regs[qa],regs[qb]): ok=False; break
                if ok and not put('*',g,m): ok=False
            if not ok: continue
            cand=base[:n]+plan+base[n:]
            if len(cand)<len(prog) and run(p,cand)[0]: best=cand; break
        if best: saved+=len(prog)-len(best); print('GAIN',pid,g,len(S),len(prog),'->',len(best),'cum',saved,flush=True); progs[pid]=best; prog=best
print({k:v for k,v in C.items() if k=='hubs'}); print(sorted((k,v) for k,v in C.items() if k!='hubs')[:30]); print('saved',saved)
with open('field/hub_spliced.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','program'])
    for i in P: w.writerow([i,json.dumps(progs[i],separators=(',',':'))])
