import math, json, itertools
G={'SO8':6,'E6':12,'E7':18,'E8':30}; pairs=[(x,y) for x,y in itertools.combinations(G,2)]
def sig(p,lr): a,b=2*math.pi/G[p[0]],2*math.pi/G[p[1]]; return (lr+math.log(G[p[1]]/G[p[0]]))/(a-b)
def best(pv,pd,tv=20.15,td=40.3):
    bestv=None
    for i in range(-4605,6908):           # ln r from ln 0.01 to ln 1000 in 0.001 steps
        lr=i/1000; sv,sd=sig(pv,lr),sig(pd,lr)
        if sv<=0 or sd<=0: continue
        e=max(abs(sv-tv)/tv,abs(sd-td)/td)
        if bestv is None or e<bestv[0]: bestv=(e,math.exp(lr),sv,sd)
    return bestv
def mass(p,r,sc):
    a,b=2*math.pi/G[p[0]],2*math.pi/G[p[1]]; A,B=r,1.0
    W0=-(A*math.exp(-a*sc)-B*math.exp(-b*sc))
    def V(s):
        W=W0+A*math.exp(-a*s)-B*math.exp(-b*s); Wp=-a*A*math.exp(-a*s)+b*B*math.exp(-b*s); D=Wp-3*W/(2*s)
        return (1/(2*s)**3)*((2*s)**2/3*D*D-3*W*W)
    h=1e-4*sc; Vpp=(V(sc+h)-2*V(sc)+V(sc-h))/h**2
    return math.sqrt(2*sc*sc/3*Vpp)*2.435e18 if Vpp>0 else None
table={}
for pv in pairs:
    for pd in pairs:
        b=best(pv,pd); table[f"{pv[0]}+{pv[1]} | {pd[0]}+{pd[1]}"]=None if b is None else dict(err=b[0],r=b[1],s_vis=b[2],s_dark=b[3])
ok=[k for k,v in table.items() if v and v['err']<=0.05]
L=table["E6+E8 | E7+E8"]; a_=2*math.pi/12; b_=2*math.pi/30
def exact(p,r): a,b=2*math.pi/G[p[0]],2*math.pi/G[p[1]]; return math.log(a*r/b)/(a-b)
mv=mass(('E6','E8'),L['r'],exact(('E6','E8'),L['r'])); md=mass(('E7','E8'),L['r'],exact(('E7','E8'),L['r']))
out=dict(lens=L,mass_vis_GeV=mv,mass_dark_GeV=md,n_pass=len(ok),passing=ok,p_look_elsewhere=len(ok)/36,
         PASS=bool(L['err']<=0.05 and mv and md and mv>=5.7e12 and md>=5.7e12))
json.dump(dict(out=out,table=table),open('field_tests/results/d2351_e7_dark.json','w'),indent=1); print(json.dumps(out,indent=1))
