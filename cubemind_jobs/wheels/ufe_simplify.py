"""C430 SIMPLIFY (PREREG_C430_SIMPLIFY): ladder, tuning pulls, block scoring, requirement field. Reporting only."""
import os, sys, math, json
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
MP = 2.435e18
BANDS = {'loop_R': (4.3e-4, 0.071), 'p': (0.63, 0.75), 'dd_beta': (-0.073, 0.073), 'lepto_phi0': (0.1, 1.0), 'lepto_tau_M': (5.0, 6.2), 'dD_p_set': (5.0, 30.0)}
BLOCKS = {'hypercharge': ('U53:sin2w', 'U56:alpha_MZ', 'U53:hypercharge_D7'), 'flavour': ('U42:',), 'baryogenesis': ('U36:',), 'dark radiation': ('U48:extra_radiation', 'U60:moduli_axionDR'),
          'dark energy': ('U58:', 'U59:', 'U62:', 'U63:'), 'dark pions': ('U83:pi0_BBN', 'U83:relic_pion'), 'S8': ('U48:lensing_S8_DES', 'U85:S8_coupled')}
LENS = ('U61:IGMF',); DATA = ('U44:', 'S8')
def block(k):
    for b, ps in BLOCKS.items():
        if any(k.startswith(p) for p in ps): return b
    return k
def requirement(b):
    if any(b.startswith(p) for p in LENS): return 'LENS'
    if b == 'S8' or any(b.startswith(p) for p in DATA if p != 'S8'): return 'DATA-TENSION'
    return 'REQUIRED'
def ladder(d):
    V = d['Vol']; S = {'M_s': d.get('M_s_in'), 'm32': d.get('m32'), 'm_Phi': d['m32']/math.sqrt(V), 'M1 (E3)': d.get('lepto_M1'), 'T_rh': d.get('T_rh'), 'T_d': d.get('T_d_moduli'),
                       'm_soft': d['m32']*V**(-d.get('seq_power', 0.75)), 'H_inf': d.get('H_INF'), 'H ceiling': d['m32']**1.5/MP**0.5}
    out = {}
    for k, s in S.items():
        if not s or s != s: continue
        n = round(2*math.log(MP/s)/math.log(V)); c = s/(MP*V**(-n/2)); out[k] = dict(value=s, rung=n, coeff=round(c, 3), on_ladder=0.05 <= c <= 1)
    return out
def pulls(ov):
    out = {}
    for k, (lo, hi) in BANDS.items():
        if k not in ov: continue
        x = ov[k]
        if k == 'dd_beta': out[k] = dict(value=x, band=(lo, hi), pull=round(max(0.0, math.log10(abs(x)/hi)), 2) if abs(x) > hi else 0.0); continue
        out[k] = dict(value=x, band=(lo, hi), pull=round(0.0 if lo <= x <= hi else (math.log10(lo/x) if x < lo else math.log10(x/hi)), 2))
    if 'beta_vol' in ov: out['beta_vol'] = dict(value=ov['beta_vol'], band=None, pull='no derived band')
    return out
def d_SIMPLIFY(ctx):
    os.environ.setdefault('WHEEL_NORECORD', '1')
    import ufe_engine as UE, field as FD, ufe_tiers as T
    cwd = os.getcwd(); os.chdir(UE.ROOT); res = {}
    try:
        for name, ov in T.TIERS.items():
            g, d, *_ = FD.wire(UE.LEAD_CAND, over=ov); L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=ov)['L']
            outs = sorted(k for k, v in L.items() if v == 'OUT'); bl = sorted({block(k) for k in outs})
            res[name] = dict(OUT=len(outs), OUT_blocks=len(bl), REQUIRED_blocks=[b for b in bl if requirement(b) == 'REQUIRED'],
                             LENS=[b for b in bl if requirement(b) == 'LENS'], DATA=[b for b in bl if requirement(b) == 'DATA-TENSION'])
            if name == 'DERIVED': res['ladder'] = ladder({**d})
        res['tuning_pulls'] = pulls(T.TIERS['CONDITIONAL'])
    finally: os.chdir(cwd)
    note = '; '.join(f"{k}: {v['OUT']} OUT -> {v['OUT_blocks']} blocks -> {len(v['REQUIRED_blocks'])} required" for k, v in res.items() if k in T.TIERS)
    return dict(status='ESTIMATE', values=res, note=note)
STAGES = [('SIMPLIFY', 'simplified readout: ladder, tuning pulls, blocks, requirement (P1/P4/P5/P10)', d_SIMPLIFY)]
if __name__ == '__main__':
    r = d_SIMPLIFY({}); print(r['note']); v = r['values']
    for k in ('DERIVED', 'RAILS', 'NATURAL', 'CONDITIONAL'): print(k, 'required:', v[k]['REQUIRED_blocks'], '| lens:', v[k]['LENS'], '| data:', v[k]['DATA'])
    print('ladder:'); [print(f'  {k:10s} {x["value"]:.2e} rung {x["rung"]} c {x["coeff"]} {"on" if x["on_ladder"] else "OFF"}') for k, x in v['ladder'].items()]
    print('tuning pulls (dex outside band):', {k: x['pull'] for k, x in v['tuning_pulls'].items()})
    json.dump(v, open(os.path.join(WH, 'cloud_runs', 'C429', 'SIMPLIFY.json'), 'w'), indent=1, default=str)
