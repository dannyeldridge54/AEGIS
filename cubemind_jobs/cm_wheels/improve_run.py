"""Improvement round: re-run the practice board with the v2 wheels and measure what changed."""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wheel_engine as W
out = {}
dims = {'chi': {}, 'Vol': {}, 'W0': {}, 'g_s': {}, 'C_K': {}, 'M_P': {'GeV': 1}, 'm32': {'GeV': 1}}
board = [W.build_wheel('U3 tilt', 'C = χ/(4(2π)³·Vol)', dims),
         W.build_wheel('U9 gravitino', 'm32 = C_K*W0*M_P/Vol', dims),
         W.build_wheel('U5 volume mode', 'm_vol = 0.348*m32/sqrt(Vol)', dims),
         W.build_wheel('string scale', 'M_s = g_s^(1/4)*M_P/sqrt(4*π*Vol)', dims)]
out['as_written_vs_canonical'] = {w.name: dict(as_written=w.readings['as_written'], canonical=w.readings['canonical'],
                                  rings=w.rings) for w in board}
out['chains'] = W.chains(board)

# vocabulary: encode every wheel, decode back, check it is the same equation
V = W.Vocab(); rt = {}
for w in board:
    seq = V.encode(W.parse(w.readings['as_written'], as_written=True) if False else w.eq)
    back = V.decode(seq); rt[w.name] = dict(ids=seq, round_trip=bool(W.sp.simplify(back.lhs - w.eq.lhs) == 0 and W.sp.simplify(back.rhs - w.eq.rhs) == 0))
out['vocab'] = dict(size=len(V.tok), round_trips=rt, table=V.table())

# reverse spin, three ways, same data (3 dials incl. a decoy) and a 4-dial stress test
rng = np.random.default_rng(7); n = 60
chi = rng.choice(np.arange(4, 32, 2), n).astype(float); Vol = 10**rng.uniform(3.5, 4.5, n); gs = rng.uniform(0.1, 1.2, n)
y = chi/(4*(2*math.pi)**3*Vol) * np.exp(rng.normal(0, 0.01, n)); X = np.c_[chi, Vol, gs]; names = ['chi', 'Vol', 'g_s']
t = time.time(); [W.reverse_naive(X, y, names) for _ in range(51)]; t_naive = time.time() - t
t = time.time(); r1 = W.reverse_with_control(X, y, names, n_controls=50); t_v1 = time.time() - t
W.reverse_fast(X, y, names, n_controls=1)  # warm the design cache once (first spin)
t = time.time(); r2 = W.reverse_fast(X, y, names, n_controls=50); t_v2 = time.time() - t
out['speed_3dial'] = dict(naive=t_naive, v1=t_v1, v2=t_v2, v2_vs_naive=t_naive/t_v2, v2_vs_v1=t_v1/t_v2, same_answer=r1['exps'] == r2['exps'])
out['reverse_v2'] = r2
W4 = rng.uniform(1e-9, 1e-8, n); X4 = np.c_[X, W4]
t = time.time(); r4 = W.reverse_fast(X4, y, names + ['W0'], n_controls=50); out['stress_4dial'] = dict(seconds=time.time()-t, **r4)
ynull = 10**rng.normal(-3, 0.5, n); out['null_v2'] = W.reverse_fast(X, ynull, names, n_controls=50)

# zoom in on the fitted constant: does it read as a clean number, and does that beat random numbers?
c = r2['const']; out['constant'] = dict(fitted=c, **W.recognise_constant(c), control=W.constant_control(c))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'improve_run_results.json'), 'w'), indent=1, default=str)
for w in board: print(w.name, '| written:', w.readings['as_written'], '| canonical:', w.readings['canonical'])
print('chains', out['chains'])
print('vocab size', out['vocab']['size'], {k: v['round_trip'] for k, v in rt.items()})
print('speed', {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out['speed_3dial'].items()})
print('reverse', r2['equation'], r2['verdict'], 'p', r2['look_elsewhere_p'])
print('4-dial', r4['equation'], r4['verdict'], round(out['stress_4dial']['seconds'], 3), 's', r4['arrangements'], 'arrangements')
print('null', out['null_v2']['equation'], out['null_v2']['verdict'], out['null_v2']['look_elsewhere_p'])
print('constant', out['constant'])
