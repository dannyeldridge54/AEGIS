"""C192b trickle-down (Danny 21:28: "sit in there and test it and see how it trickles down"): set r from the ladder (p_D = 1 and 3/2) and follow every number that moves,
ring by ring from the Big Bang outward, against the current field (p_D = 3/4). Exploratory read-out of the locked C192 settings."""
import json, os, sys, math
import field as FD, wheel as WH, breaks as BK
HERE = os.path.dirname(os.path.abspath(__file__))
def outputs(cand, over):
    g, d, der, *_ = FD.wire(cand, over=over); L, o = WH._lights(g, d); return d, der, L, o
def run(cand):
    st = json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json')))['state']; st = {k: v for k, v in st.items() if k != 'dark_mismatch'}
    g, d, der, *_ = FD.wire(cand); r0 = d['m32']*d['Vol']**(-d['seq_power'])/246.0
    base = outputs(cand, dict(st, dark_mismatch=1.0)); T = dict(WH.CFG['epoch_T_GeV']); T.update(BK.unit_T(cand)); res = {}
    for p in (1.0, 1.5):
        r = d['m32']*d['Vol']**(-p)/246.0; new = outputs(cand, dict(st, dark_mismatch=(r/r0)**2))
        bb, nb = BK.breaks(base[0], base[1]), BK.breaks(new[0], new[1])
        moved_breaks = {k: (bb.get(k), nb.get(k)) for k in set(bb) | set(nb) if bb.get(k) != nb.get(k)}
        rows = []
        for u, vals in new[3].items():
            o0 = base[3].get(u, {})
            for k, v in (vals or {}).items():
                try: a, b = float(o0.get(k)), float(v)
                except Exception: continue
                if k.startswith('light_') or not (math.isfinite(a) and math.isfinite(b)): continue
                if abs(b - a) > 1e-6*max(abs(a), abs(b), 1e-30): rows.append((T.get(u, 0.0), u, k, a, b))
        rows.sort(key=lambda x: -x[0])
        lights = {k: (base[2].get(k), new[2].get(k)) for k in set(base[2]) | set(new[2]) if base[2].get(k) != new[2].get(k)}
        res[p] = dict(r=r, breaks=moved_breaks, moved=[dict(T=t, unit=u, value=k, was=a, now=b) for t, u, k, a, b in rows], lights=lights)
    return res
if __name__ == '__main__':
    out = {}
    for c in sys.argv[1:] or ['quiver_mirror']:
        out[c] = run(c)
        for p, r in out[c].items():
            print(f"\n== {c}  p_D {p}  r {r['r']:.3g}")
            print(' breaks that moved (GeV):', {k: ('%.3g' % a if a else a, '%.3g' % b if b else b) for k, (a, b) in r['breaks'].items()})
            print(' lights that changed:', r['lights'])
            for x in r['moved']: print(f"   T~{x['T']:.0e}  {x['unit']:5s} {x['value'][:28]:28s} {x['was']:.4g} -> {x['now']:.4g}")
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C192b_trickle.json'), 'w'), indent=1, default=float)
