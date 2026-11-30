"""Field scan: lay each puzzle's targets flat and find the connection points between them.
Axes (each a kind of connection between two targets a<b):
  X1 multiplicative  g = gcd(a,b) >= 2^10           -> hub g (a common factor)
  X2 ratio           b = k*a + r, 2<=k<=2^12, |r|<=2^12 (near-multiple; the 'split' of b over a)
  X3 additive        d = b - a repeated across pairs (common step) or d itself a target
  X4 quotient        a | b exactly (b/a = k)
Hubs = connection values touching >= 3 targets. Then: does the 125,288 program ever compute that hub value?"""
import sys, json, csv, math, collections
sys.path.insert(0, 'src'); from scorer import load_puzzles
csv.field_size_limit(10**9)
def ev(op,a,b):
    return a+b if op=='+' else a-b if op=='-' else a*b if op=='*' else (a//b if b and a%b==0 else None)
def prog_values(p, prog):
    R=[None]*48
    for k,v in enumerate(p['start']): R[k]=v
    vals=set(v for v in R if v)
    for op,i,j,d in prog: R[d]=ev(op,R[i],R[j]); vals.add(R[d])
    return vals
def scan(p):
    T=sorted(set(p['targets'])); n=len(T); hubs=collections.defaultdict(set); ax=collections.Counter()
    steps=collections.Counter()
    for x in range(n):
        for y in range(x+1,n):
            a,b=T[x],T[y]; g=math.gcd(a,b)
            if g>=1024: hubs[('X1',g)].update((a,b)); ax['X1']+=1
            if b%a==0: ax['X4']+=1; hubs[('X4',a)].update((a,b))
            k=round(b/a)
            if 2<=k<=4096 and abs(b-k*a)<=4096: ax['X2']+=1; hubs[('X2',a)].update((a,b))
            d=b-a; steps[d]+=1
            if d in T: ax['X3']+=1; hubs[('X3',d)].update((a,b,d))
    for d,c in steps.items():
        if c>=2 and d>=1024: ax['X3']+=c; hubs[('X3',d)].add(d)
    # gcd hubs: merge hubs that divide >= 3 targets
    for (kind,g) in list(hubs):
        if kind=='X1': hubs[('X1',g)]=set(t for t in T if t%g==0)
    strong={k:v for k,v in hubs.items() if len(v)>=3}
    return T, ax, strong
if __name__=='__main__':
    which=sys.argv[1]
    if which=='practice':
        P=load_puzzles('elf/practice_puzzles.csv'); progs={}
    else:
        P=load_puzzles('data/puzzles.csv'); progs={r['id']:json.loads(r['program']) for r in csv.DictReader(open('public/best_merged.csv'))}
    fam=collections.defaultdict(lambda: collections.Counter()); out=[]
    for pid,p in P.items():
        T,ax,strong=scan(p); f=p.get('family','?')
        used=unused=0; unused_list=[]
        if pid in progs:
            V=prog_values(p,progs[pid])
            for (k,h),ts in strong.items():
                if h in V: used+=1
                else: unused+=1; unused_list.append((k,h,len(ts)))
        fam[f]['puzzles']+=1; fam[f]['targets']+=len(T)
        for k,c in ax.items(): fam[f][k]+=c
        fam[f]['hubs']+=len(strong); fam[f]['hub_used']+=used; fam[f]['hub_unused']+=unused
        out.append(dict(id=pid,family=f,n=len(T),axes=dict(ax),hubs=len(strong),used=used,unused=sorted(unused_list,key=lambda x:-x[2])[:5],
                        len=len(progs.get(pid,[])),lb=p.get('lower_bound')))
    json.dump(out,open(f'field/field_{which}.json','w'))
    for f,c in sorted(fam.items()):
        n=c['puzzles']; print(f, {k:(round(v/n,1)) for k,v in c.items()})
