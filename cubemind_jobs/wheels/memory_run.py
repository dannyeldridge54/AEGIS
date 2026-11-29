"""Instrumented run: the corrected board with Wheel Memory under it, swept, recalled, indexed, learned from, exported for CubeMind.
Run from the AEGIS repo root."""
import contextlib, io, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wheel_engine as W, wheel_memory as M
g = {'__file__': os.path.join(HERE, 'fix_run.py'), '__name__': 'f'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'fix_run.py')).read(), g)
B = g['B']; out = {}
db = os.path.join(HERE, 'wheels_runs.sqlite')
if os.path.exists(db): os.remove(db)
mem = M.WheelMemory(db)
epochs = {'U3': 0, 'U4': 0, 'U5': 1, 'U9': 1, 'U10': 2, 'U10a': 2, 'U10b': 2, 'U10c': 2, 'U11': 2, 'U17': 2}
verified = {'U3 tilt', 'U4 n_s, r, running', 'U10 ΔN_eff (modulus)', 'U10a modulus mass ratio', 'U10b modulus decay rate',
            'U10c release residual', 'U11 baryogenesis', 'U9 gravitino', 'U5 volume mode'}   # each reproduced a locked repo result today
locks = {'U3 tilt': 'D2615', 'U4 n_s, r, running': 'D2615', 'U10 ΔN_eff (modulus)': 'D2621', 'U10a modulus mass ratio': 'D2621',
         'U10b modulus decay rate': 'D2621', 'U10c release residual': 'D2614', 'U11 baryogenesis': 'D2616', 'U9 gravitino': 'D2616', 'U5 volume mode': 'D2617'}
M.instrument(B, mem, epochs, verified, locks)

grid = [(vol, chi, m32, d, T) for vol in (1.111e4, 1.92e4) for chi in (8, 10, 12, 14, 16, 18, 20, 22)
        for m32 in np.logspace(12.5, 14.9, 6) for d in (0.01, 0.02) for T in (3.7e8, 5e8, 8.9e8)]
def sweep():
    for vol, chi, m32, d, T in grid: B.set(Vol=vol, chi=chi, m32=float(m32), delta=d, T_rh=T); B.spin()
t = time.time(); sweep(); out['first_pass_s'] = time.time() - t; s1 = dict(mem.stats)
t = time.time(); sweep(); out['second_pass_s'] = time.time() - t
out['spins'] = len(grid); out['recall'] = dict(first=s1, total=dict(mem.stats))
mem.flush()

# L3: recall by fields instead of recomputing
t = time.time()
q1 = mem.find('WHEEL:U10a', 'VERIFIED:1', 'DBIN:Vol:4.0'); q2 = mem.find('WHEEL:U4', 'OUT:n_s')
inside = [r for r in q2 if 0.9728 - 2*0.0029 <= r['outputs']['n_s'] <= 0.9728 + 2*0.0029]
out['index'] = dict(seconds=time.time() - t, U10a_verified_Vol_bin_4=len(q1), U4_runs=len(q2), U4_inside_2sigma_CMB_DESI=len(inside),
                    chi_C_inside=sorted({round(r['inputs']['C'], 9) for r in inside})[:3])

# L4: merges from verified runs
out['merges'] = mem.learn_merges(n_merges=12)
seqs = {e: json.loads(s) for e, s in mem.c.execute('SELECT engine, seq FROM eqtok')}
out['prior_bits'] = {e.split()[0]: dict(raw=len(s)*3.5, with_merges=mem.prior_bits(s)) for e, s in seqs.items()}

# L5: the stand-in gets more accurate as runs pile up (holdout = fresh real calls the memory never stored)
U4raw = g['U4']; hold = [(c, U4raw.fn(C=c, dN_eff=0.134)['n_s']) for c in (7.3e-7, 9.1e-7, 1.17e-6, 1.43e-6, 1.71e-6)]
out['learning_curve'] = mem.learning_curve('U4 n_s, r, running', 'C', 'n_s', hold, sizes=[2, 3, 4, 6, 8, 12, 16])

# export for CubeMind
out['export'] = mem.export(os.path.join(HERE, 'cubemind_wheels'))
json.dump(out, open(os.path.join(HERE, 'memory_run_results.json'), 'w'), indent=1, default=str)
for k, v in out.items():
    if k == 'merges': print('merges', [m['merged'] for m in v][:8])
    else: print(k, v)
