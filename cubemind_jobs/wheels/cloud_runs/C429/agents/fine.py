import sys, numpy as np; sys.path.insert(0,'/tmp/claude-0/agentS')
from scan import pt
from multiprocessing import Pool
if __name__=='__main__':
    g=[(round(b,4),round(s,3)) for b in [-0.04,-0.03,-0.02,-0.01,0.0,0.01,0.02] for s in np.linspace(0.9,1.4,11)]
    with Pool() as P: o=[x for x in P.map(pt,g) if x]
    for x in sorted(o,key=lambda x:x['S8_cmb']):
        if x['chi2_desi']<6.18: print({a:round(float(b),4) for a,b in x.items()})
