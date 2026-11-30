import sys,json,csv,math,collections,statistics as st
from sympy import factorint
sys.path.insert(0,'src'); from scorer import load_puzzles
which=sys.argv[1]; P=load_puzzles('elf/practice_puzzles.csv' if which=='practice' else 'data/puzzles.csv')
ids=list(P)[:int(sys.argv[2])] if len(sys.argv)>2 else list(P)
res={}; agg=collections.defaultdict(list)
for pid in ids:
    p=P[pid]; T=sorted(set(p['targets'])); fam=p.get('family','?')
    F=[factorint(t) for t in T]
    primecount=collections.Counter(q for f in F for q in f)
    big_shared=[q for q,c in primecount.items() if q>1000 and c>=2]       # large primes shared by >=2 targets
    smooth=sum(1 for t,f in zip(T,F) if max(f,default=1)<2**16)/len(T)               # share of 16-bit-smooth targets
    startp=set(q for s in p['start'] for q in factorint(s))
    in_start=sum(1 for f in F if set(f)<=startp)/len(T)
    lg=[math.log2(t) for t in T]; gaps=[b-a for a,b in zip(lg,lg[1:])]
    res[pid]=dict(fam=fam,n=len(T),big_shared=len(big_shared),smooth=round(smooth,2),from_start_primes=round(in_start,2),
                  gap_mean=round(st.mean(gaps),2) if gaps else 0, gap_cv=round(st.pstdev(gaps)/st.mean(gaps),2) if len(gaps)>1 and st.mean(gaps)>0 else 0,
                  top_shared=sorted(((c,q) for q,c in primecount.items() if q>1000 and c>=2),reverse=True)[:4])
    agg[fam].append(res[pid])
for f,l in agg.items():
    print(f,len(l),{k:round(st.mean(x[k] for x in l),2) for k in ('n','big_shared','smooth','from_start_primes','gap_mean','gap_cv')})
json.dump(res,open(f'field/factor_{which}.json','w'),default=int)
