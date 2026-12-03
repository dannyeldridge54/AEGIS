import sys, os; sys.path.insert(0,'/home/claude/wheels_repo/cubemind_jobs/wheels'); os.chdir('/home/claude/wheels_repo/cubemind_jobs/wheels')
import fold_board as FB, numpy as np
from scipy.optimize import linprog
c,W=FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl')
G=np.array(W.GJ,float); CR=np.array(W.CURVE_ROWS,float); Ke=np.array(W.Ke,float); c2=np.array(W.c2e,float)
lab=[tuple(x) for x in W.lab]; n=G.shape[0]; V0=6.74e4
print('O7 index',W.O, lab[W.O], 'room',W.room(), 'y_room',W.y_room())
rows=[]
for a in range(18):
    D3=Ke[a,a,a]; chiO=(2*D3+c2[a])/12; rk=np.linalg.matrix_rank(Ke[a],1e-8)
    h11D=D3+c2[a]-2-2*0  # chi_top-2 for h10=0 surfaces... approx when chiO==1
    rows.append((a,lab[a],D3,c2[a],chiO,rk))
    print(a,lab[a],'D3',D3,'c2D',c2[a],'chi(O_D)',chiO,'rank restr',rk, 'chi_top',D3+c2[a])
# Kahler cone sampling
rng=np.random.default_rng(7); pts=[]
for _ in range(600):
    lp=linprog(rng.normal(size=n),A_ub=-CR,b_ub=-1e-2*np.ones(len(CR)),bounds=[(-60,60)]*n,method='highs')
    if lp.status==0: pts.append(lp.x)
P=np.array(pts); S=list(P)
for _ in range(30000):
    k=rng.integers(1,6); w=rng.dirichlet(np.ones(k)*0.5); S.append(w@P[rng.choice(len(P),k)])
T=[]
for j in S:
    J=j@G; KJ=np.einsum('ijk,j,k->i',Ke,J,J); vol=float(J@KJ)/6
    if vol<=0: continue
    T.append(0.5*KJ*(V0/vol)**(2/3))
T=np.array(T); print('samples',len(T))
dp3=[1,5,9,14]
for a in range(1,18):
    ta=T[:,a]; inwin=(ta>=35)&(ta<=50)
    s=f'{lab[a]} tau range {ta.min():.3g}..{ta.max():.3g}  frac in[35,50] {inwin.mean():.3f}'
    for q in dp3:
        if q==a: continue
        both=inwin&(T[:,q]<=6)&(T[:,q]>0.5)
        s+=f' | +dP3{lab[q][0]}<=6:{both.mean():.3f}'
    print(s)
# intersections of candidate divisors with dP3s (curve classes non-zero?)
for a in range(1,18):
    print(lab[a],'meets:',[lab[b][0] for b in range(1,18) if b!=a and np.abs(Ke[a,b]).sum()>0])
np.save('/tmp/claude-0/agentD7/T.npy',T[:4000])
