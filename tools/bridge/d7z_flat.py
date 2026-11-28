import sympy as sp, numpy as np, json
S,Sb,z,zb,t=sp.symbols('S Sb z zb t'); W0,mu=sp.symbols('W0 mu')
K=-sp.log(-sp.I*(S-Sb)-z*zb)-3*sp.log(2*t)
W=W0+mu**2*z; Wb=W0+mu**2*zb
f=[S,z]; fb=[Sb,zb]
G=sp.Matrix(2,2,lambda i,j: sp.diff(K,f[i],fb[j])); Gi=G.inv()
D=[sp.diff(W,a)+sp.diff(K,a)*W for a in f]; Db=[sp.diff(Wb,a)+sp.diff(K,a)*Wb for a in fb]
eK=sp.exp(K)
Fz=eK*Gi[1,1]*D[1]*Db[1]          # inverse-metric index order: Gi[j,i] pairs fb[j]... symmetric at real z
V=eK*sum(Gi[j,i]*D[i]*Db[j] for i in range(2) for j in range(2))
fn=sp.lambdify((S,Sb,z,zb,t,W0,mu),[Fz,V],'numpy')
ys=np.logspace(0,np.log10(60),60); zz=np.sqrt(1e-3); out={}
for w0 in (0.0,1.0):
    a,b=fn(1j*ys,-1j*ys,zz,zz,10.0,w0,1.0); a=np.real(a); b=np.real(b)
    qa=-np.polyfit(np.log(ys),np.log(a),1)[0]; qb=-np.polyfit(np.log(ys),np.log(b),1)[0]
    out[f"W0={w0}"]={"q_Fz":float(qa),"q_V":float(qb),"Fz_y1":float(a[0]),"Fz_y60":float(a[-1]),"V_y1":float(b[0]),"V_y60":float(b[-1])}
out["PASS"]=abs(out["W0=0.0"]["q_Fz"])<=0.03
json.dump(out,open('field_tests/results/d2336_d7z_flat.json','w'),indent=1); print(json.dumps(out,indent=1))
