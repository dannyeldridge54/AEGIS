"""candidate.py - SM-node gauge coupling at the dP3 quiver with B-field / blow-up corrections, vs the g_s ladder.

Physics (labels in REPORT.md):
  D3 coupling: g_YM^2 = 4 pi g_s  ->  alpha_D3^-1 = 1/g_s                       [LITERATURE, std AdS/CFT normalisation, U87 'literal']
  Fractional branes: f_a = b_a S + q_a T_blow ;  regular D3 = sum of fractional (toric dP3: all ranks 1),
  regular D3 has no D5/D7 charge -> sum_a q_a = 0, sum_a b_a = 1  ->  sum_a Re f_a = Re S = 1/g_s   [DERIVED; LNV hep-th/9803015,
  Douglas-Moore hep-th/9603167, MAGOO hep-th/9905111 eq 3.8 at b_a = 1/|Gamma|; 1206.5237 eqs (59),(65): f = S + q T_+, f = S + q G]
  Physical region: every Re f_a > 0  ->  alpha_a^-1 < 1/g_s for any single node, and sum over the six nodes = 1/g_s.
  Blow-up (FI != 0) Higgses nodes to diagonal subgroups: alpha_diag^-1 = sum of merged alpha_a^-1 <= 1/g_s.   [DERIVED]
  LVS: 1206.5237 sec 4.2-4.3: leading D-terms fix tau_+ = b = 0 (singular point) -> no free blow-up shift at the vacuum. [LITERATURE]
  Thresholds: Conlon 0901.4350 eq (5),(6): couplings run up to M_X = V^(1/6) M_s.                            [LITERATURE]
  U45 escape: gaugino condensate SU(N) on the LVS small cycle, a = 2 pi / N (hep-th/0502058; 1206.5237 uses a_s = pi/3). [LITERATURE knob]
"""
import math, sys
Z3 = 1.2020569

def alpha_nodes(gs, b):
    """b: B-field period fractions per node (sum 1). returns alpha_a^-1 list."""
    assert abs(sum(b) - 1) < 1e-9 and min(b) > 0, 'outside physical quiver region'
    return [x / gs for x in b]

def gs_max(targets):
    """largest g_s with sum_a alpha_a^-1(target) <= 1/g_s (sum rule)."""
    return 1.0 / sum(targets)

def sm_only_alpha_inv(mu, which):
    """one-loop SM (no SUSY) from M_Z; ESTIMATE."""
    a0 = {'a2': 29.57, 'a3': 8.47}[which]; bb = {'a2': -19/6, 'a3': -7.0}[which]
    return a0 - bb / (2*math.pi) * math.log(mu / 91.19)

def threshold_shift(Vol, b_beta):
    """Conlon 0901.4350 eq (6): extra running M_s -> M_X = V^(1/6) M_s; returns d alpha^-1 (sign: +|b|/2pi ln for asymptotically free)."""
    return -b_beta / (2*math.pi) * math.log(Vol ** (1/6))

def xi_of(chi): return abs(chi) * Z3 / (2 * (2*math.pi) ** 3)

def lvs_vol(chi, gs, W0, a=2*math.pi):
    """the engine's U45 leading-order LVS (CQS hep-th/0505076) with a = 2 pi / N."""
    ts = (xi_of(chi) / (2 * gs ** 1.5)) ** (2/3)
    return ts, 3 * W0 * math.sqrt(ts) / (4 * a) * math.exp(a * ts)

def N_condensate(chi, gs, W0, Vol):
    """real N (a = 2 pi/N) that makes U45 close at this Vol."""
    lo, hi = 0.2, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2; V = lvs_vol(chi, gs, W0, 2*math.pi/mid)[1]
        lo, hi = (mid, hi) if V > Vol else (lo, mid)  # larger N -> smaller a -> smaller V
        # V decreases with N here because a*tau_s drops
    return (lo + hi) / 2

def selfcheck():
    ok = []
    # 1206.5237 sec 4.2.2: chi = -216 -> zeta ~ 0.522 (their eq for zeta, same as engine xi)
    ok.append(abs(xi_of(-216) - 0.522) < 0.003)
    # MAGOO eq 3.8 / LNV: symmetric orbifold point b_a = 1/|Gamma| -> alpha_a^-1 = 1/(|Gamma| g_s); engine U87 sym value at lead
    ok.append(abs(alpha_nodes(0.1065, [1/6]*6)[0] - 1/(6*0.1065)) < 1e-12)
    # engine's lead closes U45 with a = 2 pi (consistency with live U45)
    ok.append(abs(math.log10(lvs_vol(-72, 0.1065, 3.79)[1] / 6.74e4)) < 0.3)
    return all(ok), ok

if __name__ == '__main__':
    gs, W0, Vol, Ms = 0.1065, 3.79, 6.74e4, 1.51e15
    print('selfcheck', selfcheck())
    a3, a2 = sm_only_alpha_inv(Ms, 'a3'), sm_only_alpha_inv(Ms, 'a2')
    print(f'SM-only at M_s: a3^-1 {a3:.1f} (U87 locks 42.9), a2^-1 {a2:.1f}')
    print(f'thresholds to M_X=V^(1/6)M_s (x{Vol**(1/6):.2f}): d a3^-1 = {threshold_shift(Vol,-7):+.2f} (SM b3), {threshold_shift(Vol,-3):+.2f} (MSSM b3)')
    print(f'lead 1/g_s = {1/gs:.2f} = max of SUM of six node alpha^-1 (and > any single node)')
    aU = 2.363  # proton_pd.aU1_threshold worst case (lifted, any_match) at M_s 1.51e15, m_soft 2.1e9 (engine)
    for name, t in (('U87 one node 42.9', [42.9]), ('U86 worst: 4 rank-1 nodes', [aU]*4),
                    ('U87+U86', [42.9] + [aU]*4), ('SU3+SU2+U86', [42.9, a2] + [aU]*4)):
        print(f'  {name:28s} sum {sum(t):6.1f} -> g_s <= {gs_max(t):.4f}   (lead 0.1065: {"OK" if gs <= gs_max(t) else "VIOLATES sum rule"})')
    print('U45 repair by condensate rank N (a=2pi/N), chi=-72, W0 3.79, Vol 6.74e4:')
    for g in (0.1065, 0.06, 0.0233, 0.0103):
        N = N_condensate(-72, g, W0, Vol); ts = lvs_vol(-72, g, W0)[0]
        print(f'  g_s {g:.4f}: tau_s {ts:5.2f}  N needed {N:5.2f}  ; |chi| needed at a=2pi: {72*(g/0.1065)**1.5:6.2f} ; U82 flux N scales x{0.1065/g:.1f}')
