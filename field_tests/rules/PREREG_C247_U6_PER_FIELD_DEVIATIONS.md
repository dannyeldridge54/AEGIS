# C247 deviations

## D1 (2026-12-01 06:10 CT): the control failed on interpolation, so the grid is densified
- **What failed.** The locked control: the new U6 at the old point reproduces the old values within 2%.
  - m32 = 1e14: +0.22%.
  - m32 = 1e13: +3.9%. FAIL.
- **Why.** The table row computed AT the old point is exact; control_old_point equals the D2616 rows to all digits. The 3.9% is the log-mu interpolation between the 20 locked rows, below mu ≈ 0.06. In that range D2616's S1 clamp makes delta_max(mu) bumpy.
- **Remedy.** Add the log-midpoint between every pair of neighbouring rows with mu < 0.1, computed with the same D2616 loop (the dmax function, unchanged). This halves the spacing where the curve bends.
- **What does not change.** The control and its 2% tolerance; the interpolation method (linear in log mu).
- **If it still fails,** U6 stays on the old m32 table and C247 is reported as not closed.

## D1 outcome (06:22 CT): C247 not closed, U6 back on the old m32 table
- **Result.** After densifying, the control still fails: dev at m32 = 1e13 is +3.2%. There is a table row at mu = 0.00513, right next to the control's 0.00507, and it sits one step higher.
- **Cause.** D2616's delta_max loop scans delta on a fixed 120-point log grid and keeps the last delta that passes. Its answers are therefore quantised in steps of (0.6/0.005)^(1/119) - 1 = 4.1%. The old pts16 values are quantised the same way.
- **The real error.** The locked 2% tolerance is smaller than the method's own resolution. That is an error in this prereg, not in the table.
- **Applied, as locked.** U6 reads the old m32 table again and c_u6 is removed from the controls list. The mu table is kept.
- **Next (needs its own prereg).** Refine the delta scan with a bisection past the last passing step, and set the control tolerance to the old values' own quantum (±4.1%). Or: keep the quantised loop and require the control to land on the same step.
