import contextlib, io, json, math, os, sys, time
HERE = '/home/claude/wheels'; ORDER = sys.argv[1]; sys.argv = [sys.argv[0]]
g = {'__file__': os.path.join(HERE, 'live_board.py'), '__name__': 'lb'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'live_board.py')).read(), g)
B, EN, d3 = g['B'], g['EN'], g['d3']; LOG = open(f'{HERE}/cloud_runs/c61b_{ORDER}_log.txt', 'w')
def log(*a): print(*a, file=LOG, flush=True)
D0 = {k: v[0] for k, v in g['DIALS'].items()}; base = dict(D0)
LAY = {'L0': {'Vol': (1.11e4, 6e4, 'log')}, 'L1': {'m32': (2.72e12, 9.93e14, 'log'), 'phi_dil': (0.1, 1.0, 'lin'), 'omega_p': (0.05, 1.5, 'lin')},
       'L2': {'mu_ratio': (0.1, 10.0, 'log')}, 'L3': {'delta': (0.005, 0.08, 'log'), 'T_rh': (7.7e8, 3.9e9, 'log'), 'eps_centre': (-0.2, 0.2, 'lin')}}
seq = ['L0', 'L1', 'L2', 'L3'] if ORDER == 'A' else ['L3', 'L2', 'L1', 'L0']
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
def evaluate(v):
    B.set(**v); o = B.spin()['outputs']; S = {}
    lights = {f'{n.split()[0]}:{k[6:]}': NAME[x] for n, d in o.items() for k, x in d.items() if k.startswith('light_')}
    C = 12/(4*(2*math.pi)**3*v['Vol'])*v['chi']/12
    p = EN['ns']['pulls'](EN['ns']['ev'](d3, v['dN_base'], dict(EN['Hx'].ADOPTED, C=C)))
    for k, x in p.items():
        if isinstance(x, (int, float)) and not isinstance(x, bool) and k.replace('pull_', '') not in ('wino', 'gluino', 'proton'): S['U4:' + k.replace('pull_', '')] = (float(x), 2)
    S['U13:stab'] = ((math.log10(o['U13 Higgs vs stability']['M_S']) - o['U13 Higgs vs stability']['log10_bound'])/0.7, 1)
    for nm in ('PantheonP', 'Union3', 'DESY5'): S['U18:' + nm] = (math.sqrt(max(o['U18 dark energy']['dchi2_' + nm], 0)/2.30), 1)
    S['U24:Neff'] = (o['U24 dark-radiation decoupling']['z_Neff'], 2)
    S['U22:EFT'] = (math.log10(o['U22 hidden glueballs']['m_glueball']/o['U22 hidden glueballs']['M_s'])/math.log10(2), 1)
    loss = sum(max(0.0, abs(s) - 1)**2 if kind == 2 else max(0.0, s - 1)**2 for s, kind in S.values()) + 4*sum(x == 'OUT' for x in lights.values())
    return loss, S, lights
def to_u(d, x):
    lo, hi, sc = [L[d] for L in LAY.values() if d in L][0]
    return (math.log(x/lo)/math.log(hi/lo)) if sc == 'log' else (x - lo)/(hi - lo)
def from_u(d, u):
    lo, hi, sc = [L[d] for L in LAY.values() if d in L][0]; u = min(1.0, max(0.0, u))
    return lo*(hi/lo)**u if sc == 'log' else lo + u*(hi - lo)
v = dict(base); best_chi = None
L0, S0, l0 = evaluate(v); log('START loss', round(L0, 4), {k: sum(x == k for x in l0.values()) for k in ('IN', 'EDGE', 'OUT')})
hist = []; nulls = 0
for rot in range(6):
    Lstart = evaluate(v)[0]
    for lay in seq:
        if lay == 'L0':
            trial = {c: evaluate(dict(v, chi=c))[0] for c in (12, 16, 20, 24)}; v['chi'] = min(trial, key=trial.get)
        dials = list(LAY[lay]); Lc = evaluate(v)[0]; grad = {}
        for d in dials:
            u = to_u(d, v[d]); h = 0.03
            Lp = evaluate(dict(v, **{d: from_u(d, u + h)}))[0]; Lm = evaluate(dict(v, **{d: from_u(d, u - h)}))[0]; grad[d] = (Lp - Lm)/(2*h)
        nrm = math.sqrt(sum(x*x for x in grad.values())) or 1.0; step = 0.2; moved = False
        while step > 0.005:
            nv = dict(v, **{d: from_u(d, to_u(d, v[d]) - step*grad[d]/nrm) for d in dials}); Ln = evaluate(nv)[0]
            if Ln < Lc - 1e-6: v = nv; moved = True; break
            step /= 2
        Lnow, S, l = evaluate(v)
        log(f'rot {rot} {lay} loss {Lc:.4f} -> {Lnow:.4f}', 'moved' if moved else 'null', {d: f'{v[d]:.4g}' for d in dials}, 'chi', v['chi'],
            {k: sum(x == k for x in l.values()) for k in ('IN', 'EDGE', 'OUT')})
    Lend = evaluate(v)[0]; hist.append((rot, Lstart, Lend)); nulls = nulls + 1 if Lstart - Lend < 1e-3 else 0
    if nulls >= 2: break
Lf, Sf, lf = evaluate(v)
out = dict(order=ORDER, start_loss=L0, end_loss=Lf, rotations=hist, dials={d: v[d] for L in LAY.values() for d in L} | {'chi': v['chi']},
           lights_start={k: sum(x == k for x in l0.values()) for k in ('IN', 'EDGE', 'OUT')}, lights_end={k: sum(x == k for x in lf.values()) for k in ('IN', 'EDGE', 'OUT')},
           not_IN_end=[k for k, x in lf.items() if x != 'IN'], scores_end={k: s for k, (s, _) in Sf.items()})
json.dump(out, open(f'{HERE}/cloud_runs/C61b_compass_{ORDER}.json', 'w'), indent=1, default=float); log('DONE', json.dumps({k: out[k] for k in ('start_loss', 'end_loss', 'lights_start', 'lights_end')}, default=float))
