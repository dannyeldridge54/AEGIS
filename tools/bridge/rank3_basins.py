import numpy as np, json, time
src=open('tools/bridge/rank3_container.py').read().split("out={}")[0]
ns={}; exec(src,ns); E0=ns['E0']; Mof=ns['Mof']
def lnE(p): return np.log(E0(Mof(p[0],np.exp(p[1]),p[2])))
def grad(f,p,h):
    g=np.zeros(3)
    for i in range(3):
        a=np.array(p,float);b=a.copy();a[i]+=h;b[i]-=h; g[i]=(f(a)-f(b))/(2*h)
    return g
def F(p):
    g=grad(lnE,p,1e-4); return 4/9*(np.exp(2*p[1])*g[0]**2+g[1]**2+3*g[2]**2)
def run(p):
    p=np.array(p,float)
    for k in range(1500):
        f=F(p)
        if f<1e-4: 
            e=E0(Mof(p[0],np.exp(p[1]),p[2])); kind='cubic(i-type)' if abs(e-3.8219)<2e-3 else 'hex(rho-type)' if abs(e-3.6685)<2e-3 else 'OTHER'
            return {'out':'ZERO','kind':kind,'E':e,'steps':k,'x':p[0],'y':np.exp(p[1]),'t':p[2],'F':f}
        if abs(p[2])>10 or p[1]>np.log(300): return {'out':'RUNAWAY','steps':k,'x':p[0],'y':np.exp(p[1]),'t':p[2],'F':f}
        gi=np.array([2*np.exp(2*p[1]),2.0,6.0]); d=-gi*grad(F,p,1e-3); n=np.sqrt(np.sum(d*d/gi))
        if n<1e-14: return {'out':'STALLED','steps':k,'x':p[0],'y':np.exp(p[1]),'t':p[2],'F':f}
        step=min(0.04, 0.5*np.sqrt(f)/max(n,1e-30)*np.sqrt(f)+1e-3) if f<1e-2 else 0.04
        p=p+step*d/n
    return {'out':'UNDECIDED','steps':1500,'x':p[0],'y':np.exp(p[1]),'t':p[2],'F':F(p)}
starts=[(0.3,y,t) for y in (1.5,2.5,4,6,8) for t in (-4,-2,-1,0,1,2,4)]+[(0.45,y,t) for y in (2.5,6) for t in (-2,-1,0,1,2)]
out=[]
for (x,y,t) in starts:
    t0=time.time(); r=run([x,np.log(y),t]); r.update({'start':[x,y,t],'sec':time.time()-t0}); out.append(r)
    json.dump(out,open('field_tests/results/d2400_rank3_basins.json','w'),indent=1,default=float)
    print(x,y,t,r['out'],r.get('kind',''),round(float(r['y']),3),round(float(r['t']),3),r['steps'],round(r['sec']),flush=True)
