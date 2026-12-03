"""C429 COND: fewest-knob conditional build on top of the derived record (PREREG_C429_COND)."""
import os, sys, json, itertools
os.environ.setdefault('WHEEL_NORECORD', '1'); os.environ.setdefault('LB_TRACK', f'_cond{os.getpid()}')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ufe_target as T1
T1.BASE.update(coupled_de=1.0, dd_beta=-0.2, dd_slope=1.5, sfermion_channel=1.0, p=0.57, baryo_mech='lepto')
KN = sorted(set(T1.FD.KNOB_ARGS) | {'knob_tauY', 'knob_eps_up', 'knob_eps_down', 'knob_q_up', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_MN2', 'knob_MN3', 'knob_w0', 'knob_wa'})
GRID = [s * v for v in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0) for s in (1, -1)]
def main(out):
    T = T1.outs(T1.spin({})); pr = lambda *a: print('[COND]', *a, flush=True); pr(f'record: {len(T)} OUT {sorted(T)}')
    single = []
    for k in KN:
        for v in GRID:
            L = T1.spin({k: v})
            if L is None: continue
            o = T1.outs(L)
            if T - o and not (o - T): single.append((k, v, frozenset(T - o)))
    pr(f'single knob moves that clear something cleanly: {len(single)}')
    cur = {}; curO = set(T)
    while True:
        best = None
        for k, v, _ in single:
            if k in cur: continue
            L = T1.spin(dict(cur, **{k: v}))
            if L is None: continue
            o = T1.outs(L)
            if o < curO and (best is None or len(o) < len(best[2])): best = (k, v, o)
        if not best: break
        cur[best[0]] = best[1]; pr(f'  + CHOICE {best[0]} = {best[1]} -> {len(best[2])} OUT (cleared {sorted(curO - best[2])})'); curO = best[2]
    # pairs of knobs for lights still OUT
    unitk = {}
    for k in KN:
        if k in cur: continue
        unitk.setdefault('all', []).append(k)
    tried = 0; improved = True
    while improved and tried < 4000:
        improved = False
        for a, b in itertools.combinations([k for k in KN if k not in cur], 2):
            for va in (0.1, 1.0, 10.0, -1.0):
                for vb in (0.1, 1.0, 10.0, -1.0):
                    tried += 1
                    L = T1.spin(dict(cur, **{a: va, b: vb}))
                    if L is None: continue
                    o = T1.outs(L)
                    if o < curO:
                        cur.update({a: va, b: vb}); pr(f'  + CHOICE pair {a}={va}, {b}={vb} -> {len(o)} OUT (cleared {sorted(curO - o)})'); curO = o; improved = True; break
                if improved: break
            if improved or tried >= 4000: break
    json.dump(dict(record_OUT=sorted(T), choices=cur, cond_OUT=sorted(curO)), open(out, 'w'), indent=1)
    pr(f'CONDJSON record {len(T)} OUT -> conditional {len(curO)} OUT with {len(cur)} choices {cur}; left: {sorted(curO)}')
if __name__ == '__main__': main(sys.argv[1])
