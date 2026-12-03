# C434 FOLDIN deviations (written before any real-data scoring; only the synthetic teeth had run)
D1. T1 as locked planted 1 + 2 z1 - 0.5 z1^2 on z in [-0.2, 0.2] with noise 0.01: the quadratic term moves y by at most 0.02 (~ the noise), so BIC correctly kept
 degree 1 - a weak test design, not a method fault. T1 now plants the same law on z in [-1, 1] (same noise, same 3-sigma rule). Consequence stated in the report:
 on the real points z1 = dln g_s spans only ~[-0.11, +0.16] and z2 ~[-0.64, +0.75], so curvature smaller than (noise / 0.02) per unit z1^2 cannot be detected;
 a degree-0/1 verdict there means "no detectable curvature", not "no curvature".

D2 (after the first real teeth run stopped; no law or theory result had been produced or read):
 T4 as locked used 'Vol = c*W0*exp(a/g_s)', which drops the sqrt(tau_s) prefactor of the LVS volume: it fits to 0.44 % (a = 1.2952 +- 0.0004) but the 10-term cubic
 emulates the narrow range better (BIC -1804 vs -1074). That is the criterion working as designed (only an exact or near-exact theory beats a smooth emulator over a
 narrow range), with a wrong control. T4 now uses the leading-order LVS form 'Vol = c*W0*g_s**(-1/2)*exp(a/g_s)' (tau_s ~ 1/g_s); same pass rule (rel < 5 %, beats the cubic).
 T6 as locked expected 25 OUT from the sieve core; the core's official score (lungs.score: dedupe = worst of a group, U65 reference lens excluded) differs from the
 plain field count by construction. T6 now: light-by-light parity of Core.evaluate vs field.spin_field at the lead on every common light (the C432-style check);
 the scored counts are reported as they come.

D3 (post-hoc, found on reading the first real output; disclosed): margins that are constant to machine precision (spread ~1e-16) gave degenerate BIC (log of rounding
 noise) and were mislabelled LAW deg 1/3. Guard: spread < 1e-9 x max(1, |mean|) -> class CONST (the node does not see the centre at all; an exact offset). OFFSET stays
 for BIC-chosen degree 0 with real scatter. Added reporting (no new scoring): for every LAW, the zero crossing m(z1, z2 = 0) = 0 along g_s at the lead's W0 (real root of the
 fitted polynomial nearest z1 = 0; pull kind: |m| = 2), given as g_s* = g_s,lead e^{z1*}; flagged EXTRAPOLATED when z1* is outside the sampled range of z1.
