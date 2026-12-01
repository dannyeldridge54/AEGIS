"""C185 metronome (Danny: every new layer flips the ones underneath, like a wave or a metronome). After the outward breath, swing inward (outer ring -> inner)
then outward, re-breathing each ring with every other ring held where it settled. Reports which windows moved on each swing and the swing amplitude
(does it die down or keep ticking?)."""
import json, math, os, sys, time
import lungs as LG
cand = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(f'{HERE}/cloud_runs/C166_lungs_{cand}.json')); LG.boxes_cache.update(LG.boxes(cand))
rings = [(n, [k for k in L['containers'] if k not in ('xi_D', 'dark_proton')]) for n, L in R['layers'].items()]
allc = {k: v for L in R['layers'].values() for k, v in L['containers'].items()}
cen = {k: v['centre'] for k, v in allc.items() if v.get('centre') is not None}
def amp(a, b, k):
    B = LG.boxes_cache.get(k)
    if B and not LG.is_lin(k, B) and min(list(a)+list(b)) > 0: return max(abs(math.log(x/y)) for x, y in zip(a, b))
    return max(abs(x-y)/max(abs(x), abs(y), 1e-12) for x, y in zip(a, b))
swings = []; t0 = time.time(); _, Lprev = LG.score(cand, cen)   # C232: lights before the first swing
order_in = list(reversed(rings)); order_out = rings
for sw in range(4):   # C185 metronome: up to two full in-out swings
    seq = order_in if sw % 2 == 0 else order_out; moved = {}; A = 0.0
    for name, mem in seq:
        if not mem: continue
        held = {k: v for k, v in cen.items() if k not in mem}
        res, _, c = LG.breathe_layer(cand, f'metronome {sw+1} {name}', mem, held, allc, max_beats=6)
        for k, v in res.items():
            a = amp(v['window'], allc[k]['window'], k)
            if LG.moved(v['window'], allc[k]['window'], k): moved[k] = (name, [round(x, 5) for x in allc[k]['window']], [round(x, 5) for x in v['window']])
            A = max(A, a); allc[k] = v
            if v.get('centre') is not None: cen[k] = v['centre']
    _, Lnow = LG.score(cand, cen); plateau = bool(moved) and Lnow == Lprev; Lprev = Lnow   # C232: windows moved but no light changed = plateau wander
    swings.append(dict(swing=sw+1, direction='in (outer->inner)' if sw % 2 == 0 else 'out (inner->outer)', moved=moved, amplitude=A, plateau=plateau))
    print(f"swing {sw+1} {swings[-1]['direction']}: moved {len(moved)} amplitude {A:.4f}  ({time.time()-t0:.0f}s)", list(moved)[:8], ('-> plateau wander (no light changed): settled' if plateau else ''), flush=True)
    if not moved or plateau: break
json.dump(dict(cand=cand, rings=[n for n, _ in rings], swings=swings), open(f'{HERE}/cloud_runs/C185_metronome_{cand}.json', 'w'), indent=1, default=str)
