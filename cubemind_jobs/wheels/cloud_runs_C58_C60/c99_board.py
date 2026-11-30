"""C92: each stage-4 + Higgs-curve candidate on the live board. Candidate dials: chi -> 2(h21 - h11) (LVS xi > 0 convention; NOTE the C56 467f value +24
had h11 > h21), fold room, h21-, M_PS = top of its derived window (best case for monopoles), PS breaking available, hypercharge massless (PS),
library survivor. Everything else at the board's rest values. Reports light counts and every non-IN light."""
import contextlib, io, json, os, sys, math
HERE = '/home/claude/wheels'; os.environ['LB_MEM'] = '/tmp/claude-0/-home-claude/9a136476-2aef-52b8-a03c-c23a98d3f716/scratchpad/lb99.sqlite'
g = {'__file__': os.path.join(HERE, 'live_board.py'), '__name__': 'lb'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'live_board.py')).read(), g)
B = g['B']; NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}; D0 = {k: v[0] for k, v in g['DIALS'].items()}
C = json.load(open(f'{HERE}/cloud_runs/C92_scalar_fit.json')); T = {}
AX = {(a['hash'], a['O7']): a for a in json.load(open(f'{HERE}/cloud_runs/C93_axes.json'))}
import glob
for f in glob.glob(f'{HERE}/cloud_runs/C90tri_[01].json'):
    for r in json.load(open(f)): T[(r['hash'], r['O7'])] = r
S3 = {(r['hash'], r['O7']): r for f in glob.glob(f'{HERE}/cloud_runs/C90s3_*.json') for r in json.load(open(f))}
out = []
def spin(d):
    B.set(**d); o = B.spin()['outputs']
    return {f'{n.split()[0]}:{k[6:]}': NAME[x] for n, dd in o.items() for k, x in dd.items() if k.startswith('light_')}
base = spin(D0); print('board at rest:', {k: sum(v == k for v in base.values()) for k in ('IN', 'EDGE', 'OUT')})
for c in C:
    t = T[(c['hash'], c['O7'])]; s3 = S3[(c['hash'], c['O7'])]; h11, h21 = t['hodge']
    d = dict(D0, chi=2*(h21 - h11), fold_room_whitney=c['room'], fold_h21m=s3['h21_minus'], ps_vectorlike=1.0, Y_massless_clean=1.0,
             lib_stage4_survivors=1.0, fold_tadpole=c['room'] - c['budget'], lib_pairs_closed=D0['lib_pairs_screened'])
    if c.get('M_PS_window'): d['M_PS'] = c['M_PS_window'][1]
    ax = AX[(c['hash'], c['O7'])]
    d.update(ps_baryon_protected=float(ax['u1B_massive']), ps_coupling_match=float(bool(c.get('M_PS_window'))), higgs_genus=ax['higgs_genus'],
             higgs_parity=ax['higgs_parity'], hidden_clean_n=ax['hidden_clean'], kin_mix_tree_zero=float(ax['kin_mix_tree_zero']), fS_fold_over_v6=(-1.0 if c['hash'] == 'w1-3-6-13-22d45' else D0['fS_fold_over_v6']), **({'hidden_tau_max': 0.50, 'thread_on_visible': 1.0, 'dark_slot_decoupled': 0.0, 'dark_slot_portal': 2.0, 'm_dark_glueball': 9.6e12, 'yukawa_points': 2.0, 'MR_mechanism': 1.0, 'dark_abund_lo': 43.0, 'dark_abund_hi': 2.2e4, 'vol_balance_max': 0.415} if c['hash'] == 'w1-3-6-13-22d45' else {}))
    d['Vol'] = D0['Vol']*d['chi']/D0['chi']
    d['Omega_mono_in'] = 2.74e8*(4*math.pi*d['M_PS']/math.sqrt(0.5))*104*(d['M_PS']/2.435e18)**3   # C70: n_s pins C = chi/(4(2pi)^3 Vol); hold C fixed -> Vol scales with chi
    try: L = spin(d)
    except Exception as ex: print(c['hash'], 'board error', repr(ex)[:80]); continue
    cnt = {k: sum(v == k for v in L.values()) for k in ('IN', 'EDGE', 'OUT')}
    o = dict(BR_KL=B.spin()['outputs'].get('U32 fold observables vs data', {}).get('BR_KL_mue'), hash=c['hash'], O7=c['O7'], hodge=[h11, h21], chi_board=d['chi'], Vol=d['Vol'], M_PS=d['M_PS'] if c.get('M_PS_window') else None, counts=cnt,
             not_IN={k: v for k, v in L.items() if v != 'IN'}, hidden_clean=[(h['D'], h['N_max']) for h in c['hidden_clean']], PS_coupling_match=bool(c.get('M_PS_window')), D3_left=c['room'] - c['budget'])
    out.append(o); print(json.dumps(o, default=str))
B.set(**D0); json.dump(out, open(f'{HERE}/cloud_runs/C99_board.json', 'w'), indent=1, default=str)
