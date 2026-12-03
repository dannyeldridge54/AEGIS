import sys, numpy as np, math, json
sys.path.insert(0, '/tmp/claude-0/agentS')
from multiprocessing import Pool
def pt(a):
    b, s = a
    import s8_coupled as S, coupled2 as Q2
    try:
        w = Q2.project('exp', s, b, False)
        if not w: return None
        r = S.s8_coupled(b, s); ra = S.s8_coupled(b, s, cmb_anchored=True)
    except Exception as e: return None
    # DESI DR2 + CMB + DES-Dovekie (registry DESI_w0wa_DESDovekie): centre (-0.803,-0.72), sig (0.054,0.21), rho -0.59
    c = np.array([-0.803, -0.72]); sg = np.array([0.054, 0.21]); C = np.array([[sg[0]**2, -0.59*sg[0]*sg[1]], [-0.59*sg[0]*sg[1], sg[1]**2]])
    d = np.array([w['w0e'], w['wae']]) - c; chi2 = float(d @ np.linalg.solve(C, d))
    return dict(beta=b, slope=s, w0=w['w0e'], wa=w['wae'], chi2_desi=chi2, S8=r['S8'], S8_cmb=ra['S8'], dln_mc=r['dln_mc'])
if __name__ == '__main__':
    grid = [(round(b, 4), round(s, 3)) for b in np.linspace(-0.12, 0.12, 25) for s in np.linspace(0.2, 2.2, 21)]
    with Pool() as P: out = [o for o in P.map(pt, grid, chunksize=4) if o]
    json.dump(out, open('/tmp/claude-0/agentS/scan.json', 'w'), indent=0)
    ok = [o for o in out if o['chi2_desi'] < 6.18]   # 2-sigma, 2 dof
    print(len(out), 'points;', len(ok), 'within DESI 2 sigma (2 dof)')
    for o in sorted(ok, key=lambda o: o['chi2_desi'])[:25]: print({k: round(v, 4) for k, v in o.items()})
    hit = [o for o in ok if 0.785 <= o['S8_cmb'] <= 0.805 and abs(o['beta']) <= 0.073]
    print('DESI-2sig & |beta|<=0.073 & S8_cmb in [0.785,0.805]:', len(hit))
    for o in hit: print({k: round(v, 4) for k, v in o.items()})
    hit2 = [o for o in ok if 0.785 <= o['S8_cmb'] <= 0.805]
    print('DESI-2sig & S8_cmb in band (any beta):', len(hit2)); [print({k: round(v, 4) for k, v in o.items()}) for o in hit2[:15]]
