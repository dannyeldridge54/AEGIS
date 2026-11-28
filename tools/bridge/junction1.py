import math, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k10_warped as K
out={}
for name,T in (('1e6',math.log(1e6)),('1e12',math.log(1e12))):
    lo,hi=-0.6,-0.2
    for _ in range(40):
        mid=(lo+hi)/2
        if K.lam(mid,4000,T=T)[0]<0: lo=mid
        else: hi=mid
    pred=-0.25-(math.pi/T)**2
    out[name]=dict(T=T,onset=(lo+hi)/2,predicted=pred,diff=(lo+hi)/2-pred,ok=abs((lo+hi)/2-pred)<0.005)
out['PASS']=all(v['ok'] for v in out.values())
out['q_from_lattice']={str(R):dict(sym=s,q_mass2=math.exp(2*math.pi/R),q_mass=math.exp(math.pi/R)) for R,s in ((9.53369526,'odd'),(12.1730083,'odd'),(13.7797513,'even'),(14.3585095,'odd'))}
json.dump(out,open('field_tests/results/d2354_junction1.json','w'),indent=1); print(json.dumps(out,indent=1))
