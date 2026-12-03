# RESULT C434 FOLDIN - unknown physics folded into every failing node (PREREG_C434_FOLDIN + DEVIATIONS D1-D3)
Engine cubemind_jobs/wheels/fold_in.py (`python wheel.py fold`, `python wheel.py fold theory "lhs = rhs"`). 101 points (lead + 51 real flux vacua + 49-point grid),
exact sieve evaluations, 25 s. Teeth 6/6: planted laws recovered; quadratized cubic exact (< 1e-10); positive control 'Vol = c W0 g_s^-1/2 e^(a/g_s)' recovers the
engine's LVS volume exactly (rel 1.5e-15, a = 1.23581, c = 0.052938; it predicts the C432 volume gear -1/2 - a/g_s = -12.10, measured -12.1); negative control
'Vol = c W0^k' rejected (BIC +89 vs cubic -1804); sieve vs field light parity 151/151. Full table: cubemind_jobs/wheels/FOLD_IN.md.
1. Of 36 failing lights (scored OUT/EDGE): 17 CONST (exact constants - the node is blind to the centre: all 6 flavour, both dark-energy-thread, extra radiation 21.3 sigma,
   moduli axion DR 21.2 sigma, Li-7 7.8 sigma, IGMF, O3 poles, vac point, sound, neutron beam), 11 DISCRETE (no margin; must be recast as a continuous quantity before
   they can be folded), 8 LAW (scale with the centre).
2. The 8 laws split into two camps along g_s (zero crossings at the lead's W0; all outside the sampled g_s range 0.095-0.145, so extrapolated):
   want SMALLER g_s: gauge_abs 0.0256, leptogenesis 0.030, relic_pion 0.038, hypercharge_D7 0.087 (also IN at real vacua g_s 0.139-0.141);
   want LARGER g_s: lvs_barrier 0.153, vac_budget 0.536, sin2w 0.96. (S8 moves by 2e-6 only: effectively constant.)
   gauge_abs and vac_budget are EXACT log laws (slopes +1.000 and -1.000 in ln g_s), so their crossings are not fit extrapolations: the gauge light needs g_s <= 0.0256,
   the vacuum budget needs g_s >= 0.536 - a factor 21 apart. No single g_s can hold both: a proven structural contradiction in the current formulas.
3. Reading: 28 of 36 failing lights do not depend on the centre at all; the fix for them is a term inside their own formulas (sizes given by the CONST offsets). The other 8
   pull g_s both ways. Together with C433, this pins the next work to the node formulas themselves, not to scales, wiring or dials.
LABELS: laws and offsets are candidate corrections (specs), never derived physics. No master, light, threshold or data change.
