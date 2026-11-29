"""Round 3 speed + coverage pass. Run from the AEGIS repo root."""
import contextlib, io, json, math, os, sys, time
import numpy as np
HERE = '/home/claude/wheels' if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'board_run.py')) else os.path.dirname(os.path.abspath(__file__))
g = {'__file__': os.path.join(HERE, 'board_run.py'), '__name__': 'b'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'board_run.py')).read(), g)
W, B, U4 = g['W'], g['B'], g['U4']; out = {}
vols = np.linspace(1.0e4, 1.2e4, 20)

# baseline: real wheels, every spin from scratch
t = time.time(); base = []
for v in vols: B.values['Vol'] = v; base.append(B.spin()['outputs']['U4 n_s, r, running']['n_s'])
out['sweep_real_s'] = time.time() - t

# memory: same sweep again
W.memoize(U4)
for v in vols: B.values['Vol'] = v; B.spin()
t = time.time()
for v in vols: B.values['Vol'] = v; B.spin()
out['sweep_memo_repeat_s'] = time.time() - t

# stand-in for U4 over the C range the board can reach, checked against the real wheel at unseen points
sur_all = W.Surrogate(U4, 'C', 4e-7, 3e-6, fixed=dict(dN_eff=0.134))
out['surrogate_all_outputs'] = dict(ok=sur_all.ok, by_output=sur_all.err_by_output)
sur = W.Surrogate(U4, 'C', 4e-7, 3e-6, fixed=dict(dN_eff=0.134), outputs=['n_s'], tol=1e-5)   # bar: engine's own n_s noise ~1e-6; data sigma 3e-3
out['surrogate'] = dict(build_s=sur.build_s, max_rel_err=sur.max_rel_err, ok=sur.ok, by_output=sur.err_by_output)
fast = W.fast_wheel(U4, sur); B.wheels['U4 n_s, r, running'] = fast
t = time.time(); fs = []
for v in vols: B.values['Vol'] = v; fs.append(B.spin()['outputs']['U4 n_s, r, running']['n_s'])
out['sweep_fast_s'] = time.time() - t
out['fast_vs_real_max_rel'] = float(max(abs(a/b - 1) for a, b in zip(fs, base)))
# whole-array sweep: 10,000 values of C in one call
Cs = np.exp(np.linspace(math.log(5e-7), math.log(2.5e-6), 10000))
t = time.time(); arr = sur(C=Cs)['n_s']; out['array_10k_s'] = time.time() - t
out['speedup_per_point'] = (out['sweep_real_s']/20) / (out['array_10k_s']/10000)

# changed-only spins: touch W0 (does not reach C) -> U4 should not fire
B.wheels['U4 n_s, r, running'] = U4; B.values['Vol'] = 1.111e4
done, last, fired1 = W.spin_changed(B)
B.values['W0'] *= 1.1; t = time.time(); done, last, fired2 = W.spin_changed(B, last); out['changed_only'] = dict(first=fired1, after_W0=fired2, seconds=time.time()-t)
B.values['W0'] /= 1.1

# coverage
out['uncertainty'] = W.propagate(B, {'Vol': 0.05, 'W0': 0.10})
u9 = B.wheels['U9 gravitino']
out['solve_U9_for_Vol'] = W.solve_for(u9, 'Vol')
out['U9_window_in_W0'] = W.window_to_dial(u9, 'W0', 2.7e12, 9.9e14, B.values)
ns = B.spin()['outputs']['U4 n_s, r, running']['n_s']
out['lights_n_s'] = {'CMB+DESI 0.9728±0.0029': W.light(ns, 0.9728, 0.0029), 'P-ACT-LB 0.9752±0.0030': W.light(ns, 0.9752, 0.0030),
                     'CMB only 0.9682±0.0032': W.light(ns, 0.9682, 0.0032)}
# n_s over the whole allowed chi range in one array call (topology scan, uses the stand-in; chi 4..30 even)
chis = np.arange(4, 31, 2); Cchi = chis/(4*(2*math.pi)**3*1.111e4)
inside = (Cchi >= sur.lo) & (Cchi <= sur.hi)
out['chi_scan'] = {int(c): (round(float(sur(C=x)['n_s']), 5) if ok else 'outside stand-in range') for c, x, ok in zip(chis, Cchi, inside)}
out['chi_scan_real_check'] = {int(c): round(U4.fn(C=float(x), dN_eff=0.134)['n_s'], 5) for c, x in zip(chis[::4], Cchi[::4])}
json.dump(out, open(os.path.join(HERE, 'speed_run_results.json'), 'w'), indent=1, default=str)
for k, v in out.items(): print(k, v)
