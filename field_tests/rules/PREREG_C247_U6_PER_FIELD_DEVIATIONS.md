# C247 deviations

## D1 (2026-12-01 06:10 CT): the control failed on interpolation, so the grid is densified
- **What failed.** The locked control: the new U6 at the old point reproduces the old values within 2%.
  - m32 = 1e14: +0.22%.
  - m32 = 1e13: +3.9%. FAIL.
- **Why.** The table row computed AT the old point is exact; control_old_point equals the D2616 rows to all digits. The 3.9% is the log-mu interpolation between the 20 locked rows, below mu ≈ 0.06. In that range D2616's S1 clamp makes delta_max(mu) bumpy.
- **Remedy.** Add the log-midpoint between every pair of neighbouring rows with mu < 0.1, computed with the same D2616 loop (the dmax function, unchanged). This halves the spacing where the curve bends.
- **What does not change.** The control and its 2% tolerance; the interpolation method (linear in log mu).
- **If it still fails,** U6 stays on the old m32 table and C247 is reported as not closed.
