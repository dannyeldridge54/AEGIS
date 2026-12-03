import numpy as np
gs,W0,V,taus=0.1065,3.79,6.74e4,1.8; Mp=2.435e18; alpha=0.5
print("Item1: V = t2*tau_f + ..., tau_f=t1^2+t1 t9-t9^2; 2-mod: V=t1^2 t2 -> V=0.5*sqrt(tau_f)*tau_b, D_b=(2,-1)")
for lab,ckk,cw in [("FI-LV",0.1,5),("FI-SV1",0.15,1),("FI-SV2",0.18,1.5),("O(1)",1,1),("BHK-like",1e-2,1e-2/2),("R=1",np.sqrt(0.5),1)]:
    R=ckk**2/(alpha*cw); tf=(gs**2*V*R)**(2/3); tb=V/(alpha*np.sqrt(tf))
    A=(gs*ckk)**2;B=4*alpha*cw
    print(f"{lab:9s} R={R:.3g} tau_f={tf:.3g} tau_b={tb:.3g} t_curve(=2sqrt tf)={2*np.sqrt(tf):.2f}")
print("gs^2 V =",gs**2*V)
# Item2
m32=np.sqrt(gs/(8*np.pi))*W0/V; print("m3/2 GeV",m32*Mp)
As=2.1e-9; r=4.6e-4; Vinf=1.5*np.pi**2*As*r; H=np.sqrt(Vinf/3); print("Vinf",Vinf,"H GeV",H*Mp)
Vlvs=m32**2*3*np.sqrt(taus)/(4*2*np.pi*V); print("LVS depth ~",Vlvs,"ratio Vinf/Vlvs",Vinf/Vlvs)
mV0=m32*np.sqrt(np.sqrt(taus)/(V*1)) ; print("vacuum m_V ~ GeV",mV0*Mp, "m_V0/H",mV0/H)
# beta window: one-modulus (p=3) and fibred (p=2)
for name,p,kin in [("1-mod K=-3ln",3,2/3),("fibred tau_b",2,2.0)]:
    bt=p/(2*(p+1)) # beta*tau at min: f'=-p/t+2b/(1-2bt)=0
    x=1-2*bt; f2=p+4*bt**2/x**2; m2=kin*3*f2
    expo=1.5 if p==3 else 1.0  # Vol ∝ tau^expo
    w=np.exp(0.8/expo)
    print(name,"beta*tau=",bt,"m_V/H=",np.sqrt(m2),"beta*tau window",bt/w,bt*w)
for tf in [2.1,10.6,83.6]:
    tb=V/(alpha*np.sqrt(tf)); print("tau_f",tf,"tau_b",tb,"beta=1/(3tau_b)",1/(3*tb),"window",0.150/tb,0.742/tb)
print("proxy tau=V^(2/3)",V**(2/3),"beta",3/8/V**(2/3))
