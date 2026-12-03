import json, itertools, numpy as np
from fractions import Fraction as F
R=json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs/C122_dPn_quivers.json'))
A=np.array(R['dP3'][0]['A'])
import sys; sys.path.insert(0,'/home/claude/wheels_repo/cubemind_jobs/wheels')
from dpquiver import sm_assignments
S=[s for s in sm_assignments(A) if s['QL']==3 and s['QR']>=6 and s['higgs']>=1]
print(S)
grid=[F(i,6) for i in range(-12,13)]
for s in S:
    i3,i2=s['U3'],s['U2']; ones=[k for k in range(6) if k not in (i3,i2)]
    # fields: list (ni,nj,count) arrow i->j
    res={}
    for cs in itertools.product(grid,repeat=len(ones)+1):
        c={i2:F(0)}; c[i3]=cs[0]
        for k,v in zip(ones,cs[1:]): c[k]=v
        # SM frame sign: QL arrow
        a=A[i3,i2]
        # arrow i->j has rep (n_i, nbar_j), Y=c_i-c_j. triplet fundamental if node i3 is source.
        if a>0: Yq=c[i3]-c[i2]; trip=+1
        else: Yq=c[i2]-c[i3]; trip=-1
        sgn=trip  # conjugate spectrum if triplet is 3bar
        if sgn*Yq!=F(1,6): continue
        ok=True; nHu=nLd=0; quarks=[]; leps=[]
        for i in range(6):
            for j in range(6):
                if A[i,j]<=0: continue
                Y=sgn*(c[i]-c[j]); n=A[i,j]
                reps={i3,i2}&{i,j}
                if reps=={i3,i2}: continue
                if i3 in reps:
                    t = (+1 if i==i3 else -1)*sgn  # +1 = triplet in SM frame
                    allowed = {F(-2,3),F(1,3)} if t==-1 else {F(2,3),F(-1,3)}  # u^c,d^c  or exotic 3 (vectorlike partner)
                    if Y not in allowed: ok=False;break
                    quarks.append((t,Y,n))
                elif i2 in reps:
                    if Y==F(1,2): nHu+=n
                    elif Y==F(-1,2): nLd+=n
                    else: ok=False;break
                else:
                    if Y not in (F(0),F(1),F(-1)): ok=False;break
                    leps.append((Y,n))
            if not ok: break
        if ok:
            key=(nHu,nLd,tuple(sorted(quarks)),tuple(sorted(leps)))
            res[key]=res.get(key,0)+1
    print('assignment',s)
    for k,v in res.items(): print('  Hu-type',k[0],' L/Hd-type',k[1],' quarks',[(t,str(Y),n) for t,Y,n in k[2]],' singlets',[(str(Y),n) for Y,n in k[3]],' #c',v)
