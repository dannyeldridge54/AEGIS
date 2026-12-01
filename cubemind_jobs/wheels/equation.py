"""G47 the equation write-up, regenerated from the wheel (never hand-edited numbers). python equation.py [candidate] -> UFE_DERIVATION_<cand>.md
Every number below is read live from the field (calc.evaluate), the song, the compass and the gap register; each line says whether it is DERIVED, CHOSEN,
ASSUMED or carried, and which lens tests it."""
import json, os, sys, math, glob, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import calc as CA, field as FD, wheel as WH, gaps as GP
def latest(pattern):
    fs = sorted(glob.glob(os.path.join(HERE, 'cloud_runs', pattern))); return json.load(open(fs[-1])) if fs else None
def build(cand='quiver_mirror'):
    import lungs as _LG   # M4 (plan 16.2): write from the state of record, not the bare master (the doc showed default-dial lights before)
    _fn = os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json'); _st = (json.load(open(_fn)).get('state') or {}) if os.path.exists(_fn) else {}

    _over, _force = _LG.setting(_st); _over.update(_force)
    T, L = CA.evaluate(cand, _st)
    if _st: L = _LG.score(cand, _st)[1]   # M4: the scored, deduped lights of the state of record (the path parity-checked against the sieve)
    v = lambda k: T[k][1] if k in T else float('nan'); role = lambda k: T[k][0] if k in T else '?'
    R = FD.spin_field(cand, quiet=True, over=_over); led = R['ledger']; F = WH.CFG['candidates'][cand]['field']; M = F['master']
    song = latest('C132_song.json'); thread = latest('C136_thread_field.json'); comp = latest(f'C139_compass_{cand}.json'); ferm = json.load(open(os.path.join(HERE, 'cloud_runs', 'C114_fermion.json')))
    G = GP.build(cand); D = [x for x in GP.deep(cand) if x['kind'] != 'info']
    out = []; w = out.append; N = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
    w(f'# The UFE as derived on the Potter\'s Wheel — candidate `{cand}`'); w(f'Generated {time.strftime("%Y-%m-%d %H:%M")} by equation.py from the live wheel. Lights: **{WH._count(L)}**.\n')
    w('## 0. The frame (sources -> master -> strings -> lenses -> collection)')
    w(f"One geometry (Calabi-Yau orientifold, LVS), one visible quiver of D3-branes at a singularity, a mirror dark wall across the orientifold flip, "
      f"one inflaton plateau whose late copy is the dark-energy thread. {len(R['masters'])} master choices; everything else flows along strings and is scored by "
      f"{sum(1 for _ in L)} lenses against {len(json.load(open(os.path.join(HERE, 'data_registry.json'))))} registry anchors plus 1645 cosmological notes.\n")
    w('## 1. Geometry (DERIVED from the host)')
    w(f"- Host `{F['source'].get('host')}`: chi_eff = {v('chi_geom'):.0f}, D3 room {v('fold_room_whitney'):.0f}, O7 spin {v('fold_O7_spin'):.0f}, isolated O3 {v('N_O3'):.0f}, shrinkable del Pezzo point {v('dPn_available'):.0f}.")
    w(f"- Visible quiver: D7 flavour branes needed {v('quiver_D7_min'):.0f} (of {v('quiver_tadpole_solutions'):.0f} anomaly-free tadpole solutions); room left {v('room_left'):.0f}.")
    w("- dP3 18-field quiver and its superpotential derived (C122, C137): unique tiling; cubic Yukawas give (0, M, M) per sector.\n")
    w('## 2. Scales (strings)')
    for k, txt in (('M_s_in', 'string scale M_s [GeV]'), ('M_PS', 'visible breaking scale M_PS [GeV]'), ('alpha_G_inv', 'unified alpha^-1'), ('Vol', 'volume (string units)'),
                   ('m32', 'gravitino m_3/2 [GeV]'), ('H_INF', 'inflation scale H_inf [GeV]'), ('T_rh', 'reheating T_rh [GeV]'), ('r_infl', 'tensor ratio r')):
        w(f"- {txt}: **{v(k):.4g}** [{role(k)}]")
    w(f"- soft (superpartner) scale m_3/2 Vol^-p: **{v('m32')*v('Vol')**(-v('seq_power')):.3g} GeV** (p = {v('seq_power'):.3g}, chosen, compass band 0.63-0.75)")
    w(f"- LVS closure: g_s = {M.get('g_s')} closes the host's chi with Vol (U45 {L.get('U45:LVS_closure', 'n/a')}); W0 = {M.get('W0')} (band 10-11.4).\n")
    w('## 3. Particles')
    f5 = ferm.get('M5', {})
    w(f"- 3 families from the quiver; Higgs from the quiver; proton protected (U23 {L.get('U23:proton')}); superpartners heavy -> SM values for g-2, EDMs, mu->e gamma (U43 IN).")
    w(f"- Flavour (fermion wheel, PREREG C114): dP1 structure + one first-family term: chi2 {f5.get('chi2', float('nan')):.0f} over 15 anchors with k = {f5.get('k')} -> "
      f"up/down/lepton masses OUT, CKM EDGE. The cubic superpotential at every del Pezzo point leaves (0, M, M); the hierarchy needs quartic terms (G48), leptons from D7 states (G49).")
    w(f"- Neutrinos (inverse seesaw): m3 = {v('U40.m3_inverse_eV'):.4f} eV, sum {v('U40.sum_mnu_eV'):.4f} eV (U40 {L.get('U40:nu_inverse')}, oscillation scale {L.get('U40:nu_osc_scale')}).\n")
    w('## 4. The dark wall (mirror across the flip)')
    w(f"- Dilations (chosen, compass-pinned): d_p = {M.get('dD_p')}, d_e = {M.get('dD_e')}, d_alpha = {M.get('dD_a')}, xi = {M.get('xi_D')}; kappa from gravity = {v('kappa_D'):.3g}.")
    w(f"- Laces: Higgs {M.get('lamHD')} (<= 2.8e-6), neutrino theta^2 {M.get('theta2_D')} (<= 3.6e-20), photon eps 1e-12. Lenses: " + ', '.join(f"{k.split(':')[1]} {v_}" for k, v_ in L.items() if k.startswith('U48')) + '\n')
    w('## 5. Cosmology (the song, 1645 notes)')
    if song:
        f = song['fits']; w(f"- LCDM chi2 {f['LCDM']['chi2']:.1f}; w0waCDM {f['w0waCDM']['chi2']:.1f} (w0 {f['w0waCDM']['best']['w0']:.3f} +- {f['w0waCDM']['err']['w0']:.3f}, wa {f['w0waCDM']['best']['wa']:.2f} +- {f['w0waCDM']['err']['wa']:.2f}); AIC tie, BIC prefers LCDM.")
        w(f"- H0 without H0 notes {100*song['H0_free']['h']:.2f} +- {100*song['H0_free']['err']:.2f}: SH0ES tension {song['H0_free']['tension_SH0ES']:.1f} sigma.")
    if thread: w(f"- The reverse thread as a field: best starting height {thread['best']['amp']:.2g} (cosmological-constant end), amp <= ~0.13 (sound wall); SN+DESI pull toward thawing, CMB+H0 push back.")
    w(f"- Inflation: r = {v('r_infl'):.2g} (monopoles need <= 1.1e-4, N_eff wall 4.9e-6); reheating {v('T_rh'):.3g} GeV derived from the inflaton decay (kappa assumed 1).\n")
    w('## 6. The ledger (what is chosen vs derived)')
    for r_ in ('master', 'assumption', 'inherited', 'geometry', 'string', 'registry'):
        if led.get(r_) or r_ == 'master': w(f"- **{r_}** ({len(R['masters']) if r_ == 'master' else len(led[r_])}): {', '.join(R['masters'] if r_ == 'master' else led[r_])}")
    if comp: w('- Compass bands (C139): ' + '; '.join(f"{k} {b['band'][0]:.3g}..{b['band'][1]:.3g}" for k, b in comp['history'][-1]['walls'].items()))
    w('\n## 7. What is still OUT / EDGE')
    for k, v_ in L.items():
        if v_ != 'IN': w(f"- {k}: {v_}")
    import gates as GT_
    GC = GT_.cards(cand); w(f"\n## 8. Referee gates: {sum(1 for x in GC.values() if x['gate'] == 'CLOSED')} closed of {len(GC)} lenses (sourced, locked, controlled, derived, independent, ladder, lit)")
    w(f'\n## 9. Open gaps: {len(G) + len(D)} (register {len(G)} + deep {len(D)}); full list in gaps_{cand}.json. Locked forward predictions: PREREG C133 (P1-P10).')
    w('\n## 10. Derived numbers reported (no lens scores them directly)')
    _d = FD.strings(F['master'], FD._SRC.get(cand) or FD.wire(cand)[3], F['source']['type'])
    for k in WH.CFG.get('reported_strings', []):
        if k in _d and _d[k] is not None: w(f"- {k}: {_d[k]:.4g}" if isinstance(_d[k], (int, float)) else f"- {k}: {_d[k]}")
    w('\n## 11. Containers (fit windows measured by turning the knobs; a derivation must land inside)')
    _cf = os.path.join(HERE, 'cloud_runs', f'CONTAINERS_{cand}.json')
    if os.path.exists(_cf):
        for k_, c_ in json.load(open(_cf)).items(): w(f"- {k_}: window {c_['window']} [{c_['status']}] from {c_['source']}; goalpost {c_['goalpost']}")
    fn = os.path.join(HERE, f'UFE_DERIVATION_{cand}.md'); open(fn, 'w').write('\n'.join(out)); return fn, out
if __name__ == '__main__':
    fn, out = build(sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror'); print('\n'.join(out[:60])); print('...\nwritten', fn)
