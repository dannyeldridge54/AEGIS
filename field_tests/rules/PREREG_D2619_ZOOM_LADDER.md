# PREREG D2619 — zoom ladder: find the two connection points (release / capture) at each scale and test whether the gap between them carries the observable; stop at the first scale where it does not
Locked 29 Nov 2026 before computing (Danny 13:50: "keep zooming in and out until you cannot find the connection or the point where it's being measured in real time").
Principle being tested: at every layer a transition has a release point and a capture point, each a rate equality (force/heat balance; curvature/twist = m vs H; Gamma vs H), and the observable is set by the gap.
Z-in (release, D2618 engine): residual r(delta, mu) at mu in {0.0566, 0.3, 0.94} (D2614 S1 curve) vs the gap g = N_capture - N_release (N_release = force crossing X1, N_capture = curvature crossing X2, computed for
 delta = 0.1 at each mu). Test: does r(0.1, mu)/r(0.1, 0.0566) - 1 track g? Pass (CONNECTED) if the ratio changes monotonically with g across the three mu AND the ratio's change exceeds the S4 noise (3%).
 Null: r independent of mu (already seen for mu << 1, D2605/D2614).
Z-mid (modulus decay, package decays): release = start of modulus oscillation as matter (phase-2 start), capture = decay (Gamma_phi = H). Gap g = ln(a_dec/a_start). Test: dilution D and Delta N_eff vs r e^{g}
 (sub-dominant: Delta N_eff - 0.134 ∝ r e^{g} Br_a). Pass if (Delta N_eff - 0.134)/(r e^{g}) is constant to 10% across m3/2 in {2.7e12, 1e13, 1e14, 9.9e14} at delta = 0.01 (D2616 rows recomputed).
Z-out (inflation -> reheating): release = end of inflation, capture = reheating (Gamma_inf = H). Gap N_reh = (2/3) ln(H_end/Gamma_inf), H_end = H_inf. Shift of the pivot e-folds Delta N* = -N_reh/4 (matter-like reheating),
 Delta n_s ~ -2 Delta N*/N*^2 ... report and compare with how v6's N* = 50.3 (row I11) was set (record check, not a new fit).
Stop rule: the first scale that fails is where the ladder ends; report it.
