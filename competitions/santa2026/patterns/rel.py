import sys,collections,math; sys.path.insert(0,'/home/claude/santa2026/src'); from scorer import load_puzzles
def rel(p, small=64):
    T=p['targets']; S=p['start']; V=set(T)|set(S)|set(range(1,small+1)); Vl=sorted(V)
    hit=collections.Counter()
    for t in T:
        kind=None
        for a in Vl:
            if a>=t: break
            if (t-a) in V: kind='sum2'; break
        if not kind:
            for a in Vl:
                if a>1 and a*a<=t and t%a==0 and t//a in V: kind='prod2'; break
        if not kind:
            for a in Vl:
                if a>t and a-t in V: kind='diff2'; break
        hit[kind or 'none']+=1
    return hit,len(T)
if __name__=='__main__':
    P=load_puzzles(sys.argv[1]); agg=collections.defaultdict(collections.Counter); nn=collections.Counter()
    for i,p in P.items():
        f=p.get('family','scored'); h,n=rel(p); agg[f].update(h); nn[f]+=n
    for f in agg: print(f, {k:'%.0f%%'%(100*v/nn[f]) for k,v in agg[f].items()})
