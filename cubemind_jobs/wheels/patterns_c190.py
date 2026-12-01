"""C190 (lock PREREG_C190): do the gap windows fit the field's scaling (LVS ladder, Z3 thirds) or tie to laws (flatness, energy conservation, ordering)?"""
import json, math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); MP = 2.435e18
LADDER = sorted({k/4 for k in range(13)} | {k/6 for k in range(13)}); Z3 = sorted({k/3**n for k in range(1, 28) for n in range(4)})
MASSY = {'knob_MN3', 'knob_MN2', 'knob_M1'}   # containers in GeV
def centre(lo, hi): return math.sqrt(lo*hi) if lo > 0 and hi/lo > 20 else (lo + hi)/2
def near(x, grid, tol, rel=False): return any(abs(x - g) <= (tol*abs(g) if rel else tol) for g in grid)
def s1(cs, Vol, boxes, N=10000, rng=random.Random(1)):
    ps = [math.log(MP/c)/math.log(Vol) for c in cs]; real = sum(near(p, LADDER, 0.02) for p in ps)/len(ps) if ps else float('nan')
    sims = []
    for _ in range(N):
        r = [math.exp(rng.uniform(math.log(b[0]), math.log(b[1]))) for b in boxes]; sims.append(sum(near(math.log(MP/x)/math.log(Vol), LADDER, 0.02) for x in r)/len(r))
    sims.sort(); return dict(p=ps, frac=real, p95=sims[int(0.95*N)], pattern=real > sims[int(0.95*N)])
def s2(cs, boxes, N=10000, rng=random.Random(2)):
    real = sum(near(c, Z3, 0.02, rel=True) for c in cs)/len(cs) if cs else float('nan'); sims = []
    for _ in range(N):
        r = [rng.uniform(*b) if b[1]/max(b[0], 1e-300) <= 20 else math.exp(rng.uniform(math.log(max(b[0], 1e-12)), math.log(b[1]))) for b in boxes]
        sims.append(sum(near(x, Z3, 0.02, rel=True) for x in r)/len(r))
    sims.sort(); return dict(frac=real, p95=sims[int(0.95*N)], pattern=real > sims[int(0.95*N)])
def control():
    Vol = 1e5; planted = [MP*Vol**(-p) for p in (0.5, 1.0, 1.5, 7/6)]; b = [(c/100, c*100) for c in planted]
    a = s1(planted, Vol, b, N=2000); z = s2([1/3, 2/3, 4/9, 1.0], [(0.01, 1.0)]*4, N=2000)
    return dict(s1=a['frac'], s1_beats=a['pattern'], s2=z['frac'], s2_beats=z['pattern'], ok=a['frac'] == 1.0 and a['pattern'] and z['frac'] == 1.0 and z['pattern'])
def run(cand):
    import wheel as WH, field as FD, breaks as BK, moduli_dr as MD
    C = json.load(open(os.path.join(HERE, 'cloud_runs', f'CONTAINERS_{cand}.json'))); B = dict(WH.CFG['knob_boxes']); R = json.load(open(os.path.join(HERE, 'data_registry.json')))
    g, d, der, *_ = FD.wire(cand); Vol = d['Vol']
    op = {k: v for k, v in C.items() if v['status'] == 'open' and v.get('window') and k in B}
    mk = [k for k in op if k in MASSY]; dk = [k for k in op if k not in MASSY and 0 < op[k]['window'][0] and op[k]['window'][1] <= 10]
    S1 = s1([centre(*op[k]['window']) for k in mk], Vol, [B[k] for k in mk]); S1['which'] = dict(zip(mk, [round(p, 4) for p in S1['p']]))
    S2 = s2([centre(*op[k]['window']) for k in dk], [B[k] for k in dk]); S2['which'] = {k: round(centre(*op[k]['window']), 5) for k in dk}
    S2['hits'] = [k for k in dk if near(centre(*op[k]['window']), Z3, 0.02, rel=True)]
    # S3 laws
    h = 0.674; Om = R['omega_m'][0]/h**2; Orad = 4.18e-5/h**2*(1 + 0.2271*3.044)/(1 + 0.2271*3.044)
    OL = op.get('knob_OmegaL', {}).get('window'); flat = (OL[0] + Om + Orad <= 1 <= OL[1] + Om + Orad) if OL else None
    zz = op.get('knob_zGM', {}).get('window'); zd = op.get('knob_zD', {}).get('window')
    c = MD.calc(d['m32'], Vol, d['T_rh'], z=centre(*zz) if zz else 1.0, zD_ratio=centre(*zd) if zd else 1.0)
    u = 1.0; fr = [1/(1 + 2*(centre(*zz) if zz else 1)**2 + 2*((centre(*zd) if zd else 1)*(centre(*zz) if zz else 1))**2)]
    energy = abs(sum([fr[0], fr[0]*2*(centre(*zz) if zz else 1)**2, fr[0]*2*((centre(*zd) if zd else 1)*(centre(*zz) if zz else 1))**2]) - 1) < 1e-12
    BB = BK.breaks(d, der); order = ['string_scale', 'PS_breaking', 'soft_scale', 'reheating', 'dark_weak_dec', 'electroweak', 'QCD', 'nu_decoupling', 'np_freeze', 'BBN', 'recombination']
    seq = [(k, BB[k]) for k in order if k in BB]; mono = all(a[1] >= b[1] for a, b in zip(seq, seq[1:])); bad = [(a[0], b[0]) for a, b in zip(seq, seq[1:]) if a[1] < b[1]]
    S3 = dict(flatness=dict(Omega_L_window=OL, Omega_m=Om, contains_1=flat), energy_split=dict(fractions_axion_vis_dark=[fr[0], fr[0]*2*(centre(*zz) if zz else 1)**2, 1 - fr[0] - fr[0]*2*(centre(*zz) if zz else 1)**2], sums_to_1=energy),
              ordering=dict(monotone=mono, out_of_order=bad))
    return dict(candidate=cand, S1=S1, S2=S2, S3=S3)
if __name__ == '__main__':
    print('control', control()); res = {}
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']:
        r = run(c); res[c] = r
        print(f"\n{c}\n S1 LVS ladder (masses): {r['S1']['which']} frac on ladder {r['S1']['frac']:.2f} vs random p95 {r['S1']['p95']:.2f} -> {'PATTERN' if r['S1']['pattern'] else 'no pattern'}")
        print(f" S2 Z3 rationals: hits {r['S2']['hits']} frac {r['S2']['frac']:.2f} vs random p95 {r['S2']['p95']:.2f} -> {'PATTERN' if r['S2']['pattern'] else 'no pattern'}")
        print(f" S3 laws: {r['S3']}")
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', 'C190_patterns.json'), 'w'), indent=1, default=str)
