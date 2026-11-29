import numpy as np, json
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar
from scipy.interpolate import CubicSpline
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E2=ns['E2']
h_=1e-4
def lnE(x,y): return np.log(E2(x,y))
def dlnE_du(x,y):
    return (lnE(x,y*np.exp(h_))-lnE(x,y*np.exp(-h_)))/(2*h_)
def Fline(x,y): return 4/9*dlnE_du(x,y)**2          # on the symmetric lines the x-slope vanishes
# 1) coupling path on the rho line
X=0.5
def dlnF_du(u): f=lambda v: np.log(Fline(X,np.exp(v))); return (f(u+1e-3)-f(u-1e-3))/2e-3
ue=brentq(lambda u: dlnF_du(u)**2-1, np.log(1.2), np.log(6))
Ns=[0.0]; us=[ue]; u=ue
while Ns[-1]<62:                                     # integrate outward in "e-folds before the end"
    du=0.01; d=dlnF_du(u); dN=du/(2*abs(d)); u+=du; Ns.append(Ns[-1]+dN); us.append(u)
Ns=np.array(Ns); us=np.array(us)
_FS=CubicSpline(Ns,[Fline(X,np.exp(v)) for v in us])
FS_of_left=lambda nl: float(_FS(min(max(nl,0.0),Ns[-1])))
# 2) size
SSTAR=19.65/6; K0=1.67e5
_lg=np.linspace(np.log(1.001),np.log(60),4000); _FT=CubicSpline(_lg,[Fline(0.0,np.exp(v)) for v in _lg])
def FT(s): return float(_FT(np.log(s)))
def dFT(s): return float(_FT(np.log(s),1))/s
def run(h,k,K=K0,N0=60.0,Nafter=3.0):
    def ramp(left): return 0.0 if left>k else (1.0 if k==0 or left<=0 else 1-left/k)
    def V_and_dV(s,left):
        fs=FS_of_left(max(left,0)) if left>0 else 0.0
        r=ramp(left)
        V=fs*s**-3+h*FT(s)+r*K*(s-SSTAR)**2
        dVds=-3*fs*s**-4+h*dFT(s)+2*r*K*(s-SSTAR)
        return V,dVds,fs
    # start at the copy's resting point
    fs0=FS_of_left(N0); s0=minimize_scalar(lambda s: fs0*s**-3+h*FT(s),bounds=(1.01,40),method='bounded').x
    def rhs(N,y):
        phi,p=y; s=np.exp(phi/np.sqrt(1.5)); left=N0-N
        V,dVds,fs=V_and_dV(s,left); dVdphi=dVds*s/np.sqrt(1.5)
        if left>0:
            eps=min(0.5*p*p,2.9); H2=max(fs+V-fs*s**-3,1e-30)/(3-eps)   # inflation energy + size energy
            H2=max((fs+(V-fs*s**-3)+0*0)/(3-eps),1e-30)
        else:
            H2=FS_of_left(0)/3*np.exp(-3*(-left)); eps=1.5
        return [p, -(3-eps)*p - dVdphi/H2]
    k_events=[]
    sol=solve_ivp(rhs,[0,N0+Nafter],[np.sqrt(1.5)*np.log(s0),0.0],method='Radau',rtol=1e-7,atol=1e-10,max_step=0.05,dense_output=True)
    Ngrid=np.linspace(0,N0+Nafter,4000); S=np.exp(sol.sol(Ngrid)[0]/np.sqrt(1.5))
    phiE,pE=sol.y[:,-1]; sE=np.exp(phiE/np.sqrt(1.5)); H2E=FS_of_left(0)/3*np.exp(-3*Nafter)
    kin=0.5*pE*pE*H2E; pot=K*(sE-SSTAR)**2+h*FT(sE)-h*FT(SSTAR)
    s_end=np.exp(sol.sol(N0)[0]/np.sqrt(1.5))
    return {'h':h,'k':k,'K':K,'s_start':s0,'s_at_end_of_inflation':float(s_end),'s_3_efolds_after':float(sE),'miss_pct':float(100*(sE/SSTAR-1)),
            'leftover_energy':float(kin+max(pot,0)),'max_s':float(S.max()),'min_s':float(S.min()),'status':sol.status}
out={'path':{'y_end':float(np.exp(ue)),'efolds_tabulated':float(Ns[-1])}}
for (h,k,K) in [(0.1,0,K0),(0.1,1,K0),(0.1,3,K0),(0.1,10,K0),(0.1,3,K0*0.01)]:
    r=run(h,k,K); out[f'h{h}_k{k}_K{K:g}']=r; print(r,flush=True)
    json.dump(out,open('field_tests/results/d2418_two_object_handover.json','w'),indent=1,default=float)
