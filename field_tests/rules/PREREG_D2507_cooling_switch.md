# PREREG D2507 — the "binding as it cools" switch: the volume hold turns on when the Hubble rate falls below a binding scale (locked before running)
Model: D2504's (tools/bridge/arrival_d2504.py: two-field, copy push on, h = 0.1, spline to y = 0.75, integrated past the end of inflation), with ONE change: the hold's switch is the
ENERGY SCALE, not the field's position: W = (1 + tanh(ln(H_b / H0) / w)) / 2, H0^2 = V_nohold / (3 - eps) (the Hubble rate without the hold term; avoids an implicit loop),
w = 0.5, and H_b fixed BEFORE running as 0.3 x the Hubble rate at the end of inflation of the same model with the hold off (computed in a first pass with W = 0, recorded).
Why this is not D2418 again (disclosed): during inflation H depends only on the rolling field, so an H-switch there is a position switch; the difference is AFTER inflation, where H keeps
falling (kinetic redshift) even if the shape stalls — exactly where D2504 failed.
Measured at N_end + 6: size miss s/s* - 1; leftover = (1/2) H0^2 p_s^2 + W K (s - s*)^2 + h (F_T(s) - F_T(s*)) in plateau units; max of W over the inflation part (must be ~0).
Rule: PASS if |miss| < 1% AND leftover < 1 AND max W during inflation < 1e-2; FAIL otherwise; VOID on a crash. (The shape's settling is reported, not required — the point is the size.)
Disclosed expectation: PASS is plausible (the hold comes on within ~0.4 e-folds after the end, before the size slides far); D2504 showed the size starts at 3.66 and slides.
One run. Script tools/bridge/cooling_d2507.py.
