import numpy as np, json
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E0=ns['E0']; Mof=ns['Mof']; E2=ns['E2']
def lnE(x,y,t,c): return np.log(E0(Mof(x,y,t))+c)
def d1(x,y,t,c,h=1e-4): return (lnE(x,y,t+h,c)-lnE(x,y,t-h,c))/(2*h)
def d2(x,y,t,c,h=0.02): return (-lnE(x,y,t+2*h,c)+16*lnE(x,y,t+h,c)-30*lnE(x,y,t,c)+16*lnE(x,y,t-h,c)-lnE(x,y,t-2*h,c))/(12*h*h)
def t0(x,y,c):
    ts=np.linspace(-6,1,141); G=[d1(x,y,t,c)+0.5 for t in ts]
    for j in range(len(ts)-1,0,-1):
        if G[j-1]*G[j]<0:
            a,b=ts[j-1],ts[j]
            for _ in range(45):
                m=(a+b)/2
                if (d1(x,y,a,c)+0.5)*(d1(x,y,m,c)+0.5)<=0:b=m
                else:a=m
            return (a+b)/2
def Fs(x,y,h=1e-4):
    u=np.log(y); l=lambda a,b: np.log(E2(a,b))
    return 4/9*(y*y*((l(x+h,y)-l(x-h,y))/(2*h))**2+((l(x,np.exp(u+h))-l(x,np.exp(u-h)))/(2*h))**2)
out={}
for k,(x,y) in {'rho':(0.5,np.sqrt(3)/2),'i':(0.0,1.0)}.items():
    for c in (0,5):
        t=t0(x,y,c); Ftt=8/3*d2(x,y,t,c)**2; out[f'{k}_c{c}']={'t0':t,'F_tt':Ftt,'m2_over_Hinf2':18*Ftt}
for y in (2.0,5.0,10.0,30.0,60.0):
    t=t0(0.3,y,0); Ftt=8/3*d2(0.3,y,t,0)**2; f=Fs(0.3,y); out[f'y={y}']={'t0':t,'F_tt':Ftt,'F':f,'m2_over_H2':18*Ftt/f}
json.dump(out,open('field_tests/results/d2405_size_mass.json','w'),indent=1,default=float)
for k,v in out.items(): print(k,{a:float('%.4g'%b) for a,b in v.items()})
