import numpy as np, json
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from scipy.optimize import brentq
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E0=ns['E0']; Mof=ns['Mof']; E2=ns['E2']
H=1e-2
def d4(f,h=H): return (-f(2*h)+8*f(h)-8*f(-h)+f(-2*h))/(12*h)
def lnEj(x,u,t): return np.log(E0(Mof(x,np.exp(u),t)))
def G(x,u,t): return d4(lambda e: lnEj(x,u,t+e))+0.5
def A(x,u,t,l=None):
    l=l or (lambda a,b: lnEj(a,b,t)); return 4/9*(np.exp(2*u)*d4(lambda e: l(x+e,u))**2+d4(lambda e: l(x,u+e))**2)
def Fs(x,u): return A(x,u,0,l=lambda a,b: np.log(E2(a,np.exp(b))))
def t0(x,u): return brentq(lambda t: G(x,u,t),-9,2,xtol=1e-10)
def slowroll(us,W,tp=None):
    """slow-roll along a 1-D path u with potential W(u); metric dphi^2 = (1/2)(1+tp^2/3) du^2. Returns dict."""
    sW=CubicSpline(us,np.log(W)); g=CubicSpline(us,0.5*(1+(tp**2/3 if tp is not None else 0*us)))
    eps=lambda u: 0.5*sW(u,1)**2/g(u)
    def eta(u):
        gu=g(u); lp=sW(u,1); lpp=sW(u,2); gp=g(u,1)
        return (lpp+lp*lp)/gu-0.5*lp*gp/gu**2      # W_phiphi/W with phi' = sqrt(g)
    iu=int(np.argmax(W)); uh=us[iu]
    # refine hump
    try: uh=brentq(lambda u: sW(u,1),us[max(iu-2,0)],us[min(iu+2,len(us)-1)]) if 0<iu<len(us)-1 else us[iu]
    except ValueError: pass
    ue=brentq(lambda u: eps(u)-1,us[0],min(uh,us[-1])-1e-6) if eps(us[0])>1 else us[0]
    N=lambda u: quad(lambda v: g(v)/abs(sW(v,1)),ue,u,limit=200)[0]
    res={'y_hump':float(np.exp(uh)),'W_hump':float(np.exp(sW(uh))),'hump_is_at_grid_edge':bool(iu in (0,len(us)-1)),'y_end':float(np.exp(ue))}
    top=min(uh,us[-1])-1e-4; Ntop=N(top); res['efolds_available_up_to_just_inside_hump']=float(Ntop)
    for n in (50,60):
        if Ntop>n:
            un=brentq(lambda u: N(u)-n,ue,top); e=float(eps(un)); res[f'N{n}']={'y':float(np.exp(un)),'eps':e,'eta':float(eta(un)),'n_s':float(1-6*e+2*eta(un)),'r':16*e}
        else: res[f'N{n}']=None
    return res
out={}
us=np.linspace(np.log(1.5),np.log(200),60)
for x in (0.3,0.5):
    T=np.array([t0(x,u) for u in us]); W=np.array([A(x,u,t) for u,t in zip(us,T)]); S=np.array([Fs(x,u) for u in us])
    tp=CubicSpline(us,T)(us,1)
    out[f'x={x}']={'y':list(np.exp(us)),'t0':list(T),'W':list(W),'F_single':list(S),'diff':list(W-S),
                   'valley':slowroll(us,W,tp),'control_single':slowroll(us,S,None)}
    json.dump(out,open('field_tests/results/d2406_valley_potential.json','w'),indent=1,default=float)
    v=out[f'x={x}']; print('x',x); print(' valley ',v['valley']); print(' control',v['control_single'])
    for j in range(0,60,6): print('  y=%7.2f t0=%7.3f W=%.6f Fs=%.6f diff=%+.2e'%(np.exp(us[j]),T[j],W[j],S[j],W[j]-S[j]))
