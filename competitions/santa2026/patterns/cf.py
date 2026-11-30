import sys,collections,math; sys.path.insert(0,'/home/claude/santa2026/src'); from scorer import load_puzzles
def best_excess(a,b,qmax=4096):
    # convergents of a/b; excess = log2(a/q) - log2(|a*q' - b*p|)... use err = |b*p - a*q| for convergent p/q of b/a
    x,y=b,a; h0,h1,k0,k1=0,1,1,0; best=0
    while y:
        c=x//y; x,y=y,x-c*y; h0,h1=h1,c*h1+h0; k0,k1=k1,c*k1+k0
        if k1>qmax: break
        err=abs(b*k1-a*h1)
        if err==0: return 60
        best=max(best, math.log2(a/k1)-math.log2(err))
    return best
def scan(P,lab=None):
    agg=collections.defaultdict(list)
    for p in P.values():
        T=sorted(p['targets']); f=lab or p['family']
        for i,a in enumerate(T):
            for b in T[i+1:]: agg[f].append(best_excess(a,b))
    for f,v in agg.items():
        n=len(v); print(f,'pairs %d  excess>12 bits: %.2f%%  >20: %.2f%%'%(n,100*sum(x>12 for x in v)/n,100*sum(x>20 for x in v)/n))
scan(load_puzzles(sys.argv[1]), sys.argv[2] if len(sys.argv)>2 else None)
