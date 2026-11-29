# PREREG D2398 — container test on the rank-three 3/2 function (coupling and size in ONE lattice) — locked 29 Nov 2026 00:55Z, before any run

**Why.** D2397: in eight dimensions coupling and one torus's size share ONE order-3/2 function on a rank-three lattice. D2394/D2395 used a second copy on the size's own lattice. This run tests the joint object.

**Object.** Z(M,s) = sum over nonzero integer m of (m^T M m)^(-s), M positive, det M = 1. At s = 3/2 it has a pole with M-independent residue; the finite part is
E0(M) = 2 pi [ R(M) + ln pi - psi(3/2) ],  R(M) = -2/3 + sum' G(3/2, pi m M m) + sum' G(0, pi m M^-1 m),  G(s,x) = x^-s Gamma(s,x)
(standard theta-split of the Epstein zeta; derived by hand here, checked in the run by Q1). The additive constant is scheme-dependent: E_c = E0 + c. c = 0 is the headline; c = -5, +5, +20 reported as sensitivity. Where E_c <= 0 the logarithm is undefined: reported as "undefined", not patched.
**Slice.** M = diag( nu^(1/3) M_tau , nu^(-2/3) ), M_tau = (1/y)[[1,x],[x,x^2+y^2]], t = ln nu. Other axions zero. I do NOT claim which power of volume and coupling nu is (convention not checked); "size direction" means t.
**Potential.** F = (4/9) [ y^2 ((d_x lnE)^2 + (d_y lnE)^2) + 3 (d_t lnE)^2 ]  (invariant metric of the coset restricted to the slice: (dx^2+dy^2)/y^2 + dt^2/3; normalised as in the rank-two case).
**Checks and questions (fixed now).**
- Q1 sanity: E0 unchanged (|diff| < 1e-8) under two integer changes of basis (a permutation of axes; m1 -> m1 + m3) at a generic M; and E0 nu^(1/2) / E(tau,3/2) -> 1 within 2% at t = -6, tau = i... direction disclosed as either sign of t (whichever limit the m3 = 0 sublattice dominates; reported).
- Q2 end state: on the lines tau = rho and tau = i, scan t in [-8, 8]: list zeros of F (where d_t lnE = 0), with the second derivative of F in t there. HELD-AT-KNOT = at least one zero with positive curvature on the rho line.
- Q3 ends: F at t = -8 and +8 on both lines; does F approach its end values from below or above (sign of dF/dt at |t| = 6).
- Q4 plateau: at x = 0 and x = 1/2, y = 5 and 10, t = t_rho* (the zero found in Q2, else 0): F, the coupling-direction slope S_y = y d_y ln F, the size-direction slope S_t = sqrt(3) d_t ln F.
**Verdict rule.** PASS = HELD-AT-KNOT and |S_t| <= |S_y| at both y on both lines (the size does not run faster than the coupling on the plateau) and F at both t-ends >= F at the zero. CONDITIONAL = HELD-AT-KNOT but |S_t| > |S_y| somewhere (two-field roll: the plateau and r must be recomputed with the size moving). FAIL = no held zero on the rho line, or E undefined at the knot for c = 0.
**Disclosed before the run (by hand).** At large y with t fixed, lnE ~ (3/2) ln y - t/2 if the m3 = 0 sublattice dominates, so F -> (4/9)(9/4 + 3/4) = 4/3, not 1, and the t-slope of F tends to zero like the y-slope: I expect CONDITIONAL, with a plateau level 4/3 in these units. The pole (edge of convergence) and the constant c were not anticipated in D2397.
**One run.** tools/bridge/rank3_container.py -> field_tests/results/d2398_rank3_container.json. Fixes only via DEVIATIONS written first.
