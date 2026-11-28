import math, json
out={}
m=687.0; a2=0.03479; sv=2*math.pi*a2**2/m**2*1.1663e-17  # GeV^-2 -> cm^3/s (hbar^2 c^3: 0.3894e-27 cm^2 * 2.998e10 cm/s)
k8={f"S={S},f={f}": 0.3*S*f*f*sv/m for S in (1,3) for f in (0.10,0.40)}
out['K8']={"sigma_v_cm3s":sv,"p_ann":k8,"limit":3.2e-28,"pass":k8["S=3,f=0.4"]<3.2e-28}
al=1/137.036; GF=1.1664e-5; g2sq=4*math.pi*a2; M=2.6e5
br={d:48*math.pi**3*al/GF**2*((g2sq/(16*math.pi**2))*d/M**2)**2 for d in (1.0,0.1)}
out['F13']={"BR":br,"BR_tanb4_delta1":br[1.0]*16,"limit":1.5e-13,"pass":br[1.0]<1.5e-13}
v=246.0; T=4*1.0*v**2/(16*math.pi**2*(1/127.9)*M**2)
out['E6']={"v2_over_M2":(v/M)**2,"T_est":T,"limit":0.1,"pass":abs(T)<0.1}
json.dump(out,open('field_tests/results/d2347_untested_pass.json','w'),indent=1); print(json.dumps(out,indent=1))
