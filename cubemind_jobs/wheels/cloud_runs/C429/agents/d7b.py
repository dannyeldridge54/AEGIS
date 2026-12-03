import sys, os; sys.path.insert(0,'/home/claude/wheels_repo/cubemind_jobs/wheels'); os.chdir('/home/claude/wheels_repo/cubemind_jobs/wheels')
import fold_board as FB, numpy as np
from scipy.optimize import linprog
c,W=FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl')
G=np.array(W.GJ,float); CR=np.array(W.CURVE_ROWS,float); Ke=np.array(W.Ke,float)
lab=[tuple(x) for x in W.lab]; n=G.shape[0]; V0=6.74e4
rng=np.random.default_rng(11)
# targeted LP: tau_i > eps for all primes is quadratic; instead sample many random cone points + filter
pts=[]
for _ in range(1500):
    lp=linprog(rng.normal(size=n),A_ub=-CR,b_ub=-1e-2*np.ones(len(CR)),bounds=[(-30,30)]*n,method='highs')
    if lp.status==0: pts.append(lp.x)
P=np.array(pts); keep=[]
def taus(j):
    J=j@G; KJ=np.einsum('ijk,j,k->i',Ke,J,J); vol=float(J@KJ)/6
    return (0.5*KJ*(V0/vol)**(2/3)) if vol>0 else None
S=list(P)+[ (lambda w,idx: w@P[idx])(rng.dirichlet(np.ones(k)*0.4), rng.choice(len(P),k)) for k in rng.integers(1,6,size=80000)]
for j in S:
    t=taus(j)
    if t is not None and (t[1:]>0).all(): keep.append(t)
T=np.array(keep); print('samples',len(S),'all-prime-positive',len(T))
for a in range(1,18):
    print(lab[a],'tau %.3g..%.3g'%(T[:,a].min(),T[:,a].max()))
rigid=[1,5,6,7,9,12,13,14,15,16]
dp3=[1,5,9,14]
for a in rigid:
    win=(T[:,a]>=35)&(T[:,a]<=50)
    out=[]
    for q in dp3:
        if q==a: continue
        meets=np.abs(Ke[a,q]).sum()>0
        ok=win&(T[:,q]>=1.5)&(T[:,q]<=6)
        out.append(f'dP3{lab[q][0]}{"(meets)" if meets else "(disjoint)"}:{ok.sum()}')
    print(lab[a],'n in[35,50]',win.sum(),' '.join(out))
print('tadpole tests (8 D_O7 - sum N(D+sD) effective):')
for a in rigid+[4]:
    print(lab[a],{N:W.d7_tadpole([(a,N)]) for N in (1,2,3,4,5,6,7)})
print('U3 on a + U2 on b, a!=b:',[(lab[a][0],lab[b][0]) for a in rigid for b in rigid if a<b and W.d7_tadpole([(a,4),(b,3)])][:40])
