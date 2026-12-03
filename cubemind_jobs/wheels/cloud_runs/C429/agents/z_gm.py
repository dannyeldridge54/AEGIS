"""z_gm: Giudice-Masiero coefficient z and true Higgs-pair count for the dP3 SM-like quiver (LVS, D3s at a singularity).

K ⊃ z H_u H_d / (T_b+Tbar_b)^n  ->  Gamma(Phi -> H_u H_d) = 2 (n z)^2 nH u,   u = m_Phi^3/(48 pi M_P^2)   (n = 1: 1208.3562 eq.12,
1403.6810 eq.2.7; locality fixes n = 1 for D3s at a singularity, 1208.3562 sec.2).  Axion: Gamma = u.  Optional flavour-D7 gauge
bosons (bulk-wrapped, f = T_b): Gamma = (N_f/2) u, only if those bosons are lighter than m_Phi/2 (1403.6810 sec.4, eq.4.16).

1. HIGGS COUNT (DERIVED from dpquiver + cloud_runs/C122_dPn_quivers.json, dP3 18-field phase, assignments U3=5,U2=3 and U3=5,U2=4):
   sm_assignments 'higgs'=3 counts the U(2)-U(1) ARROWS (3 doublets), not pairs.  All 3 arrows point INTO the U(2) node (k->U2, k=0,1,2).
   Hypercharge scan (Y = sum c_i Q_i, Q_L fixed to (3,2,+1/6), all D3-D3 fields SM-valued): the doublet at node k has Y=+1/2 (H_u type)
   iff node k carries the u^c pair (Q u^c H_u triangle closes) and Y=-1/2 (H_d type, Q d^c H_d triangle) iff it carries d^c.
   => (n_Hu, n_Hd) in {(3,0),(2,1),(1,2),(0,3)}; true D3-D3 pairs = min <= 1; every config needs the D3-D7 sector for leptons (and
   for the missing u^c/d^c: u^c count from the 1-nodes is even, so 3+3 is impossible without D7 states).
   dP0 analogue (0810.5660 sec. SM model): 3 H_u are D3-D3, 3 H_d and all leptons are D3-D7 -> 3 pairs only with the D7 sector.
2. SELECTION RULE (DERIVED): eps H_u H_d of two arrows k->U2, k'->U2 (or with a D3-D7 doublet) has U(1)_U2 charge -2 (or nonzero U(1)_k);
   every D3-D3 field touching U2 is an SU(2) doublet, so no SU(2)-singlet vev can compensate.  Chan-Paton/U(1) selection rules forbid the
   GM term perturbatively: z_pert = 0.  1208.3562 notes exactly this ("can be forbidden by anomalous U(1)s").  Nonperturbative
   (fractional D-instanton) generation: z_np ~ exp(-2 pi Re f_frac), Re f_frac ~ 1/(N_nodes g_s)  (ORDER-OF-MAGNITUDE, CONDITIONAL).
3. LITERATURE z: free O(1) (1208.3562, 1403.6810); z=1 from Higgs shift symmetry (Hebecker-Knochel-Weigand) BUT then the Higgs metric is
   Kahler-moduli independent and Phi cannot decay to Higgses at all (1403.6810 sec.2); z>1 'no a priori reason impossible ... open question'
   (1403.6810); z=1.5±0.3 in 1208.3563 is a fit requirement, not a derivation.  Loops: robust (Angus-Conlon-Haisch-Powell, cited in 1403.6810);
   alpha' (xi/V ~ 1e-5) and tau_b-tau_s mixing (volume suppressed, 1208.3562) cannot lift z to >= 1.5.
"""
import functools, itertools, json, math, os, sys
from fractions import Fraction as Fr
import numpy as np

sys.path.insert(0, '/tmp/claude-0/agentM')
import dr_derived as D  # noqa: E402

WHEELS = '/home/claude/wheels_repo/cubemind_jobs/wheels'
Z_LIT = (0.0, 1.0)          # best-justified generic sequestered band (z=1 = shift-symmetric benchmark, nothing derived above it)
GS_DEFAULT = 0.11           # repo values 0.106-0.121


@functools.lru_cache(None)
def quiver_higgs(phase=0):
    """Classify the D3-D3 doublets of the dP3 SM-like quiver by hypercharge. Returns configs and max true pairs."""
    sys.path.insert(0, WHEELS)
    from dpquiver import sm_assignments
    A = np.array(json.load(open(os.path.join(WHEELS, 'cloud_runs', 'C122_dPn_quivers.json')))['dP3'][phase]['A'])
    N = len(A)
    S = [s for s in sm_assignments(A) if s['QL'] == 3 and s['QR'] >= 6 and s['higgs'] >= 1]
    grid = list(range(-12, 13))                                # hypercharges in units of 1/6
    out = []
    for s in S:
        i3, i2 = s['U3'], s['U2']; ones = [k for k in range(N) if k not in (i3, i2)]
        into_U2 = all(A[k, i2] >= 0 for k in ones) or all(A[k, i2] <= 0 for k in ones)
        cfg = set(); quark_ok = {}
        trip = 1 if A[i3, i2] > 0 else -1
        c3 = 1                                                        # Q_L fixed to Y=+1/6 (sixths), c_U2 = 0
        for cs in itertools.product(grid, repeat=len(ones)):
            c = {i2: 0, i3: c3}; c.update(zip(ones, cs))
            ok, nHu, nHd, nuc, ndc = True, 0, 0, 0, 0
            for i in range(N):
                for j in range(N):
                    if A[i, j] <= 0 or {i, j} == {i3, i2}:
                        continue
                    Y, n = trip * (c[i] - c[j]), int(A[i, j])
                    if i3 in (i, j):
                        t = (1 if i == i3 else -1) * trip
                        allowed = {-4: 'uc', 2: 'dc'} if t == -1 else {4: 'ucbar', -2: 'dcbar'}
                        if Y not in allowed: ok = False; break
                        k = allowed[Y]; nuc += n * {'uc': 1, 'ucbar': -1}.get(k, 0); ndc += n * {'dc': 1, 'dcbar': -1}.get(k, 0)
                    elif i2 in (i, j):
                        if Y == 3: nHu += n
                        elif Y == -3: nHd += n
                        else: ok = False; break
                    elif Y not in (0, 6, -6):
                        ok = False; break
                if not ok: break
            if ok:
                cfg.add((nHu, nHd, nuc, ndc))
        out.append(dict(U3=i3, U2=i2, doublet_arrows=int(s['higgs']), all_into_U2=bool(into_U2),
                        configs=sorted(cfg), pairs_D3D3_max=max(min(a, b) for a, b, *_ in cfg),
                        net_SM_ok=sorted(x for x in cfg if x[2] >= 0 and x[3] >= 0)))
    # GM selection rule: eps H H from two arrows into U2 carries U(1)_U2 charge -2; only doublets touch U2 -> no singlet compensator
    gm_forbidden = all(o['all_into_U2'] for o in out)   # eps H H: U(1)_U2 charge -2; every field touching U2 is a doublet
    return dict(assignments=out, nH_D3D3_max=max(o['pairs_D3D3_max'] for o in out), nH_with_D7=(0, 3),
                gm_pert_forbidden=bool(gm_forbidden))


def z_np(gs=GS_DEFAULT, n_nodes=6):
    """Fractional D-instanton estimate exp(-2 pi /(n_nodes g_s)); order of magnitude only."""
    return math.exp(-2 * math.pi / (n_nodes * gs))


def dneff(Vol, p, nH, z, n=1, Nf=0):
    c = D.c_ratio(Vol, p)
    gv = 2 * (n * z) ** 2 * nH + D.c0_sf(c) + Nf / 2
    return (D.pref() / gv if gv > 0 else float('inf')), c, gv


def z_gm(m32=8912399508916.65, Vol=67393.59815307437, p=0.75, nH=None, z=None, n=1, Nf=0, gs=GS_DEFAULT, setup='quiver'):
    """setup='quiver': our dP3 quiver (z_pert = 0, band (0, z_np)); 'literature': generic sequestered LVS band (0, 1).
    nH default: 1 (max true D3-D3 pairs); 3 needs D3-D7 Higgses (CONDITIONAL)."""
    q = quiver_higgs()
    nH = q['nH_D3D3_max'] if nH is None else nH
    band = (0.0, z_np(gs)) if setup == 'quiver' else Z_LIT
    z = band[1] if z is None else z
    dN, c, gv = dneff(Vol, p, nH, z, n, Nf)
    lt, pull = D.light(dN)
    dN_hi, _, _ = dneff(Vol, p, nH, band[1], n, Nf)           # best case inside the band at this p
    dN_lim = D.NEFF + 2 * D.SNEFF - D.NEFF_SM
    gv_need = D.pref() / dN_lim
    z_need = math.sqrt(max(gv_need - D.c0_sf(c) - Nf / 2, 0) / (2 * nH)) / n if nH > 0 else float('inf')
    z_need_best = math.sqrt(max(gv_need - D.C0_MAX - Nf / 2, 0) / (2 * nH)) / n if nH > 0 else float('inf')
    best_p = min((dneff(Vol, 0.5 + 0.0005 * i, nH, band[1], n, Nf)[0], 0.5 + 0.0005 * i) for i in range(1001))
    if lt == 0:
        verdict = 'DERIVED'
    elif D.light(best_p[0])[0] == 0:
        verdict = 'CONDITIONAL'                                 # IN only by moving p inside the band
    else:
        verdict = 'BLOCKED'                                     # no p in [0.5,1] with z inside its band reaches 2 sigma
    Nf_need = 2 * max(gv_need - D.C0_MAX - 2 * (n * band[1]) ** 2 * nH, 0)
    return dict(nH=nH, z=z, z_band=band, z_pert=0.0 if setup == 'quiver' else None, dNeff=dN, pull=pull, light=lt,
                verdict=verdict, c=c, c0_sf=D.c0_sf(c), Gamma_vis_over_u=gv, z_needed_here=z_need, z_needed_best_p=z_need_best,
                p_best=best_p[1], dNeff_best_p=best_p[0], pull_best_p=D.light(best_p[0])[1], Nf_needed_best_p=Nf_need,
                dN_limit=dN_lim, quiver=q)


def test():
    q = quiver_higgs()
    assert q['nH_D3D3_max'] == 1 and q['gm_pert_forbidden']
    for a in q['assignments']:
        assert a['doublet_arrows'] == 3 and a['all_into_U2']
        assert {x[:2] for x in a['configs']} == {(3, 0), (2, 1), (1, 2), (0, 3)}
    m32, Vol = 8912399508916.65, 67393.59815307437
    # reproduces dr_derived (board) when z, nH given
    for p, nH, z in [(0.75, 1, 1.0), (0.57, 3, 2.0), (0.57, 1, 1.0)]:
        assert abs(z_gm(m32, Vol, p, nH, z, setup='literature')['dNeff'] - D.dr_derived(m32, Vol, p, nH, z)['dNeff']) < 1e-12
    assert abs(D.dr_derived(m32, Vol, 0.57, 1, 1)['dNeff'] - 0.13357396880508135) < 1e-9
    r75 = z_gm(m32, Vol, 0.75); r57 = z_gm(m32, Vol, 0.57)
    assert r75['verdict'] == 'BLOCKED' and r75['light'] == 2
    assert r57['light'] == 1 and r57['verdict'] == 'BLOCKED' and 2.5 < r57['pull'] < 3
    lit = z_gm(m32, Vol, 0.57, 3, 1.0, setup='literature')
    assert lit['light'] == 1 and abs(lit['z_needed_best_p'] - 1.50) < 0.01
    assert abs(z_gm(m32, Vol, 0.75, 1, 1.0, setup='literature')['z_needed_here'] - 4.07) < 0.02
    return 'PASS'


if __name__ == '__main__':
    print('test', test())
    q = quiver_higgs()
    for a in q['assignments']:
        print('quiver', {k: v for k, v in a.items() if k != 'configs'}, 'configs (nHu,nHd,net uc,net dc):', a['configs'])
    m32, Vol = 8912399508916.65, 67393.59815307437
    print(f"z_np(gs=0.11)={z_np():.2e}  z_np(gs=0.3)={z_np(0.3):.2e}")
    for setup, nH, z in [('quiver', None, None), ('quiver', 3, None), ('literature', 1, 1.0), ('literature', 3, 1.0)]:
        for p in (0.75, 0.57):
            r = z_gm(m32, Vol, p, nH, z, setup=setup)
            print(f"{setup:10s} p={p} nH={r['nH']} z={r['z']:.3g} band={tuple(round(x, 5) for x in r['z_band'])} c={r['c']:.3f} "
                  f"c0_sf={r['c0_sf']:.3g} dN={r['dNeff']:.4g} pull={r['pull']:.2f} light={r['light']} {r['verdict']} | "
                  f"z_need(here)={r['z_needed_here']:.2f} z_need(best p)={r['z_needed_best_p']:.2f} p_best={r['p_best']:.4f} "
                  f"dN_best={r['dNeff_best_p']:.4f} pull_best={r['pull_best_p']:.2f} Nf_need={r['Nf_needed_best_p']:.1f}")
