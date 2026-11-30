"""The field mirror (Danny, 30 Nov): the program is laid out the way the field is.
  SOURCES   the geometry itself (fold or quiver + host): cycles, stacks, intersections, fluxes -> structural facts, computed, never typed in.
  MASTER    the few true choices (moduli and initial conditions): Vol or unification, W0, g_s, N_e, C_loop, theta_a, soft sign ...
  STRINGS   every other number flows from those along a coupling: Vol -> M_s; W0, Vol, g_s -> m32; m32, Vol, p -> soft masses; couplings -> running -> M_PS;
            M_PS -> monopole relic; inflation branch -> H_inf, r; geometry -> chi_eff, room, D3 budget ... (one thread per quantity, no duplicates).
  LENSES    the places where the field meets observation: each board unit is a lens (collider, flavour, CMB, BBN, galaxies, lab) reading the strings.
  COLLECTION all lenses at once: light counts, numeric pulls, and the honesty ledger (free master parameters vs data anchors).
    python field.py <candidate>      spin the whole field at once from its sources and master state
Every candidate in wheel_config.json gains 'master' (true choices) and 'source' (how its geometry facts are computed)."""
import json, os, sys, math, glob, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); CR = os.path.join(HERE, 'cloud_runs')
import wheel as WH
MP = 2.435e18

# ---------------- sources: geometry facts computed from the geometry ----------------
def source_quiver(spec):
    import quiver as Q
    assert Q.validate()['PASS'], 'quiver control failed'
    host = spec.get('host'); out = dict(visible_local=1.0, quiver_singlets=1.0, higgs_genus=1.0, higgs_parity=1.0, yukawa_points=2.0,
                                        ps_vectorlike=1.0, Y_massless_clean=1.0, ps_baryon_protected=1.0, fS_fold_over_v6=-1.0, thread_on_visible=0.0)
    if host:
        h, O7 = host.split(':'); c = pickle.load(open(f'{CR}/ring_cache/{h}_{O7}.pkl', 'rb')); st = c['state']
        hod = None
        for f in glob.glob(f'{CR}/C84_triangle_[01].json') + glob.glob(f'{CR}/C90tri_[01].json'):
            for r in json.load(open(f)):
                if r.get('hash') == h and r.get('hodge'): hod = r['hodge']
        if hod is None: hod = json.load(open(f'{CR}/c90_index.json')).get(h, {}).get('hodge')
        out.update(chi_geom=2.0*(hod[1] - hod[0]), fold_room_whitney=c['room'], fold_h21m=st['bulk']/0.39 - 1, bulk_min=st['bulk'])
    return out
def source_fold(spec):
    h, O7 = spec['fold'].split(':'); c = pickle.load(open(f'{CR}/ring_cache/{h}_{O7}.pkl', 'rb')); st = c['state']
    return dict(fold_room_whitney=c['room'], fold_h21m=st['bulk']/0.39 - 1, bulk_min=st['bulk'], **spec.get('facts', {}))

# ---------------- strings: one thread per quantity ----------------
def running_unify():
    """quiver: g4 = gL = gR at M_s (all D3 factors share the dilaton) -> (M_s, M_PS, alpha^-1) from the C69 running."""
    from scipy.optimize import brentq
    src = open(os.path.join(CR, 'c69_ps_axes.py')).read(); g = {}; exec(src[:src.index('f = lambda lm')], g); best = None
    for lMs in [x/40 for x in range(600, 760)]:
        g['M_s'] = 10**lMs; f = lambda lm: g['at_Ms'](10**lm)['aL'] - g['at_Ms'](10**lm)['aR']
        grid = [(lm, f(lm)) for lm in [x/10 for x in range(40, int(lMs*10))]]
        for (a, fa), (b, fb) in zip(grid, grid[1:]):
            if fa*fb < 0:
                lm = brentq(f, a, b); r = g['at_Ms'](10**lm); d = abs(r['a4'] - r['aL'])
                if best is None or d < best[0]: best = (d, 10**lMs, 10**lm, (r['a4'] + r['aL'] + r['aR'])/3)
    return dict(M_s=best[1], M_PS=best[2], alpha_inv=best[3], unif_resid=best[0])
def strings(master, src, branch):
    d = {}
    if branch == 'quiver':
        u = running_unify(); d.update(M_s_in=u['M_s'], M_PS=u['M_PS'], alpha_G_inv=u['alpha_inv'], d_a4_aL=u['unif_resid'], Vol=(MP/u['M_s'])**2)
    else: d.update(Vol=master['Vol'], M_s_in=MP/math.sqrt(master['Vol']), M_PS=master.get('M_PS', 6.55e12))
    Vol = d['Vol']
    # inflation branch -> H_inf, r (one thread)
    if master.get('inflation') == 'fibre':
        N = master.get('N_e', 58); ns = 0.970 + ((1 - 2/N - 9/N**2) - (1 - 2/58 - 9/58**2)); r = 6*(ns - 1)**2
    else: r = master.get('r', 4.0e-4)
    H = math.sqrt(math.pi**2*2.1e-9*r/2)*MP; d.update(r_infl=r, H_INF=H)
    # W0 -> m32 (one thread); soft masses follow from m32 in the lenses
    gs = master.get('g_s', 0.38); W0 = master.get('W0', 10.0); d['m32'] = math.sqrt(gs/(8*math.pi))*W0*MP/Vol; d['W0'] = W0
    d['seq_power'] = master.get('p', 1.0); d['visible_p'] = master.get('p', 1.0)
    # chi_eff: the global geometry's own value (no longer a free dial)
    d['chi'] = src.get('chi_geom', master.get('chi', 24.0))
    # D3 budget threads
    if 'fold_room_whitney' in src: d['room_left'] = src['fold_room_whitney'] - master.get('visible_budget', 12.0); d['fold_tadpole'] = d['room_left']
    # monopole relic from M_PS (one thread)
    d['Omega_mono_in'] = 2.74e8*(4*math.pi*d['M_PS']/math.sqrt(0.5))*104*(d['M_PS']/MP)**3
    return d

def spin_field(cand):
    C = WH.CFG['candidates'][cand]; F = C.get('field')
    if not F: raise SystemExit(f'{cand}: no field spec (master/source) yet')
    src = source_quiver(F['source']) if F['source']['type'] == 'quiver' else source_fold(F['source'])
    der = strings(F['master'], src, F['source']['type'])
    g = WH._board(); d = WH._dials(g, None)
    d.update({k: v for k, v in src.items() if k in d}); d.update({k: v for k, v in der.items() if k in d}); d.update({k: v for k, v in F.get('fixed', {}).items()})
    L, o = WH._lights(g, d)
    na = set(WH.CFG.get('applies', {}).get(F['source']['type'], {}).get('na', [])); L = {k: v for k, v in L.items() if k not in na}
    free = [k for k in F['master'] if F['master'][k] is not None and k not in ('inflation',)]
    R = json.load(open(os.path.join(HERE, 'data_registry.json')))
    print(f'FIELD {cand}: {WH._count(L)}   (lenses not applicable to this branch: {len(na)})')
    print('  derived threads:', {k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in der.items()})
    print('  geometry facts :', {k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in src.items()})
    print(f'  ledger: {len(free)} master choices {free}  vs {len(R)} registry anchors')
    print('  OUT:', [k for k, v in L.items() if v == 'OUT'])
    print('  EDGE:', [k for k, v in L.items() if v == 'EDGE'])
    return L, der, src

if __name__ == '__main__':
    spin_field(sys.argv[1] if len(sys.argv) > 1 else 'quiver_field')
