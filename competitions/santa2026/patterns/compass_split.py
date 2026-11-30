import json, collections, math, sys, statistics as st
sys.path.insert(0,'src'); from scorer import load_puzzles
from sympy import isprime
P=load_puzzles('data/puzzles.csv'); M={json.loads(l)['id']:json.loads(l) for l in open('map_scored.jsonl')}
def v2(m):
    if m['hidden_x']>=3 or m['link_share']>=0.03: return 'shared'
    if m['link_share']>=0.008 or m['hidden_x']==2: return 'mixed'
    return 'independent'
def v3(m):
    if m['bits']<42: return 'multiplicative'
    if (m['lpf_med'] or 1)<0.57: return 'shared'
    return 'independent'
groups=collections.defaultdict(list)
for i,m in M.items():
    if m['type']=='tiny': continue
    n=collections.Counter([m['type'],v2(m),v3(m)]).most_common(1)[0][1]
    groups['split' if n==1 else 'tri_independent' if n==3 and m['type']=='independent' else 'tri_shared' if n==3 else 'majority'].append(i)
def rels(a,b,qmax=4096):
    x,y=b,a;h0,h1,k0,k1=0,1,1,0
    while y:
        c=x//y;x,y=y,x-c*y;h0,h1=h1,c*h1+h0;k0,k1=k1,c*k1+k0
        if k1>qmax:return None
        e=b*k1-a*h1
        if h1 and abs(e)<max(a//h1,1)>>12:return h1,k1,e
def feats(p):
    T=sorted(p['targets']); f={}
    f['prime']=sum(isprime(t) for t in T)/len(T)
    f['prime_expect']=st.mean(1/math.log(t) for t in T)
    f['tz10']=st.mean(len(str(t))-len(str(t).rstrip('0')) for t in T)
    f['tz2']=st.mean((t & -t).bit_length()-1 for t in T)
    f['rep_digit_run']=st.mean(max(len(r) for r in __import__('re').findall(r'(\d)\1*',str(t)) and [m.group(0) for m in __import__('re').finditer(r'(\d)\1*',str(t))]) for t in T)
    f['seed_mod0']=st.mean(any(t%s==0 for s in p['start'] if s>1) for t in T)
    # strings: longest chain in relation graph (DAG by value)
    adj=collections.defaultdict(list)
    for i,a in enumerate(T):
        for j in range(i+1,len(T)):
            if rels(a,T[j]): adj[i].append(j)
    L=[1]*len(T)
    for i in range(len(T)-1,-1,-1):
        for j in adj[i]: L[i]=max(L[i],1+L[j])
    f['chain']=max(L); f['edges']=sum(len(v) for v in adj.values())
    return f
out={}
for g,ids in groups.items():
    F=[feats(P[i]) for i in ids]
    out[g]={k:round(st.mean(x[k] for x in F),3) for k in F[0]}; out[g]['puzzles']=len(ids)
    out[g]['chain>=3 share']=round(sum(x['chain']>=3 for x in F)/len(F),3)
for g,v in out.items(): print(g,v)
json.dump(dict(groups=groups),open('compass_groups.json','w'))
