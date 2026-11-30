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
 ('dP3 superpotential: toric rule necessary, not sufficient (>= 2000 solutions)', 'derivation', 'dimer cyclic-order condition (G32)'),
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
