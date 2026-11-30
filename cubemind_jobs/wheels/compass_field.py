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
def _lin(k): lo, hi = BOX[k]; return not (lo > 0 and hi/lo > 20)
def _mid(k, a, b): return (a + b)/2 if _lin(k) or a <= 0 or b <= 0 else math.sqrt(a*b)
def squeeze(cand, state, k, prev, best, Lb, tol=0.01):
    """C165 SQUEEZE (Danny: trap the light between mirrors and push them in): start from last pass's walls, check each wall still holds,
    open the mirror outward until it is caught again if it moved, then halve the gap inside <-> outside until it is pinned to tol. ~15 spins instead of ~100."""
    lo_b, hi_b = BOX[k]; out = {}
    for side, edge, sgn in (('low', prev['band'][0], -1), ('high', prev['band'][1], +1)):
        if (side == 'low' and edge <= lo_b*(1 + 1e-9)) or (side == 'high' and edge >= hi_b*(1 - 1e-9)):
            s, L = score_at(cand, dict(state, **{k: lo_b if side == 'low' else hi_b}))
            if s == best: out[side] = (lo_b if side == 'low' else hi_b, ['box edge']); continue
            edge = state[k]   # a wall appeared where the box edge was: squeeze in from the centre
        s, L = score_at(cand, dict(state, **{k: edge}))
        if s != best: inside = state[k]; outside = edge   # the wall moved inward: it sits between the centre and the old edge
        else:
            inside = edge; step = (hi_b - lo_b)*0.05 if _lin(k) else 1.25
            while True:   # open the mirror outward until the light is caught
                nxt = inside + sgn*step if _lin(k) else (inside*step if sgn > 0 else inside/step)
                nxt = min(max(nxt, lo_b), hi_b); s, L = score_at(cand, dict(state, **{k: nxt}))
                if s != best: outside = nxt; break
                if nxt in (lo_b, hi_b): outside = None; inside = nxt; break
                inside = nxt; step = step*2 if _lin(k) else step**2
            if outside is None: out[side] = (inside, ['box edge']); continue
        Lo = None
        while (abs(outside - inside) > tol*(hi_b - lo_b)) if _lin(k) else (max(outside, inside)/min(outside, inside) > 1 + tol):
            m = _mid(k, inside, outside); s, L = score_at(cand, dict(state, **{k: m}))
            if s == best: inside = m
            else: outside, Lo = m, L
        if Lo is None: _, Lo = score_at(cand, dict(state, **{k: outside}))
        out[side] = (inside, [x for x in Lo if S.SC[Lo[x]] > S.SC[Lb.get(x, 'IN')]][:3] or ['box edge'])
    return dict(band=(out['low'][0], out['high'][0]), low=out['low'][1], high=out['high'][1])
def score_at(cand, over):
    try: L, *_ = S.spin(cand, over=dict(over))   # C165: the light spin path (same lights as spin_field, no config rewrite)
    except Exception as e: L = {'CRASH:' + type(e).__name__: 'OUT'}      # C146: a pulse that breaks a wheel is a wall, not the end of the breath
    return (S.score(L) if not any(k.startswith('CRASH') for k in L) else 10**6), L
def run(cand, cycles=6):
    walls_prev = {}; G0 = FD.wire(cand)[0]
    M = WH.CFG['candidates'][cand]['field']['master']; keys = [k for k in BOX if M.get(k) is not None]
    state = {k: M[k] for k in keys}; hist = []; s0, L0 = score_at(cand, state)
    print(f'start: score {s0}  {WH._count(L0)}')
    for c in range(cycles):
        order = keys[c % len(keys):] + keys[:c % len(keys)]; moved = []; walls = {}
        PREV = {}
        try: PREV = json.load(open(os.path.join(HERE, 'cloud_runs', f'C139_compass_{cand}.json')))['history'][-1]['walls'] if c == 0 else walls_prev
        except Exception: PREV = {}
        for k in order:
            if k in PREV and PREV[k]['band'][0] <= state[k] <= PREV[k]['band'][1]:   # C165: squeeze from the last walls
                import squeeze as Q
                ST = Q.load(); key = f'compass|{cand}|{k}'; lz = [x for x in PREV[k]['low'] + PREV[k]['high'] if ':' in x]
                sg = Q.sig(G0, lz or ['U4:n_s'], k + repr(sorted((kk, round(vv, 9)) for kk, vv in state.items() if kk != k))); st = ST.get(key, {})
                if st.get('sig') == sg and st.get('stable', 0) >= 2: walls[k] = dict(PREV[k], skipped='holds still'); continue
                s_c, L_c = score_at(cand, state); walls[k] = squeeze(cand, state, k, PREV[k], s_c, L_c)
                same = all(abs(a - b) <= 0.02*max(abs(b), 1e-12) for a, b in zip(walls[k]['band'], PREV[k]['band']))
                ST[key] = dict(sig=sg, stable=(st.get('stable', 0) + 1) if same else 0); Q.save(ST); continue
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
        walls_prev = walls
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
