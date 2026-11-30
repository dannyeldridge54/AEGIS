"""Gap register (C134): every open gap the wheel can see, generated, never hand-listed (except the caveat list, which records approximations taken in the logs).
Sources: (A) lenses not IN on the candidate; (B) ledger: chosen / assumed / inherited / target values; (C) scanner: data no lens reads, data copied into code,
strings no lens reads, lenses fed only by assumptions; (D) open goalposts; (E) caveats (approximations recorded in CLOUD_DERIVATION_LOG); (F) protocol inconsistencies.
Each gap: id, source, kind (derivation / fit / container / data / test / wiring / caveat), what closes it. python gaps.py [candidate] -> gaps.json + summary."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH
CAVEATS = [
 ('S8 lens on the dark wall is a toy formula (C119)', 'derivation', 'dark-acoustic transfer function / G35 lensing'),
 ('Self-interaction bound assumes a non-dissipative halo', 'derivation', 'dissipative dark-atom halo model (G39)'),
 ('Cosmology uses Planck distance priors, not full CMB spectra', 'data', 'G35'),
 ('r_d from the Aubourg fitting formula, z* from Hu-Sugiyama', 'derivation', 'Boltzmann code (CAMB/CLASS) on the wheel'),
 ('Chronometer covariance not used (diagonal)', 'data', 'Moresco covariance (systematics) into U49/song'),
 ('Growth f sigma8 without Alcock-Paczynski correction; BOSS/WiggleZ overlap ignored', 'data', 'AP rescaling + overlap covariance'),
 ('Error bars are Laplace (Hessian), not sampled', 'test', 'G37'),
 ('Injection-recovery only 5 mock skies', 'test', '>= 100 mocks, coverage test'),
 ('Fermion wheel: running M_Z -> M_s replaced by a 0.15 dex width', 'derivation', 'two-loop RGE of Yukawas to the string scale'),
 ('Fermion wheel: dP1 matrix is a realisation of published eigenvalues (basis/mixing caveat)', 'derivation', 'G32 superpotential gives the actual matrix'),
 ('dP_n hosts identified numerically (D^3, c2.D); topology and collapse to a point unchecked', 'derivation', 'divisor topology from the polytope + shrink-to-point test'),
 ('Massless-U(1) count uses toric divisors only', 'derivation', 'non-toric divisor classes (G31)'),
 ('quiver_dP1 still carries C^3/Z3 spectrum and tadpole facts', 'wiring', 'dpquiver facts into source_quiver'),
 ('quiver_mirror uses dP1 Yukawas on a P^2 host (geometry mismatch)', 'wiring', 'move to the dP3 route once G32 lands'),
 ('Dark wall laces use mirror scaling (m_hD = m_h d_p) - a modelling choice', 'derivation', 'G27 dark wall from the swapped dP1 pair'),
 ('Neutrino lace solar bound 1e-12 eV^2 is approximate', 'data', 'pseudo-Dirac solar/KamLAND limits (G41)'),
 ('LVS closure at leading order (CQS), A = 1, a = 2 pi', 'derivation', 'non-perturbative prefactor and E3/gaugino choice on the host'),
 ('Board lights use a 1/2-sigma ladder (gl) in older lenses, 2/3-sigma in C114+', 'test', 'one ladder for all lenses (protocol decision, then rerun)'),
 ('U18 DESI-compressed w0wa lens duplicates DESI used in U50/song', 'wiring', 'retire U18 or mark it superseded'),
 ('Lithium-7 scored with no stellar-depletion allowance', 'container', 'stellar-depletion container (G23)'),
 ('Dark proton ~ superpartner scale is a post-hoc observation', 'derivation', 'derive m_pD on the dark wall (G27)'),
 ('PREREG C133 P2 point not supported by the full song (note filed)', 'fit', 'rebuild the thread (G30) and re-lock'),
 ('One geometry: quiver_mirror has its visible sector at the P^2 point of adf9, Yukawas from a dP1 point, the dark wall on no host', 'derivation', 'put all three on one host (dP3 + swapped dP1 pair: a723d5aa1c7b:x2)'),
 ('Neutrino absolute scale: U40 m3 = 0.0486 eV is 3% below sqrt(dm31^2) = 0.0503 eV; the lens never checks m3 against oscillations', 'container', 'oscillation-consistency light on U40'),
 ('PREREG_D633_FORWARD_RUNNING.md hash mismatch (older branch: edited after locking)', 'test', 'report to the owning chat; do not edit'),
 ('U4 engine (SERAPIS N*, tools/serapis_calc/nstar.py) throws a math-domain error for some pulses (rho_end <= 0 region)', 'wiring', 'guard nstar.py or bound its inputs; compass treats it as a wall'),
 ('44 older PREREG locks have no .sha256 (none in this branch)', 'test', 'hash them as of today with a note, or leave as legacy'),
 ('Superseded candidates still carry the inherited thread (U50 OUT there)', 'wiring', 'move them to thread_amp or freeze them as history'),
 ('Reheating uses the SERAPIS inflaton (m = 0.866 H) but SERAPIS predicts r ~ 5e-4 while the field needs r <= 4.9e-6: the inflaton identity is unresolved', 'derivation', 'G42: which field inflates on the quiver branch'),
]
def build(cand):
    gaps = []
    def add(src, what, kind, closes): gaps.append(dict(id=f'X{len(gaps) + 1:03d}', source=src, gap=what, kind=kind, closes=closes))
    R = FD.spin_field(cand, quiet=True); L = R['L']; led = R['ledger']
    for k, v in L.items():
        if v != 'IN': add('A lens', f'{k} is {v}', 'fit' if v == 'EDGE' else 'derivation', 'see goalposts')
    for k in R['masters']: add('B chosen', f'{k} is chosen, not derived', 'derivation', 'derive from the host / dynamics')
    for role, kind in (('assumption', 'derivation'), ('inherited', 'derivation'), ('target', 'fit')):
        for k in led.get(role, []): add(f'B {role}', f'{k} is {role}', kind, 'compute on this host' if role != 'target' else 'source the target value')
    import scanner as SC_
    g = SC_.cups(cand)
    if True:
        for k in g.get('uncaught_data', []): add('C data', f'registry {k}: no lens tests it', 'container', 'add a lens')
        for k in g.get('hardcoded_data', []): add('C data', f'registry {k}: copied into code, not read live', 'wiring', 'read from the registry')
        for k in g.get('unread_strings', []): add('C string', f'thread {k}: no lens reads it', 'wiring', 'add the lens that uses it')
        for k in g.get('floating_lenses', []): add('C lens', f'{k} fed only by assumptions/inherited values', 'derivation', 'derive its inputs')
    for gp in json.load(open(os.path.join(HERE, 'goalposts.json')))['goalposts']:
        if not str(gp.get('next', '')).lower().startswith('done'): add('D goalpost', f"{gp['id']} {gp['name']}", gp.get('kind', 'theory'), gp.get('next', '')[:160])
    for c, k, x in CAVEATS: add('E caveat', c, k, x)
    return gaps
if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror'; G = build(cand)
    json.dump(G, open(os.path.join(HERE, f'gaps_{cand}.json'), 'w'), indent=1)
    from collections import Counter
    print(f'GAP REGISTER {cand}: {len(G)} gaps'); print('  by source:', dict(Counter(g['source'] for g in G))); print('  by kind  :', dict(Counter(g['kind'] for g in G)))
    for g in G: print(f"  {g['id']} [{g['source']:13s}|{g['kind']:10s}] {g['gap'][:95]}")

# ---------------- deep passes (C135) ----------------
CONTROLS = {'fold_wheel.py': 'positive_control (0811.2936)', 'quiver.py': 'validate (AIQU SM/LR tadpoles)', 'fermion.py': 'control (anchors back + eps SVD)',
            'dpquiver.py': 'control (P^2 -> C^3/Z3) + known dP field counts', 'song.py': 'injection-recovery', 'particles.py': 'hydrogen + 21 cm controls (U46)'}
NEED_CONTROL = []   # C139: scanner control PASS (monopole wall bisected at the analytic r_max)   # C137: dimer.py replaces dpsuper.py and has the C^3/Z3 control (PASS)   # C135: chronometer, sound/song, interlace growth, breath, embed_screen, U45 now controlled (controls.py)
def deep(cand):
    out = []
    def add(src, what, kind, closes): out.append(dict(source=src, gap=what, kind=kind, closes=closes))
    g, d, der, src, where, F = FD.wire(cand); L, o = WH._lights(g, d)
    na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
    io = {n.split()[0]: g['B']._io(n) for n in g['B'].order}
    # F: lenses lit IN that lean on an assumption or inherited value
    for n, (ins, outs) in io.items():
        lean = [i for i in ins if where.get(i) in ('assumption', 'inherited')]
        lit = [k for k in L if k.startswith(n + ':') and k not in na and L[k] == 'IN']
        if lean and lit: add('F conditional IN', f'{n} IN rests on {lean}', 'derivation', 'derive those inputs; the IN is conditional until then')
    # G: computed outputs that no lens reads and that carry no light
    reads = set(i for ins, _ in io.values() for i in ins)
    for n, (ins, outs) in io.items():
        if any(k.startswith(n + ':') for k in na) and not any(k.startswith(n + ':') and k not in na for k in L): continue
        if n in WH.CFG.get('retired_units', {}): continue
        untested = [x for x in outs if not x.startswith('light_') and x not in reads]
        if untested and not any(x.startswith('light_') for x in outs): add('G untested output', f'{n} computes {untested[:4]} with no light', 'container', 'give it a lens or retire it')
    # H: registry hygiene
    R = json.load(open(os.path.join(HERE, 'data_registry.json'))); ret = set(WH.CFG.get('registry_retired', []))
    for k, v in R.items():
        if k in ret or not isinstance(v, list) or (len(v) > 4 and str(v[4]).startswith('checked')): continue
        if len(v) < 4: add('H registry', f'{k}: missing source/date', 'data', 'add source and date')
        elif str(v[3])[:4].isdigit() and int(str(v[3])[:4]) < 2020 and k not in ('nu_21cm', 'KL_mue_90', 'nnbar_free_90', 'T_cmb', 'omega_c', 'Omega_L', 'z_star', 'omega_m', 'S8_Planck', 'H2_Te_B_eV', 'H2_omega_e_eV', 'H2_2Be_eV', 'OH_bond_A'):
            add('H registry', f'{k}: dated {v[3]} - check for a newer measurement (E18)', 'data', 'refresh')
    # I: goalpost lights that the board no longer has
    allL = set(L) | na
    for gp in json.load(open(os.path.join(HERE, 'goalposts.json')))['goalposts']:
        for l in gp.get('lights', []):
            if l not in allL: add('I broken reference', f"{gp['id']} points at {l}, which the board does not light", 'wiring', 'repoint or retire')
    # J: wheels that crash when a cup is pulsed (from the last scan)
    sc = os.path.join(HERE, 'cloud_runs', f'SCAN_{cand}.json')
    if os.path.exists(sc):
        for k, c in json.load(open(sc))['cups'].items():
            for side in ('wall_low', 'wall_high'):
                for w in c.get(side, []):
                    if str(w).startswith('CRASH'): add('J crash', f'pulsing {k} crashes a wheel ({w})', 'wiring', 'guard the unit against that input')
    # K: modules without a positive control
    for m in NEED_CONTROL: add('K no control', f'{m}: no positive control (E21)', 'test', 'add a control that must PASS before its verdicts count')
    # P: lenses no cup can move (from the latest scan) - they cannot fail inside this model, so they confirm nothing until something new hangs on them
    if os.path.exists(sc):
        moved = set()
        for c in json.load(open(sc))['cups'].values(): moved |= set(c.get('flips', []))
        for k, v in L.items():
            if k not in na and k not in moved and v == 'IN': add('P robust (info)', f'{k} is IN and no cup moves it', 'info', 'tie it to a derived quantity or count it as a fixed check, not evidence')
    # L: candidates that are superseded but still on the board (hygiene) and candidates whose facts are borrowed
    for c, v in WH.CFG['candidates'].items():
        if v.get('field') and c != cand and c in ('quiver_field', 'fold45_field') and not v.get('superseded_by'): add('L candidate', f'{c} superseded by {cand} but still spun', 'wiring', 'mark superseded (kept for history)')
    # M: wheel files not mirrored into the repo
    import filecmp
    repo = os.path.join(WH.REPO, 'cubemind_jobs', 'wheels')
    for f in sorted(os.listdir(HERE)):
        if f.endswith('.py') and '_pre_' not in f and f not in WH.CFG.get('out_of_scope_files', []) and os.path.exists(repo) and not os.path.exists(os.path.join(repo, f)): add('M repo sync', f'{f} not in the repo copy', 'wiring', 'copy and commit')
    return out
if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'deep':
    D = deep(sys.argv[1]); from collections import Counter
    print(f"DEEP PASS {sys.argv[1]}: {sum(1 for x in D if x['kind'] != 'info')} more gaps (+ {sum(1 for x in D if x['kind'] == 'info')} robust lights, not gaps)", dict(Counter(x['source'] for x in D)))
    for x in D: print(f"  [{x['source']:18s}] {x['gap'][:130]}")
    json.dump(D, open(os.path.join(HERE, f'gaps_deep_{sys.argv[1]}.json'), 'w'), indent=1)
