import numpy as np, json
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E0=ns['E0']; Mof=ns['Mof']; E2=ns['E2']
h=1e-4
def lnE(x,y,t,c): return np.log(E0(Mof(x,y,t))+c)
def parts(x,y,t,c):
    u=np.log(y)
    dx=(lnE(x+h,y,t,c)-lnE(x-h,y,t,c))/(2*h); du=(lnE(x,np.exp(u+h),t,c)-lnE(x,np.exp(u-h),t,c))/(2*h); dt=(lnE(x,y,t+h,c)-lnE(x,y,t-h,c))/(2*h)
    return 4/9*(y*y*dx*dx+du*du), dt
def Fs(x,y):
    u=np.log(y); l=lambda a,b: np.log(E2(a,b))
    dx=(l(x+h,y)-l(x-h,y))/(2*h); du=(l(x,np.exp(u+h))-l(x,np.exp(u-h)))/(2*h); return 4/9*(y*y*dx*dx+du*du)
out={}
pts={'(0.3,3)':(0.3,3.0),'(0.3,6)':(0.3,6.0),'rho':(0.5,np.sqrt(3)/2),'i':(0.0,1.0)}
p1={}
for k,(x,y) in pts.items():
    fs=Fs(x,y); p1[k]={'F_single':fs}
    for t in (-2,-4,-6,-8,-12):
        a,dt=parts(x,y,t,0); p1[k][f't={t}']=a+4/3*dt*dt-fs-1/3
out['part1_R']=p1
def scan(x,y,c,lo=-12,hi=4,n=161):
    ts=np.linspace(lo,hi,n); A=[];G=[]
    for t in ts:
        a,dt=parts(x,y,t,c); A.append(a); G.append(dt+0.5)
    A=np.array(A);G=np.array(G); Fp=A+4/3*G*G; zs=[]
    for j in range(n-1):
        if G[j]*G[j+1]<0:
            a,b=ts[j],ts[j+1]
            for _ in range(40):
                m=(a+b)/2
                if (parts(x,y,a,c)[1]+0.5)*(parts(x,y,m,c)[1]+0.5)<=0:b=m
                else:a=m
            t0=(a+b)/2; left=ts<t0; B=float(np.max(4/3*G[left]**2)) if left.any() else None
            zs.append({'t0':t0,'barrier_large_size_side':B,'t_of_barrier':float(ts[left][np.argmax(G[left]**2)]) if left.any() else None})
    return {'zeros':zs,'Fp_lo':float(Fp[0]),'G_lo':float(G[0]),'Fp_hi':float(Fp[-1]),'G_hi':float(G[-1]),'A_min':float(A.min()),'A_max':float(A.max())}
p2={}
for c in (0,5):
    for k in ('rho','i'):
        x,y=pts[k]; p2[f'{k}_c{c}']=scan(x,y,c)
out['part2']=p2
p3={}
for y in (2.0,5.0,10.0,30.0,60.0):
    p3[f'y={y}']=scan(0.3,y,0,n=97); p3[f'y={y}']['F_single']=Fs(0.3,y)
out['part3']=p3
json.dump(out,open('field_tests/results/d2402_frame_factor.json','w'),indent=1,default=float)
print(json.dumps(out,indent=1,default=float))
