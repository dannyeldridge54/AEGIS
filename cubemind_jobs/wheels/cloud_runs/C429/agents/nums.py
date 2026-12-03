import math
MP=2.435e18; gs=0.1065; W0=3.79; V=6.74e4
m32=math.sqrt(gs/(8*math.pi))*W0/V*MP; mphi=m32/math.sqrt(V)
Ms=MP*gs**0.25/math.sqrt(4*math.pi*V)
print(f"m32 {m32:.3g}  m_Phi {mphi:.3g}  M_s {Ms:.3g}  soft(seq p.75) {m32*V**-0.75:.3g}  soft(D7) {m32/math.log(MP/m32):.3g}..{m32:.3g}")
u=mphi**3/(48*math.pi*MP**2)
pref=lambda g:(43/7)*(10.75/g)**(1/3)
def Td(gtot,g=106.75): return (90/(math.pi**2*g))**0.25*math.sqrt(gtot*u*MP)
c=V**(-0.25); c0=90*12.25*c**4*math.sqrt(1-4*c*c); z=7.34e-5
gv0=2*z*z+c0; print(f"current: Gamma_vis/u {gv0:.4f} dNeff {pref(106.75)/gv0:.3g} Td {Td(1+gv0):.3g} BR_vis {gv0/(1+gv0):.3f}")
for gam in (0.45,0.7,1.0,2.35):
    gv=6*gam**2; print(f"D7 D-term-tied gamma {gam}: dNeff {pref(106.75)/gv:.3f}  Td {Td(1+gv):.3g} BR_vis {gv/(1+gv):.3f}")
for zz in (0.5,1,2):
    print(f"D7 loop-fixed, gauge closed, GM z={zz}: dNeff {pref(106.75)/(2*zz*zz):.2f}")
print("K3-fibre SM (HMRW loop eq3.36, z=0): dNeff", round(pref(106.75)*5/24,3))
# 1-loop running SM to Ms then HSS(MSSM) above m_soft
a=[59.0,29.6,8.47]; bSM=[41/10,-19/6,-7]; bMS=[33/5,1,-3]
for msoft in (m32/math.log(MP/m32), m32):
    L1=math.log(msoft/91.19)/(2*math.pi); L2=math.log(Ms/msoft)/(2*math.pi)
    r=[a[i]-bSM[i]*L1-bMS[i]*L2 for i in range(3)]
    print(f"alpha^-1 at M_s (HSS at {msoft:.2g}): a1(GUT) {r[0]:.1f} a2 {r[1]:.1f} a3 {r[2]:.1f}   aY(raw)={r[0]*3/5:.1f}")
print("flux quantum 1/(2 g_s) =",round(1/(2*gs),2), " D3-node alpha^-1 =",round(1/(6*gs),2))
