# PREREG C427 B1 - perturbative flavour route at the dP3 point (G48/G32/G21)

Written 2 Dec 2026 20:50 CST, before the engine stage runs. Disclosure: an exploratory run (same method, seeds 5 and 1) was looked at
before this lock: m1 = 0 and m2/m3 >= 0.20 over 576 tilings. The lock fixes the method and the pass test so the engine run is the record.

Method (engine stage B1, ufe_derive.py):
- 18-field dP3 quiver (dimer.dp3), every tiling that passes the face rule; C^3/Z3 control must give (0, 1, 1) first.
- SM assignment C122: Q = c3_k, H = a_i3, right quarks b_i_al; the other colour-neutral bifundamentals a_i4 take generic vevs w (flavons).
- Full coloured fermion mass matrix rows (c3_k, c4_k), columns b_i_al; light spectrum = three smallest singular values with |v| << |w|.
- Draws: 4 per tiling (numpy default_rng(427)), plus hierarchical Higgs vevs (1, e, e^2), e = 1e-1..1e-3, and hierarchical flavons.
- Higher-order holomorphic terms: every gauge-invariant operator is a product of (a, b, c) triples (tripartite quiver), so any term beyond
  cubic that is bilinear in quarks carries a coloured vev -> no new quark mass term. Checked by enumerating cycles to length 9.

Targets (G48): m2/m3 = 3.6e-3 (up, m_c/m_t), 1.9e-2 (down, m_s/m_b); m1 != 0.

Pass test: PASS if min over all draws of m2/m3 <= 3 x target for both sectors AND max m1/m3 > 1e-8.
FAIL (perturbative route closed) otherwise; then the stage reports the suppression a non-perturbative (E3) or Kahler route must supply,
tau_needed = ln(min_ratio / target) / (2 pi), next to tau_s of the solved vacuum (LVS), labelled ESTIMATE.
