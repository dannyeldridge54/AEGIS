# PREREG D2304 — Ground-up pass, layers 0-2: independent recheck of the foundation with the Bridge Engine's own E_{3/2} code (locked 28 Nov 2026 before running)
Danny 10:58: pause the loop; lens and fit the structure from the ground up with everything learned and every tool. This lock covers the layers that can be
recomputed independently today. Code: tools/bridge/ground.py using bridge.E32 (series, 12 terms; validated in K7). Central finite differences, step h = 1e-4.
- G1 critical points: |y grad E|/E at rho = (1/2, sqrt3/2) and at i. PASS if both < 1e-6.
- G2 shape of E at the points: a = y^2 E_xx/E, b = y^2 E_yy/E. PASS if at rho a and b both equal s(s-1)/2 = 0.375 within 1e-4 (round bowl), and at i
  they equal -0.2196 and +0.9696 within 1e-3 (saddle; D2261).
- G3 Laplace identity y^2 (E_xx + E_yy) = (3/4) E at tau = 0.3+1.1i, 0.1+2.0i, 0.45+0.95i. PASS if relative error < 1e-5 at all three.
- G4 plateau: V0 = (4/9) y^2 |grad ln E|^2. PASS if V0(x=1/2, y=1000) = 1 - c/y^2 with c within 0.5% of 16 zeta(2)/(3 zeta(3)) = 7.2983, using the zero-mode
  part only at y = 1000 (instantons negligible) AND V0 < 1e-10 at rho and at i.
- G5 masses: eigenvalues of H = y^2 Hess(V0) at rho and i. PASS if the two eigenvalues at rho agree within 1e-3 relative (isotropic) and the ratio of the two
  at i is within 1% of 19.5 (both D2271: 1.671/0.0857 and v4: 3.76/0.193 give 19.5). Report the raw values and their ratio to D2271's numbers (1/4; 0.0857, 1.671).
- G6 inflation observables from the existing chain (rings.one_pass): report n_s, r, running and their pulls; PASS if all three within 2 sigma / below the bound.
One run; fixes only via DEVIATIONS. Layers 3+ (which field, forces, flavour, dark sector, bottom-up pier) are assessed in the D-note from already-locked
results (K1-K10) and carry the labels SOLID / CONDITIONAL / ASSUMED / FAILED; no new computation for them here.
