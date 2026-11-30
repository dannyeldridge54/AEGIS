"""Wheel tool: global homes for the C^3/Z_3 quiver (C109). A Z_3 point = a shrinkable P^2 divisor (D^3 = 9, c2.D = -6, chi(O_D) = 1) that the orientifold maps to
itself without fixing it (sigma(D) = D, D != O7), so D3-branes at its collapse see C^3/Z_3. Wanted: chi_eff = 2(h21 - h11) ~ 69 (n_s on the thread branch at Vol 5.9e4),
D3 room for the quiver (12 D7 + D3s). Runs over the ring cache (every fold / O7 the wheel has built)."""
import glob, pickle, json, sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); CR = os.path.join(HERE, 'cloud_runs')
from fold_wheel import FoldWheel
I = json.load(open(f'{CR}/c90_index.json'))
hod = {}
for f in glob.glob(f'{CR}/C90tri_[01].json') + glob.glob(f'{CR}/C84_triangle_[01].json'):
    for r in json.load(open(f)):
        if r.get('hodge'): hod[r['hash']] = r['hodge']
out = []
for p in sorted(glob.glob(f'{CR}/ring_cache/*.pkl')):
    try:
        c = pickle.load(open(p, 'rb')); st = c['state']; Ke, c2, lab, sig = st['Ke'], st['c2e'], st['lab'], st['sig']; o7 = st['o7']
    except Exception: continue
    h = c['hash']; hd = hod.get(h) or I.get(h, {}).get('hodge')
    NDP = int(os.environ.get('DPN', '0'))      # C121: dP_n point: D^3 = 9 - n, c2.D = 2n - 6 (chi(O_D) = (2 D^3 + c2.D)/12 = 1)
    P2 = [lab[x] for x in range(len(lab)) if lab[x][0] not in (0, o7) and sig[x] == x and abs(Ke[x, x, x] - (9 - NDP)) < 1e-9 and abs(c2[x] - (2*NDP - 6)) < 1e-9]
    if not P2: continue
    chi_eff = 2*(hd[1] - hd[0]) if hd else None
    out.append(dict(key=f"{h}:{c['O7']}", hodge=hd, chi_eff=chi_eff, P2=P2, room=c['room'], score=abs((chi_eff or 1e9) - 69)))
out.sort(key=lambda r: (r['room'] < 30, r['score']))
print('folds/O7 with an invariant, non-fixed P^2 (Z_3 point):', len(out))
for r in out[:15]: print(f"  {r['key']:24s} hodge {r['hodge']}  chi_eff {r['chi_eff']}  P2 {r['P2'][:3]}  room {r['room']}")
json.dump(out, open(f'{CR}/C110_embed.json' if not os.environ.get('DPN') else f"{CR}/C121_embed_dP{os.environ['DPN']}.json", 'w'), indent=1, default=str)
if os.environ.get('SHRINK'):
    import fold_board as FB
    top = ([r for r in out if r['chi_eff'] == 72 and r['room'] >= 150] if not os.environ.get('DPN') else [r for r in out if r['room'] >= 30])[:12]; res = []
    for r in top:
        h, O7 = r['key'].split(':'); c, W = FB.load(f'{CR}/ring_cache/{h}_{O7}.pkl')
        P = [W.lab.index(tuple(x)) for x in r['P2']][:1]
        rat = FB.maxratio(W, P, None, starts=6)
        res.append(dict(r, shrink_ratio=rat)); print(f"  {r['key']:24s} room {r['room']:5.0f}  Vol/tau_P2^1.5 max {rat:.3g}  -> {'shrinkable (LVS-like)' if rat > 1e3 else 'not clearly'}")
    json.dump(res, open(f'{CR}/C110_embed_shrink.json' if not os.environ.get('DPN') else f"{CR}/C121_shrink_dP{os.environ['DPN']}.json", 'w'), indent=1, default=str)
