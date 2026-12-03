"""P14: tree-level dP3 quiver node gauge couplings vs the SM at M_s.

Normalisation (see report):
  * D3 stack: tau_YM = C0 + i e^-phi = theta/2pi + 4 pi i/g^2, g^2 = 4 pi g_s (Tr T^aT^b = d/2)
    => alpha^-1 = Re S = 1/g_s   (NOT 4 pi/g_s).  LVS convention alpha_a^-1 = Re f_a.
  * fractional branes: Re f_a = w_a Re S + q_a tau_loc, sum_a d_a w_a = 1, sum_a d_a q_a = 0
    (a regular D3 = sum_a d_a E_a; d_a = 1 for every node of the toric dP3 quiver, 6 nodes).
    Symmetric (Z6) quiver point: w_a = 1/6  => alpha_a^-1 = 1/(6 g_s).
    'literal' = the schematic f_a = S of 0810.5660 / 1206.5237 sec 4.2.1 (violates the sum rule by x6).
  * Rank n_a does NOT enter alpha_a^-1 of SU(n_a); U(1)_a in Tr T^2 = 1/2 normalisation: 2 n_a alpha_a^-1.
  * Hypercharge (unnormalised Y, Q = T3 + Y): alpha_Y^-1 = k_Y alpha_node^-1 at equal couplings
    (k_Y = 1.123: board's dP3 solution, field.py C148; SM GUT value 5/3).
"""
import math, sys
from functools import lru_cache

NNODE = 6
KY_BOARD = 1.123


@lru_cache(maxsize=32)
def sm_at(M_s, m_soft=1e5, tanb=10.0):
    """alpha_2^-1, alpha_3^-1, alpha_Y^-1 (unnormalised) at M_s from agentY yuk_run (2-loop).
    m_soft=None -> SM running all the way."""
    sys.path.insert(0, '/tmp/claude-0/agentY'); import yuk_run as Y
    r = Y.ratios_sm(M_s) if m_soft is None else Y.ratios(m_soft, M_s, tanb)
    a = [4 * math.pi / float(r[k]) ** 2 for k in ('g1', 'g2', 'g3')]
    return dict(alpha2_inv=a[1], alpha3_inv=a[2], alphaY_inv=a[0] * 5 / 3, alpha1GUT_inv=a[0])


def nodes(g_s=0.1065, M_s=1.5e15, m_soft=1e5, tanb=10.0, convention='sumrule', w=None,
          q=None, tau_loc=0.0, k_Y=KY_BOARD, i3=0, i2=1, M_X_over_Ms=1.0, b=(-3.0, 1.0)):
    """Node couplings at M_s and gap to the SM.
    w: node weights of Re S (default symmetric 1/6; 'literal' -> all 1). q, tau_loc: blow-up shift.
    M_X_over_Ms > 1: tree couplings set at the winding scale (0901.4350), run to M_s with b=(b3,b2)."""
    S = 1.0 / g_s
    if w is None: w = [1.0] * NNODE if convention == 'literal' else [1.0 / NNODE] * NNODE
    q = q or [0.0] * NNODE
    if convention != 'literal': assert abs(sum(w) - 1) < 1e-9 and abs(sum(q)) < 1e-9, 'sum rule'
    a = [wi * S + qi * tau_loc for wi, qi in zip(w, q)]
    L = math.log(M_X_over_Ms) / (2 * math.pi)
    a3 = a[i3] - b[0] * L; a2 = a[i2] - b[1] * L          # alpha^-1(M_s) = alpha^-1(M_X) - b ln(M_X/M_s)/2pi
    aY = k_Y * 0.5 * (a3 + a2)
    sm = sm_at(M_s, m_soft, tanb)
    gap = dict(alpha2=sm['alpha2_inv'] - a2, alpha3=sm['alpha3_inv'] - a3, alphaY=sm['alphaY_inv'] - aY,
               ratio23=0.5 * (sm['alpha2_inv'] + sm['alpha3_inv']) / (0.5 * (a2 + a3)))
    # g_s that would work: symmetric point; absolute sum-rule bound (all other nodes at infinite coupling)
    aG = 0.5 * (sm['alpha2_inv'] + sm['alpha3_inv'])
    need = dict(gs_symmetric=1 / (NNODE * aG), gs_literal=1 / aG,
                gs_max_sumrule=1 / (sm['alpha2_inv'] + sm['alpha3_inv']),
                tau_shift_needed=aG - S / NNODE)
    gap['kY_needed'] = sm['alphaY_inv'] / aG
    ok = abs(gap['alpha2']) < 2 and abs(gap['alpha3']) < 2
    if ok: verdict = 'COMPATIBLE'
    elif convention != 'literal' and sm['alpha2_inv'] + sm['alpha3_inv'] > S:
        verdict = (f'INCOMPATIBLE: sum rule sum_a Re f_a = 1/g_s = {S:.2f} < alpha2^-1+alpha3^-1 = '
                   f"{sm['alpha2_inv'] + sm['alpha3_inv']:.1f}; no B-field/blow-up redistribution fixes it; "
                   f"needs g_s <= {need['gs_max_sumrule']:.4f} (bound), ~{need['gs_symmetric']:.4f} at the Z6 point")
    else: verdict = 'INCOMPATIBLE (gap > 2)'
    return dict(alpha_inv_nodes=a, alpha2_inv=a2, alpha3_inv=a3, alphaY_inv=aY, SM=sm,
                gap_to_SM=gap, gs_needed=need, verdict=verdict)


def _test():
    r = nodes()
    assert abs(r['alpha_inv_nodes'][0] - 1 / (6 * 0.1065)) < 1e-9          # 1.565 = proton agent's value
    assert abs(sum(r['alpha_inv_nodes']) - 1 / 0.1065) < 1e-9               # sum rule
    assert r['verdict'].startswith('INCOMPATIBLE')
    rl = nodes(convention='literal'); assert abs(rl['alpha2_inv'] - 1 / 0.1065) < 1e-9
    assert rl['verdict'].startswith('INCOMPATIBLE')
    # closure check: at the needed g_s the symmetric point matches the mean SM coupling
    g = r['gs_needed']['gs_symmetric']; rc = nodes(g_s=g)
    assert abs(0.5 * (rc['gap_to_SM']['alpha2'] + rc['gap_to_SM']['alpha3'])) < 1e-6
    # blow-up shift redistributes but conserves the sum (sum q = 0)
    rq = nodes(q=[1, 1, -1, -1, 0, 0], tau_loc=3.0); assert abs(sum(rq['alpha_inv_nodes']) - 1 / 0.1065) < 1e-9
    assert min(rq['alpha_inv_nodes']) < 0                                     # pushes other nodes negative
    return True


if __name__ == '__main__':
    print('test', _test())
    for ms in (3e3, 1e5, 1e7, None):
        for conv in ('sumrule', 'literal'):
            r = nodes(m_soft=ms, convention=conv); s = r['SM']; G = r['gap_to_SM']; n = r['gs_needed']
            print(f"m_soft={ms} {conv:7s} node={r['alpha2_inv']:.3f} aY={r['alphaY_inv']:.3f} | SM a2={s['alpha2_inv']:.2f} "
                  f"a3={s['alpha3_inv']:.2f} aY={s['alphaY_inv']:.2f} | gap2={G['alpha2']:.1f} gap3={G['alpha3']:.1f} "
                  f"x{G['ratio23']:.1f} | gs_sym={n['gs_symmetric']:.4f} gs_lit={n['gs_literal']:.4f} gs_bound={n['gs_max_sumrule']:.4f}")
    print(nodes()['verdict'])
    r = nodes(M_X_over_Ms=(1e7) ** (1 / 6)); print('winding run V=1e7:', round(r['alpha2_inv'], 3), round(r['alpha3_inv'], 3))
