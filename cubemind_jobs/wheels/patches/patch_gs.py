"""patch_gs: SM-node couplings at the dP3 quiver with the B-field / blow-up corrected gauge kinetic function,
f_a = b_a S + q_a T_blow, sum_a b_a = 1, sum_a q_a = 0 (regular D3 carries no D5/D7 charge) -> sum_a alpha_a^-1 = 1/g_s.
At the LVS vacuum the leading D-terms fix T_+ = b_odd = 0 (1206.5237 sec 4.3), so the only freedom is the split b_a of the
fractional B-periods (KNOB). The patch feeds the units the most favourable PHYSICAL split; it cannot exceed the sum rule.
Expected result: nothing fixed at g_s = 0.1065 (U87 needs one node at 42.9 > 1/g_s = 9.39). This is a no-go patch, scored for the record.
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__))); import gs_candidate as C

LABEL = 'CONDITIONAL'
SOURCE = ('hep-th/9905111 eq 3.8 (b_a = 1/|Gamma| point); hep-th/9803015, hep-th/9603167 (fractional-brane couplings sum to the D3 one); '
          'arXiv:1206.5237 eqs (59),(65),(71) and sec 4.3 (f = S + q T_+, D-terms fix tau_+ = b = 0); arXiv:0810.5660 sec 2.1')
# KNOB: B-period split over the six dP3 nodes, chosen to favour U86 (four rank-1 nodes) - the best the sum rule allows.
B_U1, B_3, B_2 = 0.24, 0.02, 0.02
KNOBS = [f'B-period split b_U1 = {B_U1} x4 (rank-1 nodes 0,1,2,4), b_SU3 = {B_3}, b_SU2 = {B_2} (sum = 1)']

def _u87(fn):
    def g(gs_m=0.1065, alpha_G_inv=41.2, **kw):
        out = dict(fn(gs_m=gs_m, alpha_G_inv=alpha_G_inv, **kw))
        node = max(C.alpha_nodes(gs_m, [B_U1]*4 + [B_3, B_2]))   # best single node under the sum rule (< 1/g_s)
        f = out['alpha_needed_inv'] / node
        out.update(alpha_node_inv_literal=node, gauge_gap_factor=f, gs_needed_literal=C.gs_max([out['alpha_needed_inv']]),
                   light_gauge_abs=0.0 if f <= 1.1 else (1.0 if f <= 1.5 else 2.0))
        return out
    return g

def _u86(fn):
    def g(**kw):
        gs = kw.get('gs_m', 0.1065)
        kw['alpha_G_inv'] = C.alpha_nodes(gs, [B_U1]*4 + [B_3, B_2])[0]   # rank-1 node coupling, not the unified 41.2
        return fn(**kw)
    return g

PATCH = {'U87': _u87, 'U86': _u86}

def SELFCHECK():
    return C.selfcheck()[0]
