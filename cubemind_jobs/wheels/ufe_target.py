"""C429 TARGET: steer toward every OUT light at once (PREREG_C429_TARGET). Rails / dials / knobs kept apart."""
import os, sys, json, math, itertools
os.environ.setdefault('WHEEL_NORECORD', '1'); os.environ.setdefault('LB_TRACK', f'_target{os.getpid()}')
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
import ufe_engine as UE, field as FD
os.chdir(UE.ROOT)
BASE = dict(W0=3.7894692544082362, g_s=0.10649071257958663, W0_from='flux', vD_ratio=3000.0, dD_p_set=3460.0, xi_D=0.075, dark_mismatch=None)
GROUP = {'flavour': ('U42:', 'U40:'), 'dark energy': ('U62:', 'U58:', 'U59:', 'U63:'), 'hypercharge': ('U53:', 'U56:alpha_MZ'),
         'moduli radiation': ('U60:', 'U48:extra_radiation'), 'baryogenesis': ('U36:',)}
def cause(k):
    for g, ps in GROUP.items():
        if any(k.startswith(p) for p in ps): return g
    return 'single'
RAILS = {'winding_running': [0.0, 1.0], 'fermion_model': [1.0, 2.0, 3.0, 4.0, 5.0], 'lepton_circulant': [0.0, 1.0], 'ckm12_gst': [0.0, 1.0], 'flavour_vev': [0.0, 1.0],
         'dark_photon_plasma': [0.0, 1.0], 'hid_balance': [0.0, 1.0], 'mu_tau_mirror': [0.0, 1.0], 'nH_quiver': [0.0, 1.0], 'sfermion_channel': [0.0, 1.0],
         'loop_selfconsistent': [0.0, 1.0], 'AD_flat_n': [4.0, 5.0, 6.0, 7.0, 8.0], 'dark_seed_3vol': [0.0, 1.0], 'inflation': ['serapis', 'blowup', 'loopblowup', 'fibre'], 'mu_sign': [-1.0, 1.0]}
DIALS = {'p': [0.5, 0.6, 0.7, 0.8, 0.9, 1.0], 'mu_ratio': None, 'eps_D': None, 'lamHD': None, 'theta2_D': None, 'dD_nu': None, 'thread_amp': None, 'kappa_decay': None,
         'nu1_cubic_Ms': None, 'eps_centre': [-0.5, -0.2, 0.2, 0.5], 'beta_dtheta': [-0.3, -0.1, 0.1, 0.3], 'loop_lambda': [0.1, 0.3, 1.0, 3.0], 'loop_a': [0.1, 0.3, 1.0, 3.0]}
KNOBS = FD.KNOB_ARGS
def master0(): return __import__('json').load(open(os.path.join(WH, 'wheel_config.json')))['candidates'][UE.LEAD_CAND]['field']['master']
def spin(extra):
    try: return FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(BASE, **extra))['L']
    except Exception as e: return None
def outs(L): return {k for k, v in L.items() if v == 'OUT'}
def main(outfn):
    M = master0(); L0 = spin({}); T = outs(L0); log = []
    pr = lambda *a: (print('[TARGET]', *a, flush=True), log.append(' '.join(str(x) for x in a)))
    pr(f'base: {len(T)} OUT; by cause', {g: sorted(k for k in T if cause(k) == g) for g in sorted({cause(k) for k in T})})
    moves = []
    for k, opts in RAILS.items():
        for v in opts:
            if v == M.get(k): continue
            moves.append(('RAIL', k, v))
    for k, opts in DIALS.items():
        v0 = M.get(k)
        if opts is None: opts = [v0 * 10 ** e for e in (-2, -1, -0.5, 0.5, 1, 2)] if v0 else [1e-3, 1e-2, 0.1, 1.0]
        for v in opts:
            if v != v0: moves.append(('DIAL', k, v))
    res = []
    for cls, k, v in moves:
        L = spin({k: v})
        if L is None: continue
        o = outs(L); fixed = sorted(T - o); new = sorted(o - T)
        res.append(dict(cls=cls, key=k, val=v, fixed=fixed, new=new, net=len(fixed) - len(new)))
    good = sorted([r for r in res if r['fixed']], key=lambda r: (-r['net'], len(r['new'])))
    pr(f'single moves: {len(res)} spun; moves that turn a target IN:')
    for r in good[:25]: pr(f"  {r['cls']} {r['key']}={r['val']}: fixes {r['fixed']} | new OUT {r['new']}")
    # coordinate ascent: RAIL only, then RAIL + DIAL
    def ascend(classes):
        cur = {}; curO = set(T)
        while True:
            bestm = None
            for r in res:
                if r['cls'] not in classes or r['key'] in cur: continue
                L = spin(dict(cur, **{r['key']: r['val']}))
                if L is None: continue
                o = outs(L)
                if o < curO and (bestm is None or len(o) < len(bestm[1])): bestm = (r, o)
                elif len(o) < len(curO) and not (o - curO - set()) and (bestm is None or len(o) < len(bestm[1])): bestm = (r, o)
            if not bestm: break
            r, o = bestm; cur[r['key']] = r['val']; pr(f"  ascent {'+'.join(classes)}: {r['cls']} {r['key']}={r['val']} -> {len(o)} OUT (cleared {sorted(curO - o)})"); curO = o
        return cur, curO
    rail_set, rail_O = ascend(('RAIL',)); pr(f'after RAIL moves only: {len(rail_O)} OUT with {rail_set}')
    all_set, all_O = ascend(('RAIL', 'DIAL')); pr(f'after RAIL + DIAL moves: {len(all_O)} OUT with {all_set}')
    top = good[:10]; pairs = []
    for a, b in itertools.combinations(top, 2):
        if a['key'] == b['key']: continue
        L = spin({a['key']: a['val'], b['key']: b['val']})
        if L is None: continue
        o = outs(L); pairs.append((len(o), f"{a['key']}={a['val']} + {b['key']}={b['val']}", sorted(T - o), sorted(o - T)))
    pairs.sort(); pr('best pairs:', [p[:2] for p in pairs[:5]])
    # knob needs for what is still OUT
    knob = []
    for kn in KNOBS:
        for v in (-2.0, -1.0, -0.5, -0.1, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0):
            L = spin(dict(all_set, **{kn: v}))
            if L is None: continue
            o = outs(L); f = sorted(all_O - o)
            if f: knob.append(dict(knob=kn, val=v, fixes=f, new=sorted(o - all_O)))
    kb = {}
    for x in knob:
        for f in x['fixes']:
            if not x['new'] and f not in kb: kb[f] = (x['knob'], x['val'])
    rem = sorted(all_O)
    pr('still OUT after rails + dials, by cause:', {g: [k for k in rem if cause(k) == g] for g in sorted({cause(k) for k in rem})})
    pr('knob values that would clear them (KNOB = not derived):', {k: v for k, v in kb.items()})
    json.dump(dict(base_OUT=sorted(T), single=res, rail_moves=rail_set, rail_OUT=sorted(rail_O), all_moves=all_set, all_OUT=rem, pairs=pairs[:20], knob_needs=kb, log=log), open(outfn, 'w'), indent=1, default=str)
    pr(f'TARGETJSON base {len(T)} OUT -> rails {len(rail_O)} -> rails+dials {len(all_O)}; knob-clearable {len(kb)} of {len(rem)}')
if __name__ == '__main__': main(sys.argv[1])
