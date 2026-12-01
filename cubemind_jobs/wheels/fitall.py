"""C191 fit them all (Danny 21:23: "go through the lenses and fit them all"). Every container at the centre of its window, all at once; then for each wall still not IN,
breathe the knobs that hold it (gaptable.KIND) with everything else held; repeat until nothing moves. Reports which walls the knobs close and which stay (real walls)."""
import json, os, sys, math
import lungs as LG, gaptable as GT
HERE = os.path.dirname(os.path.abspath(__file__))
def run(cand, rounds=3):
    LG.boxes_cache.update(LG.boxes(cand)); B = LG.boxes(cand)
    Lg = json.load(open(os.path.join(HERE, 'cloud_runs', f'C166_lungs_{cand}.json')))
    cont = {k: v for L_ in Lg['layers'].values() for k, v in L_['containers'].items()}; cont.update(Lg.get('joint', {}).get('containers', {}))
    state = {k: v['centre'] for k, v in cont.items() if v.get('centre') is not None and k not in ('xi_D', 'dark_proton')}
    C = json.load(open(os.path.join(HERE, 'cloud_runs', f'CONTAINERS_{cand}.json')))   # the container windows are the fits of record: their centres win over stale lungs centres
    for k, v in C.items():
        w = v.get('window')
        if v.get('status') == 'open' and w and k in B: state[k] = LG.mid(LG.is_lin(k, B[k]), w[0], w[1]) if not (not LG.is_lin(k, B[k]) and w[0] <= 0) else w[1]
    for k, v in LG.WH.CFG.get('knob_start', {}).items(): state.setdefault(k, v)
    state.update(LG.frozen(cand))   # C272: frozen knobs sit at their frozen value
    s0, L0 = LG.score(cand, {}); s, L = LG.score(cand, state); hist = [dict(step='rest', score=s0, not_in=sorted(k for k, x in L0.items() if x != 'IN')),
                                                                     dict(step='all centres', score=s, not_in=sorted(k for k, x in L.items() if x != 'IN'))]
    # C258 never backward: the start is the best of (all centres, rest, the last fitted state) - the ring-by-ring centres can trade the whole board for one ring
    pf = os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json')
    try: prev = json.load(open(pf)).get('state') or {}
    except Exception: prev = {}
    if prev:
        sp, Lp = LG.score(cand, prev); hist.append(dict(step='last fitted state', score=sp, not_in=sorted(k for k, x in Lp.items() if x != 'IN')))
        if sp < s: state, s, L = dict(prev), sp, Lp
    if s0 < s: state, s, L = {}, s0, L0
    hist.append(dict(step='start (best of the three)', score=s))
    for r in range(rounds):
        walls = [k for k, x in L.items() if x != 'IN']; knobs = sorted({kn for w in walls for kn in GT.kind_of(w)[1] if kn in B and kn not in LG.frozen(cand)} | ({'dark_mismatch'} if any(w.startswith('U57') for w in walls) else set()))
        if not knobs: break
        res, _, cen = LG.breathe_layer(cand, f'fit-all round {r + 1}', knobs, {k: v for k, v in state.items() if k not in knobs}, {k: cont[k] for k in knobs if k in cont}, max_beats=8)
        prev_state = dict(state); state.update(cen)
        s2, L2 = LG.score(cand, state); hist.append(dict(step=f'round {r + 1}', breathed=knobs, score=s2, not_in=sorted(k for k, x in L2.items() if x != 'IN'),
                                                         closed=sorted(k for k in walls if L2.get(k) == 'IN')))
        if s2 >= s: state = prev_state; break   # C199 (referee R6): a round that does not improve is undone, not kept
        L, s = L2, s2
    final = sorted(k for k, x in L.items() if x != 'IN')
    out = dict(candidate=cand, history=hist, final_not_in={k: L[k] for k in final}, kinds={k: GT.kind_of(k)[0] for k in final}, state={k: state[k] for k in sorted(state)})   # C199: the full state (master dials too), so every light can be re-derived from the file
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json'), 'w'), indent=1, default=float); return out
if __name__ == '__main__':
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']:
        o = run(c)
        for h in o['history']: print(c, h['step'], 'score', h['score'], 'not IN', len(h['not_in']), ('closed ' + str(h.get('closed'))) if h.get('closed') else '')
        print(c, 'STILL NOT IN:'); [print('   ', k, v, '|', o['kinds'][k][:80]) for k, v in o['final_not_in'].items()]
