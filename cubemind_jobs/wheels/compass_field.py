"""C139 the whole field breathed by the compass until it stops moving (Danny: keep breathing it in and out like the compassing motion itself).
Each cycle: the compass picks the dial order (rotated each cycle); each master dial breathes out over its range (scanner.sweep_out grid, fractured at the edges)
and comes back in to the point of its best band closest to where it was (smallest move). Walls recorded. Stop when a full cycle moves no dial and the score holds.
python compass_field.py [candidate] [cycles]  -> cloud_runs/C139_compass_<cand>.json"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scanner as S, field as FD, wheel as WH
BOX = dict(r=(1e-7, 1e-3), W0=(0.1, 300), g_s=(0.05, 0.6), T_rh=(1e5, 1e12), p=(0.5, 2.0), mu_ratio=(0.3, 3), xi_D=(1e-3, 0.5), dD_p=(1e-2, 1e10),
           dD_e=(0.1, 1e4), dD_a=(0.01, 1e3), lamHD=(1e-9, 1e-2), thread_amp=(1e-6, 0.19), vD_ratio=(1.0, 1e6), dark_mismatch=(1e-14, 1.0), theta2_D=(1e-25, 1e-3), tanb_in=(1.5, 50))
def grid(k, n=25):
    lo, hi = BOX[k]; return [lo*(hi/lo)**(i/(n - 1)) for i in range(n)] if lo > 0 and hi/lo > 20 else [lo + (hi - lo)*i/(n - 1) for i in range(n)]
def score_at(cand, over):
    C = WH.CFG['candidates'][cand]['field']; keep = dict(C['master']); C['master'].update(over)
    try: L = FD.spin_field(cand, quiet=True)['L']
    except Exception as e: L = {'CRASH:' + type(e).__name__: 'OUT'}      # C146: a pulse that breaks a wheel is a wall, not the end of the breath
    finally: C['master'].clear(); C['master'].update(keep)
    return (S.score(L) if not any(k.startswith('CRASH') for k in L) else 10**6), L
def run(cand, cycles=6):
    M = WH.CFG['candidates'][cand]['field']['master']; keys = [k for k in BOX if M.get(k) is not None]
    state = {k: M[k] for k in keys}; hist = []; s0, L0 = score_at(cand, state)
    print(f'start: score {s0}  {WH._count(L0)}')
    for c in range(cycles):
        order = keys[c % len(keys):] + keys[:c % len(keys)]; moved = []; walls = {}
        for k in order:
            pts = []
            for v in grid(k):
                s, L = score_at(cand, dict(state, **{k: v})); pts.append((v, s, L))
            # fracture at every edge where the score changes
            for _ in range(4):
                new = []
                for (a, sa, _), (b, sb, _) in zip(pts, pts[1:]):
                    if sa != sb: m = math.sqrt(a*b) if a > 0 else (a + b)/2; new.append(m)
                for v in new:
                    s, L = score_at(cand, dict(state, **{k: v})); pts.append((v, s, L))
                pts.sort(key=lambda t: t[0])
            best = min(s for _, s, _ in pts); band = [v for v, s, _ in pts if s == best]
            cur = state[k]; target = min(band, key=lambda v: abs(math.log(v/cur)) if v > 0 and cur > 0 else abs(v - cur))
            lo, hi = min(band), max(band); i_lo = [v for v, _, _ in pts].index(lo); i_hi = [v for v, _, _ in pts].index(hi)
            Lb = next(L for v, s, L in pts if v == target)
            wl = [x for x in pts[i_lo - 1][2] if S.SC[pts[i_lo - 1][2][x]] > S.SC[Lb.get(x, 'IN')]] if i_lo > 0 else ['box edge']
            wh = [x for x in pts[i_hi + 1][2] if S.SC[pts[i_hi + 1][2][x]] > S.SC[Lb.get(x, 'IN')]] if i_hi + 1 < len(pts) else ['box edge']
            walls[k] = dict(band=(lo, hi), low=wl[:3], high=wh[:3])
            if not (lo <= cur <= hi): state[k] = target; moved.append((k, cur, target))
        s, L = score_at(cand, state); hist.append(dict(cycle=c + 1, order=order, moved=moved, score=s, counts=WH._count(L), walls=walls))
        print(f"cycle {c + 1} (compass starts at {order[0]}): score {s} {WH._count(L)}  moved {[(k, f'{a:.3g}->{b:.3g}') for k, a, b in moved]}")
        if not moved and c > 0: break
    print('SETTLED STATE:', {k: f'{v:.3g}' for k, v in state.items()})
    print('BANDS (what the data allows each dial; walls that hold it):')
    for k, w in hist[-1]['walls'].items(): print(f"  {k:10s} {w['band'][0]:.3g} .. {w['band'][1]:.3g}   low wall {w['low']}   high wall {w['high']}")
    json.dump(dict(state=state, history=hist), open(os.path.join(HERE, 'cloud_runs', f'C139_compass_{cand}.json'), 'w'), indent=1, default=float)
    return state, hist
if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror', int(sys.argv[2]) if len(sys.argv) > 2 else 6)
