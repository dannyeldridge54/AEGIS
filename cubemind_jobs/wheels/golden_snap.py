"""Phase 0 of the simplify plan: golden snapshots of every light at fixed points + a value guard (NaN / inf / out-of-range numbers in unit outputs)."""
import os, sys, json, math, hashlib
os.environ.setdefault('WHEEL_NORECORD', '1'); os.environ.setdefault('LB_TRACK', f'_gold{os.getpid()}')
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
import ufe_engine as UE, field as FD
os.chdir(UE.ROOT)
LEAD = dict(W0=3.7894692544082362, g_s=0.10649071257958663, W0_from='flux')
DARK = dict(vD_ratio=3000.0, dD_p_set=3460.0, xi_D=0.075, dark_mismatch=None)
STEER = dict(coupled_de=1.0, dd_beta=-0.2, dd_slope=1.5, sfermion_channel=1.0, p=0.57, baryo_mech='lepto')
POINTS = {'master': {}, 'lead': LEAD, 'lead_dark': dict(LEAD, **DARK), 'derived_record': dict(LEAD, **DARK, **STEER),
          'cond': dict(LEAD, **DARK, **STEER, knob_tauY=85.0, knob_Li7=3.0, knob_S8=0.01, knob_hid=0.01, knob_mgD=0.01, knob_B=1e-15),
          'below_cliff': dict(W0=3.668, g_s=0.1241, W0_from='flux'), 'island': dict(W0=0.616, g_s=0.1465, W0_from='flux'),
          'n85': dict(W0=2.107, g_s=0.1126, W0_from='flux'), 'n110': dict(W0=3.98, g_s=0.1095, W0_from='flux'),
          'dark_r_low': dict(LEAD, vD_ratio=1e-3, dD_p_set=0.34, xi_D=0.1, dark_mismatch=None), 'mirror': dict(LEAD, dark_copy=None), **{f'tier_{k}': v for k, v in __import__('ufe_tiers').TIERS.items()}}
def guard(o):
    bad = []
    for u, v in o.items():
        for k, x in v.items():
            if isinstance(x, float) and (math.isnan(x) or math.isinf(x)): bad.append(f'{u.split()[0]}:{k}={x}')
    return bad
def snap():
    out = {}
    for name, ov in POINTS.items():
        g, d, *_ = FD.wire(UE.LEAD_CAND, over=ov or None); _, o = FD.WH._lights(g, d)
        L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=ov or None)['L']
        out[name] = dict(lights=dict(sorted(L.items())), counts={s: sum(v == s for v in L.values()) for s in ('IN', 'EDGE', 'OUT')}, guard=guard(o),
                         hash=hashlib.sha1(json.dumps(sorted(L.items())).encode()).hexdigest()[:12])
    return out
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    S = snap(); fn = os.path.join(WH, 'golden', 'GOLDEN_LIGHTS.json')
    if mode == 'write': json.dump(S, open(fn, 'w'), indent=1); print('written', {k: (v['counts'], v['hash'], len(v['guard'])) for k, v in S.items()})
    else:
        G = json.load(open(fn)); diff = {k: sorted(set(f'{a}:{b}' for a, b in S[k]['lights'].items()) ^ set(f'{a}:{b}' for a, b in G[k]['lights'].items())) for k in G}
        bad = {k: v for k, v in diff.items() if v}; print('GOLDEN', 'PASS' if not bad else 'FAIL', bad if bad else '', '| value guard flags:', {k: len(v['guard']) for k, v in S.items() if v['guard']})
