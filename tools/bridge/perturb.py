import math, json
a0=[59.0,29.6,1/0.118]; seg=[(91.19,1e3,(41/10,-19/6,-7)),(1e3,2.6e5,(9/2,-7/6,-5))]; mssm=(33/5,1,-3); db=(6/5,4,3); top=2e16; out={}
def run(a,mu0,mu1,b): return [x-bi/(2*math.pi)*math.log(mu1/mu0) for x,bi in zip(a,b)]
for M in (2.6e5,1e8,1e11,1e14):
    a=a0[:]; mins=a[:]
    for lo,hi,b in seg: a=run(a,lo,hi,b); mins=[min(m,x) for m,x in zip(mins,a)]
    if M>2.6e5: a=run(a,2.6e5,M,mssm); mins=[min(m,x) for m,x in zip(mins,a)]
    a=run(a,M,top,[x+y for x,y in zip(mssm,db)]); mins=[min(m,x) for m,x in zip(mins,a)]
    amax=[1/m if m>0 else float('inf') for m in mins]
    out[f"{M:.1e}"]={"inv_alpha_at_2e16":[round(x,2) for x in a],"alpha_max":[round(x,4) for x in amax],"pass":all(x<=0.3 for x in amax)}
n=sum(v["pass"] for v in out.values()); out["verdict"]="PASS" if n==4 else ("COND" if n else "FAIL")
json.dump(out,open('field_tests/results/d2346_perturbativity.json','w'),indent=1); print(json.dumps(out,indent=1))
