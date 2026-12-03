import sys, os, itertools; sys.path.insert(0,'/home/claude/wheels_repo/cubemind_jobs/wheels'); os.chdir('/home/claude/wheels_repo/cubemind_jobs/wheels')
import fold_board as FB, numpy as np
from scipy.optimize import linprog
c,W=FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl')
G=np.array(W.GJ,float); CR=np.array(W.CURVE_ROWS,float); Ke=np.array(W.Ke,float); I=np.array(W.I,float)
lab=[tuple(x) for x in W.lab]; n=G.shape[0]; V0=6.74e4; a=6; e=I[a]
rng=np.random.default_rng(5); pts=[]
for _ in range(1500):
    lp=linprog(rng.normal(size=n),A_ub=-CR,b_ub=-1e-2*np.ones(len(CR)),bounds=[(-30,30)]*n,method='highs')
    if lp.status==0: pts.append(lp.x)
P=np.array(pts); Js=[]
for k in rng.integers(1,6,size=60000):
    j=rng.dirichlet(np.ones(k)*0.4)@P[rng.choice(len(P),k)]; J=j@G; KJ=np.einsum('ijk,j,k->i',Ke,J,J); v=J@KJ/6
    if v<=0: continue
    s=(V0/v)**(1/3); J=J*s; t=0.5*np.einsum('ijk,j,k->i',Ke,J,J)
    if (t[1:]>0).all() and 35<=t[a]<=50 and min(t[1],t[5],t[9])<=6: Js.append(J)
Js=np.array(Js); print('window points',len(Js))
Ma=Ke[a]                      # restriction form on D_a: F.G.Ma.H
Kd=Ma@e                       # D_a|_D_a pairing
# integer pulled-back fluxes f (13-dim, entries -1..1), chirality (f3-f2).G.Kd = +-3 and FI f.G.Ma.J changes sign across window points (=> FI=0 hypersurface crosses it)
cand=[]
basis=np.eye(n)
vals=[-2,-1,0,1,2]
cnt=0
for idx in itertools.combinations(range(n),2):
  for vv in itertools.product(vals,repeat=2):
    f=np.zeros(n); f[list(idx)]=vv
    F=f@G; chi=F@Kd
    if abs(abs(chi)-3)>1e-9: continue
    FI=Js@Ma@(F+e/2)          # FW-shifted flux of one stack, other stack F2 = -e/2 shift only (f2=0)
    FI2=Js@Ma@(e/2)
    if FI.min()<0<FI.max(): cand.append((idx,vv,chi,FI.min(),FI.max(),FI2.min(),FI2.max())); cnt+=1
print('flux choices with |chi|=3 whose FI=0 crosses the window:',cnt)
for x in cand[:6]: print(x)
print('D_a^3',e@Ke[a]@e,' K_D^2 check; D_a.c2',W.c2e[a])
# induced D3 charge per brane+image for a stack with flux F (FW-shifted): -(1/2) int F^2 - chi(D)/24
if cand:
    idx,vv,*_=cand[0]; f=np.zeros(n); f[list(idx)]=vv; F=f@G+e/2
    print('int_D F^2 =',F@Ma@F,' chi_top(D)=',Ke[a,a,a]+W.c2e[a])
# joint: two stacks (U3: f3, U2: f2) with chi(3,2bar)=(F3-F2).Kd=+-3, both FI=0 at a convex combo of window points
singles=[]
for idx in itertools.combinations(range(n),2):
  for vv in itertools.product([-1,0,1],repeat=2):
    f=np.zeros(n); f[list(idx)]=vv; singles.append(f)
singles=np.unique(np.array(singles),axis=0)
FIs=(Js@Ma@(singles@G+e/2).T)   # points x fluxes
found=[]
for i in range(len(singles)):
  if not (FIs[:,i].min()<0<FIs[:,i].max()): continue
  for k in range(len(singles)):
    if k==i or not (FIs[:,k].min()<0<FIs[:,k].max()): continue
    chi=(singles[i]-singles[k])@G@Kd
    if abs(abs(chi)-3)>1e-9: continue
    A=np.vstack([FIs[:,i],FIs[:,k],np.ones(len(Js))]); b=[0,0,1]
    lp=linprog(np.zeros(len(Js)),A_eq=A,b_eq=b,bounds=[(0,None)]*len(Js),method='highs')
    if lp.status==0:
        J=lp.x@Js; t=0.5*np.einsum('ijk,j,k->i',Ke,J,J); v=J@np.einsum('ijk,j,k->i',Ke,J,J)/6
        s=(V0/v)**(2/3); t=t*s
        F3=singles[i]@G+e/2; F2=singles[k]@G+e/2
        found.append((i,k,chi,round(t[a],1),round(min(t[1],t[5],t[9]),2),(t[1:]>0).all(),F3@Ma@F3,F2@Ma@F2))
        if len(found)>=5: break
  if len(found)>=5: break
print('joint 2-stack solutions (chi, tau_SM, min tau_dP3, all tau>0, intF3^2, intF2^2):')
for x in found: print(x[2:])
