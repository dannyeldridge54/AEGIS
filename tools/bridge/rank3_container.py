import numpy as np, json
from scipy.special import gammaincc, gamma, exp1, digamma, zeta, kv
X=45.0/np.pi
def lat(M):
    Mi=np.linalg.inv(M); N=[int(np.ceil(np.sqrt(X*Mi[i,i])))+1 for i in range(3)]
    g=np.mgrid[-N[0]:N[0]+1,-N[1]:N[1]+1,-N[2]:N[2]+1].reshape(3,-1).astype(float)
    q=np.einsum('in,ij,jn->n',g,M,g); q=q[(q>1e-12)&(q<X*1.0001)]; return np.pi*q
def E0(M):
    a=lat(M); b=lat(np.linalg.inv(M))
    R=-2/3+np.sum(a**-1.5*gammaincc(1.5,a)*gamma(1.5))+np.sum(exp1(b))
    return 2*np.pi*(R+np.log(np.pi)-digamma(1.5))
def Mof(x,y,t):
    n=np.exp(t); M=np.zeros((3,3)); M[:2,:2]=n**(1/3)/y*np.array([[1,x],[x,x*x+y*y]]); M[2,2]=n**(-2/3); return M
def lnE(x,y,t,c):
    e=E0(Mof(x,y,t))+c; return np.log(e) if e>0 else np.nan
def F(x,y,t,c,h=1e-4):
    dx=(lnE(x+h,y,t,c)-lnE(x-h,y,t,c))/(2*h); dy=(lnE(x,y+h,t,c)-lnE(x,y-h,t,c))/(2*h); dt=(lnE(x,y,t+h,c)-lnE(x,y,t-h,c))/(2*h)
    return 4/9*(y*y*(dx*dx+dy*dy)+3*dt*dt), dt
def E2(x,y):
    s=2*zeta(3)*y**1.5+4*zeta(2)*y**-.5
    for N in range(1,40):
        s2=sum(d**-2. for d in range(1,N+1) if N%d==0); s+=16*np.pi*np.sqrt(y)*N*s2*kv(1,2*np.pi*N*y)*np.cos(2*np.pi*N*x)
    return s
out={}
# Q1
M=Mof(0.23,1.37,0.4); P=np.array([[0,1,0],[0,0,1],[1,0,0]]); S=np.array([[1,0,0],[0,1,0],[1,0,1]])
out['Q1']={'E0':E0(M),'perm_diff':abs(E0(P.T@M@P)-E0(M)),'shear_diff':abs(E0(S.T@M@S)-E0(M)),
 'ratio_t-6':E0(Mof(0,1,-6))*np.exp(-3)/E2(0,1),'ratio_t+6':E0(Mof(0,1,6))*np.exp(3)/E2(0,1),
 'E0_identity':E0(np.eye(3))}
knots={'rho':(0.5,np.sqrt(3)/2),'i':(0.0,1.0)}
ts=np.linspace(-8,8,321)
for c in [0,-5,5,20]:
    oc={}
    for k,(x,y) in knots.items():
        Fv=[];Dt=[]
        for t in ts:
            f,d=F(x,y,t,c); Fv.append(f);Dt.append(d)
        Fv=np.array(Fv);Dt=np.array(Dt); zs=[]
        for j in range(len(ts)-1):
            if np.isfinite(Dt[j]) and np.isfinite(Dt[j+1]) and Dt[j]*Dt[j+1]<0:
                a,b=ts[j],ts[j+1]
                for _ in range(40):
                    m=(a+b)/2
                    if F(x,y,a,c)[1]*F(x,y,m,c)[1]<=0:b=m
                    else:a=m
                tz=(a+b)/2; hh=0.02; curv=(F(x,y,tz+hh,c)[0]-2*F(x,y,tz,c)[0]+F(x,y,tz-hh,c)[0])/hh**2
                zs.append({'t':tz,'F':F(x,y,tz,c)[0],'d2F_dt2':curv,'E':E0(Mof(x,y,tz))+c})
        oc[k]={'zeros':zs,'F_t-8':Fv[0],'F_t+8':Fv[-1],'dFdt_t-6':(F(x,y,-5.9,c)[0]-F(x,y,-6.1,c)[0])/0.2,'dFdt_t+6':(F(x,y,6.1,c)[0]-F(x,y,5.9,c)[0])/0.2,
               'undefined_points':int(np.sum(~np.isfinite(Fv))),'F_min':float(np.nanmin(Fv)),'F_max':float(np.nanmax(Fv)),'E_at_t0':E0(Mof(x,y,0))+c}
    z=oc['rho']['zeros']; ts0=z[0]['t'] if z else 0.0; oc['t_star_used']=ts0; pl={}
    for x in (0.0,0.5):
        for y in (5.0,10.0):
            f=F(x,y,ts0,c)[0]; h=0.02
            Sy=y*(np.log(F(x,y+h,ts0,c)[0])-np.log(F(x,y-h,ts0,c)[0]))/(2*h); St=np.sqrt(3)*(np.log(F(x,y,ts0+h,c)[0])-np.log(F(x,y,ts0-h,c)[0]))/(2*h)
            pl[f'x{x}_y{y}']={'F':f,'S_y':Sy,'S_t':St}
    oc['plateau']=pl; out[f'c={c}']=oc
json.dump(out,open('field_tests/results/d2398_rank3_container.json','w'),indent=1,default=float)
print(json.dumps(out,indent=1,default=float))
