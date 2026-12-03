"""C430 U87 (PREREG_C430_GAUGEABS): absolute gauge coupling at the dP3 quiver point vs SM couplings run to M_s (agent NC)."""
def u87(gs_m=0.1065, alpha_G_inv=41.2):
    sym = 1/(6*gs_m); lit = 1/gs_m; need = alpha_G_inv if alpha_G_inv and alpha_G_inv == alpha_G_inv else 41.2
    f = need/lit
    light = 0.0 if f <= 1.1 else (1.0 if f <= 1.5 else 2.0)
    return dict(alpha_node_inv_sym=sym, alpha_node_inv_literal=lit, alpha_needed_inv=need, gauge_gap_factor=f, gs_needed_literal=1/need, light_gauge_abs=light)
