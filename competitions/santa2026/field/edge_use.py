"""For every near-multiple edge a->b (b = k*a + r, small k, |r|) in each scored puzzle:
 - used? : is a in b's derivation cone in the 125,288 program
 - layer cost of b now (steps in b's private layer) vs. estimated cost via a: 1 (a*k) + 1 (+/- r) + cost(k) + cost(r)
   where cost(x)=0 if x is in registers at b's position, 1 if one op from registers there, else 2+ (not counted as cheap)."""
import sys, json, csv, collections
sys.path.insert(0,'src'); from scorer import load_puzzles
csv.field_size_limit(10**9)
def ev(op,a,b):
    return a+b if op=='+' else a-b if op=='-' else a*b if op=='*' else (a//b if b and a%b==0 else None)
P=load_puzzles('data/puzzles.csv'); progs={r['id']:json.loads(r['program']) for r in csv.DictReader(open('public/best_merged.csv'))}
C=collections.Counter(); cheap=[]
for pid,p in P.items():
    prog=progs[pid]; T=set(p['targets']); R=[None]*48; prod=[None]*48
    for k,v in enumerate(p['start']): R[k]=v; prod[k]=-1
    par=[]; outv=[]; snaps=[]; firstn={}
    for n,(op,i,j,d) in enumerate(prog):
        snaps.append([v for v in R if v]); par.append((prod[i],prod[j])); v=ev(op,R[i],R[j]); outv.append(v); R[d]=v; prod[d]=n
        if v in T and v not in firstn: firstn[v]=n
    def cone(n):
        s=set(); st=[n]
        while st:
            u=st.pop()
            if u is None or u<0 or u in s: continue
            s.add(u); st+=list(par[u])
        return s
    Ts=sorted(T)
    for x,a in enumerate(Ts):
        for b in Ts[x+1:]:
            k=round(b/a)
            if not (2<=k<=4096 and abs(b-k*a)<=4096): continue
            r=b-k*a; C['edges']+=1
            if b not in firstn or a not in firstn: continue
            nb=firstn[b]; cb=cone(nb)
            used = firstn[a] in cb
            C['used' if used else 'unused']+=1
            if used: continue
            if firstn[a]>nb: C['a_after_b']+=1
            vals=set(snaps[nb])|({a} if firstn[a]<nb else set())
            def cost(v):
                if v==0 or v in vals: return 0
                for u in vals:
                    for w in vals:
                        if u+w==v or u*w==v or (u>w and u-w==v) or (w and u%w==0 and u//w==v): return 1
                return 2
            est=1+(1 if r else 0)+cost(k)+(cost(abs(r)) if r else 0)
            # b's private layer length: instructions in cone(nb) not in cone of any earlier-first target and not read elsewhere ~ approx by cone size beyond earlier targets
            earlier=set().union(*[cone(firstn[t]) for t in T if t in firstn and firstn[t]<nb]) if nb>0 else set()
            priv=len(cb-earlier)
            if est<priv: C['cheaper_via_a']+=1; cheap.append((pid,a,b,k,r,est,priv, firstn[a]<nb))
    if len(C)>0 and pid.endswith('00'): print(pid, dict(C), flush=True)
print(dict(C)); json.dump(cheap,open('field/cheap_edges.json','w'))
print('examples',cheap[:10])
