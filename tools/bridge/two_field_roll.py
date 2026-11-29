import numpy as np, json, sys, time
sys.path.insert(0,'tools/bridge')
import importlib.util
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E0=ns['E0']; Mof=ns['Mof']; E2=ns['E2']
from scipy.integrate import solve_ivp
def mk(mode,c):
    def lnE(p):
        x,u,t=p; y=np.exp(u)
        return np.log(E2(x,y)) if mode=='ctrl' else np.log(E0(Mof(x,y,t))+c)
    def grad(f,p,h):
        g=np.zeros(3)
        for i in range(3):
            if mode=='ctrl' and i==2: continue
            a=np.array(p,float);b=a.copy();a[i]+=h;b[i]-=h; g[i]=(f(a)-f(b))/(2*h)
        return g
    def F(p):
        g=grad(lnE,p,1e-4); y=np.exp(p[1]); return 4/9*(y*y*g[0]**2+g[1]**2+3*g[2]**2)
    def dlnF(p): return grad(lambda q:np.log(F(q)),p,1e-3)
    return F,dlnF
def ginv(u): return np.array([2*np.exp(2*u),2.0,6.0])
def gdiag(u): return 1/ginv(u)
def run(mode,c,p0):
    F,dlnF=mk(mode,c)
    v0=-ginv(p0[1])*dlnF(p0)
    def rhs(N,s):
        p=s[:3];v=s[3:]; eps=0.5*np.sum(gdiag(p[1])*v*v)
        G=np.array([-2*(-1)*v[0]*v[1]*(-1), -np.exp(-2*p[1])*v[0]**2, 0.0])  # -Gamma v v : x: +2 v_x v_u ; u: -e^{-2u} v_x^2
        G[0]=2*v[0]*v[1]
        a=G-(3-eps)*(v+ginv(p[1])*dlnF(p)); return np.concatenate([v,a])
    def eps_of(s): return 0.5*np.sum(gdiag(s[1])*s[3:]**2)
    ev1=lambda N,s: eps_of(s)-1; ev1.terminal=True
    ev2=lambda N,s: 15-abs(s[2]); ev2.terminal=True
    ev3=lambda N,s: np.log(2000)-s[1]; ev3.terminal=True
    sol=solve_ivp(rhs,[0,400],np.concatenate([p0,v0]),rtol=1e-7,atol=1e-10,events=[ev1,ev2,ev3],dense_output=True,max_step=2.0)
    Ne=sol.t[-1]; s=sol.y[:,-1]; res={'N_total':Ne,'stop':['eps=1' if len(sol.t_events[0]) else 'runaway_t' if len(sol.t_events[1]) else 'runaway_y' if len(sol.t_events[2]) else 'N=400'][0],
      'end':{'x':s[0],'y':np.exp(s[1]),'t':s[2],'F':F(s[:3])},'nfev':sol.nfev}
    if Ne>50:
        N0=Ne-50; e=lambda N: eps_of(sol.sol(N)); s0=sol.sol(N0); ep=e(N0); dl=(np.log(e(N0+0.5))-np.log(e(N0-0.5)))
        res['at_N-50']={'x':s0[0],'y':np.exp(s0[1]),'t':s0[2],'eps':ep,'r':16*ep,'n_s':1-2*ep-dl,'size_share':0.5*gdiag(s0[1])[2]*s0[5]**2/ep,'F':F(s0[:3])}
    # path samples
    res['path']=[{'N':N,'x':sol.sol(N)[0],'y':np.exp(sol.sol(N)[1]),'t':sol.sol(N)[2],'eps':eps_of(sol.sol(N))} for N in np.linspace(0,Ne,9)]
    return res
out={}
for name,mode,c,p in [('CONTROL','ctrl',0,[0.3,np.log(60),0.0]),('A','r3',0,[0.3,np.log(60),0.0]),('B','r3',0,[0.3,np.log(60),2.0]),('C','r3',0,[0.3,np.log(60),-2.0]),('A_c5','r3',5,[0.3,np.log(60),0.0])]:
    t0=time.time(); out[name]=run(mode,c,p); out[name]['sec']=time.time()-t0
    json.dump(out,open('field_tests/results/d2399_two_field_roll.json','w'),indent=1,default=float)
    r=out[name]; print(name,r['N_total'],r['stop'],r['end'],r.get('at_N-50'),round(r['sec']),flush=True)
