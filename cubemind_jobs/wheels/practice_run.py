"""Practice run of the Wheel Engine on real AEGIS equations (29 Nov 2026). Run from the AEGIS repo root:
    python3 /path/to/practice_run.py
"""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wheel_engine as W

out = {}
# ---------- 1. forward: the board (equations as written in the repo; U3 tilt, U9 gravitino, U5 volume mode, string scale)
dims = {'chi': {}, 'Vol': {}, 'W0': {}, 'g_s': {}, 'C_K': {}, 'M_P': {'GeV': 1}, 'm32': {'GeV': 1}}
board = [
    W.build_wheel('U3 tilt', 'C = χ/(4(2π)³·Vol)', dims),
    W.build_wheel('U9 gravitino', 'm32 = C_K*W0*M_P/Vol', dims),
    W.build_wheel('U5 volume mode', 'm_vol = 0.348*m32/sqrt(Vol)', dims),
    W.build_wheel('string scale', 'M_s = g_s^(1/4)*M_P/sqrt(4*π*Vol)', dims),
]
vals = dict(chi=12, Vol=1.111e4, W0=5.6e-9, g_s=0.23, C_K=math.sqrt(0.23/(8*math.pi)), M_P=2.435e18, m32=1e14)
for w in board:
    out[w.name] = dict(equation=str(w.eq), rings={k: v for k, v in sorted(w.rings.items())}, readings=w.readings,
                       spin=float(W.spin(w, vals)), spin_up=W.spin_up(w, vals))
# step back: does the tilt wheel, spun, land the repo's n_s?  (outer wheel = the repo's own n_s evaluator)
R = 'tools/rings'; src = open(os.path.join(R, 'four_engine_d2576.py')).read().split('F, itF =')[0]
E = {'__name__': 'm', '__file__': os.path.join(R, 'four_engine_d2576.py')}; exec(src, E)
C = float(W.spin(board[0], vals)); d3 = 1/E['AS0'] - 1/E['DIALS']['alpha_s']
ev = E['ns']['ev'](d3, 0.134, dict(E['Hx'].ADOPTED, C=C)); ns = {t['id']: t for t in ev['terms']}['n_s']['ours']
out['step_back_n_s'] = dict(C=C, C_repo=12/(E['K']*1.111e4), n_s=ns, target=0.9727437309422414, rel=abs(ns/0.9727437309422414-1))
out['strings'] = W.strings(board); out['hubs'] = W.hubs(board)
out['tilt'] = W.tilt(board, vals)

# ---------- 2. reverse spin: hide the tilt law in noisy data with a decoy dial, ask the wheels to find it
rng = np.random.default_rng(7); n = 60
chi = rng.choice(np.arange(4, 32, 2), n).astype(float); Vol = 10**rng.uniform(3.5, 4.5, n); gs = rng.uniform(0.1, 1.2, n)
y = chi/(4*(2*math.pi)**3*Vol) * np.exp(rng.normal(0, 0.01, n))
X = np.c_[chi, Vol, gs]; names = ['chi', 'Vol', 'g_s']
t0 = time.time(); rev = W.reverse_with_control(X, y, names, n_controls=50); t_fast = time.time() - t0
rev['const_target'] = 1/(4*(2*math.pi)**3); rev['const_rel'] = abs(rev['const']/rev['const_target'] - 1)
out['reverse_tilt'] = rev
# null: pure noise must NOT produce a "law"
ynull = 10**rng.normal(-3, 0.5, n)
out['reverse_null'] = W.reverse_with_control(X, ynull, names, n_controls=50)

# ---------- 3. speed: naive loop vs vectorised wheels (same 51 searches)
t0 = time.time()
for _ in range(51): W.reverse_naive(X, y, names)
t_naive = time.time() - t0
out['speed'] = dict(naive_s=round(t_naive, 3), vectorised_s=round(t_fast, 3), speedup=round(t_naive/t_fast, 1))

# ---------- 4. compression lens
out['compression_tilt'] = W.compression(board[0], n_points=n)

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'practice_run_results.json'), 'w'), indent=1, default=str)
print(json.dumps({k: out[k] for k in ['step_back_n_s', 'hubs', 'tilt', 'speed', 'compression_tilt']}, indent=1, default=str))
for k in ('reverse_tilt', 'reverse_null'):
    r = out[k]; print(k, r['equation'], '| p =', r['look_elsewhere_p'], r['verdict'], '| bits', round(r['score_bits'], 1), 'vs control', round(r['control_best_bits'], 1))
for w in board: print(w.name, '| scaling', w.readings['scaling'], '| units', w.readings.get('units'), '| rings', len(w.rings))
