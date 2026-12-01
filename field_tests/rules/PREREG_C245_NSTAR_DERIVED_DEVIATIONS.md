# C245 deviations

## D1 (2026-12-01 06:15 CT, referee on C245): N* is solved self-consistently
- **Before.** N* came from one pass: r was taken at N = 55, then N* = Nstar(r, T_rh).
- **Now.** Iterate N_{k+1} = Nstar(r(N_k), T_rh), starting from 55, until |ΔN| < 0.05 (at most 8 steps). If it does not converge, the last value is used and infl_Nstar_converged = 0.
- **Why.** The matching equation is defined at the N* that r is evaluated at. One pass is only the first step of that. N* enters through ln r, so the iteration converges in a few steps.
- **Unchanged.** The matching equation (tools/serapis_calc/nstar.py), T_rh, the n_s data and the light thresholds.
- Whatever moves is reported as is. No dial is turned in response.
