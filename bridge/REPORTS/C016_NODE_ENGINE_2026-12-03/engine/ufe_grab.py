"""C431 GRAB: grab every OUT light, press each free master dial both ways, steer by greedy combination (PREREG_C431_GRAB)."""
import os, sys, json, time, warnings
from multiprocessing import Pool
warnings.filterwarnings('ignore')
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
BASE = dict(W0=3.789, g_s=0.1065, W0_from='flux')
MOVES = {  # dial: list of alternative values (fixed in the lock)
 'AD_flat_n': [4.0, 8.0], 'beta_dtheta': [0.1, 1.0], 'ckm12_gst': [1.0], 'dD_nu': [1/3, 3.0], 'dark_copy': ['full', 'none'],
 'dark_mismatch': [1/3, 3.0], 'dark_photon_plasma': [1.0], 'dark_seed_3vol': [1.0], 'eps_D': [1e-9, 1e-6], 'eps_centre': [1.0],
 'fermion_model': [4.0, 7.0, 8.0], 'flavour_vev': [1.0], 'hid_balance': [1.0], 'kappa_decay': [1/3, 3.0], 'lamHD': [1e-4, 1e-8],
 'lepton_circulant': [1.0], 'loop_selfconsistent': [1.0], 'mu_ratio': [1.0898/3, 1.0898*3], 'mu_sign': [1.0], 'mu_tau_mirror': [1.0],
 'nH_quiver': [1.0, 3.0], 'nu1_cubic_Ms': [0.0], 'p': [0.5, 1.0], 'sfermion_channel': [1.0], 'tanb_in': [3.0, 30.0], 'theta2_D': [1e-10, 1e-3],
 'theta_a': [0.1, 1.0], 'thread_amp': [1e-5, 1e-3], 'winding_running': [0.0], 'xi_D': [0.2/3, 0.6]}

def spin(over):
    import ufe_engine as UE, field as FD
    try: L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(BASE, **over))['L']
    except Exception as e: return dict(over=over, err=repr(e)[:200])
    return dict(over=over, OUT=sorted(k for k, v in L.items() if v == 'OUT'), EDGE=sorted(k for k, v in L.items() if v == 'EDGE'))

def sc(r): return (len(r['OUT']), len(r['EDGE'])) if 'OUT' in r else (999, 999)

def main(out='cloud_runs/C431_grab.json'):
    t0 = time.time(); S = dict(rounds=[]); prog = lambda: json.dump(S, open(out, 'w'), indent=1)
    with Pool(os.cpu_count()) as P:
        cur = {}; base = spin(cur); S['base'] = base; prog()
        for rnd in range(4):
            jobs = [dict(cur, **{k: v}) for k, vs in MOVES.items() for v in vs if cur.get(k, object()) != v]
            res = []
            for r in P.imap_unordered(spin, jobs):
                r['gain_OUT'] = sorted(set(base['OUT']) - set(r.get('OUT', []))); r['broke_OUT'] = sorted(set(r.get('OUT', [])) - set(base['OUT']))
                res.append(r); S['live'] = dict(round=rnd, done=len(res), of=len(jobs), t=round(time.time() - t0)); prog()
            res.sort(key=sc); good = [r for r in res if sc(r) < sc(base)]
            acc = dict(cur); best = base
            for r in good:   # greedy combination
                k = [x for x in r['over'] if r['over'][x] != cur.get(x, object())]
                trial = dict(acc, **{x: r['over'][x] for x in k}); tr = spin(trial)
                if sc(tr) < sc(best): acc, best = trial, tr
            S['rounds'].append(dict(round=rnd, start=cur, singles=res, accepted=acc, best=best, score=sc(best))); prog()
            if sc(best) >= sc(base): break
            cur, base = acc, best
    S['final'] = dict(over=cur, score=sc(base), OUT=base['OUT'], EDGE=base['EDGE'], seconds=round(time.time() - t0)); prog()

if __name__ == '__main__': main()
