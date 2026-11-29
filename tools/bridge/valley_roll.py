import numpy as np, json, time
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E0=ns['E0']; Mof=ns['Mof']
from scipy.integrate import solve_ivp
def lnE(p): return np.log(E0(Mof(p[0],np.exp(p[1]),p[2])))+0.5*p[2]
def grad(f,p,h=1e-2):
    g=np.zeros(3)
    for i in range(3):
        e=np.zeros(3); e[i]=h; p=np.array(p,float)
        g[i]=(-f(p+2*e)+8*f(p+e)-8*f(p-e)+f(p-2*e))/(12*h)
    return g
def F(p):
    g=grad(lnE,p); return 4/9*(np.exp(2*p[1])*g[0]**2+g[1]**2+3*g[2]**2)
def dlnF(p): return grad(lambda q:np.log(F(q)),p)
ginv=lambda u: np.array([2*np.exp(2*u),2.0,6.0]); gd=lambda u: 1/ginv(u)
eps_of=lambda s: 0.5*np.sum(gd(s[1])*s[3:]**2)
def run(p0):
    v0=-ginv(p0[1])*dlnF(p0)
    def rhs(N,s):
        p=s[:3];v=s[3:]; eps=0.5*np.sum(gd(p[1])*v*v); G=np.array([2*v[0]*v[1],-np.exp(-2*p[1])*v[0]**2,0.0])
        return np.concatenate([v,G-(3-eps)*(v+ginv(p[1])*dlnF(p))])
    e1=lambda N,s: eps_of(s)-1; e1.terminal=True
    e2=lambda N,s: 15-abs(s[2]); e2.terminal=True
    e3=lambda N,s: np.log(2000)-s[1]; e3.terminal=True
    sol=solve_ivp(rhs,[0,400],np.concatenate([p0,v0]),rtol=1e-6,atol=1e-10,events=[e1,e2,e3],dense_output=True,max_step=2.0)
    Ne=sol.t[-1]; s=sol.y[:,-1]
    res={'N_total':Ne,'stop':'eps=1' if len(sol.t_events[0]) else 'runaway_t' if len(sol.t_events[1]) else 'runaway_y' if len(sol.t_events[2]) else 'N=400',
         'end':{'x':s[0],'y':np.exp(s[1]),'t':s[2],'F':F(s[:3])},'nfev':sol.nfev}
    if Ne>50:
        N0=Ne-50; s0=sol.sol(N0); ep=eps_of(s0); dl=np.log(eps_of(sol.sol(N0+0.5)))-np.log(eps_of(sol.sol(N0-0.5)))
        res['at_N-50']={'x':s0[0],'y':np.exp(s0[1]),'t':s0[2],'eps':ep,'r':16*ep,'n_s':1-2*ep-dl,'size_share':0.5*gd(s0[1])[2]*s0[5]**2/ep}
    res['path']=[{'N':N,'x':sol.sol(N)[0],'y':np.exp(sol.sol(N)[1]),'t':sol.sol(N)[2],'eps':eps_of(sol.sol(N))} for N in np.linspace(0,Ne,9)]
    return res
out={}
for name,t in [('V',-2.438),('L',-3.44),('X',-5.0)]:
    t0=time.time(); out[name]=run([0.3,np.log(60),t]); out[name]['sec']=time.time()-t0
    json.dump(out,open('field_tests/results/d2403_valley_roll.json','w'),indent=1,default=float)
    r=out[name]; print(name,r['N_total'],r['stop'],r['end'],r.get('at_N-50'),[(round(q['N'],1),round(q['y'],2),round(q['t'],3)) for q in r['path']],round(r['sec']),flush=True)
