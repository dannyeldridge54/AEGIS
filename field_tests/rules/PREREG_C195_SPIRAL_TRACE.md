# PREREG C195 — trace the strings as a spiral: gold, silver and the vortex cycle (Danny 21:37-21:38; locked 2026-11-30)

Trace: the field's scale chain along its strings, outermost to innermost:
M_P -> M_s -> m32 -> M_soft -> T_rh -> v (246) -> Lambda_QCD -> m_e -> T_rec (0.26 eV) -> T0 (CMB today).
Each value comes from field.wire on the candidate (registry for v, Lambda_QCD, m_e, T_rec, T0).

A geometric ladder is a logarithmic spiral. Each step k has a log-ratio L_k = ln(S_k / S_{k+1}).

Tests (both candidates):
- (G) GOLD: n_k = L_k / ln(phi), phi = 1.618... Score = fraction of steps with n_k within 0.1 of an integer.
- (S) SILVER: the same with delta_S = 1 + sqrt(2).
- (V) VORTEX: for steps with integer-near n_k (from G or S), is n_k mod 9 in the doubling cycle {1, 2, 4, 8, 7, 5} or on the {3, 6, 9} axis? Report the counts.

Comparison: 20,000 random chains with the same endpoints (M_P and T0) and the same number of steps, cut at log-uniform random points. A pattern is claimed only if the real score beats the 95th percentile.

The field's own pitch (reported): sqrt(Vol), the LVS step M_P -> M_s -> m32. Report log_phi and log_deltaS of it.

Positive control: a planted chain stepping by exactly phi^7 and phi^11 must score 1.0 on G and beat the random chains.
