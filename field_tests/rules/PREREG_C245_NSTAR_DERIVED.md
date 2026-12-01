# PREREG C245 — N* derived for the blow-up branch (referee 4: n_s depends on the fixed N* = 55)

Locked 2026-12-01.

## Rule
For inflation == 'blowup', N* comes from the repo's own matching equation (tools/serapis_calc/nstar.py; Planck 2018 X eq. 47 form, w = 0 between the end of inflation and reheating):
- N* = 67 − ln(k/a0H0) + ¼ ln(V*²/(M_P⁴ ρ_end)) + 1/12 ln(ρ_th/ρ_end) − 1/12 ln g*;
- k = 0.05 Mpc⁻¹; V*/V_end = 1 (the blow-up plateau is flat to 1e-12);
- r is evaluated at a first-guess N* = 55, then N* is iterated once with that r;
- T_R is T_rh from the C234 rule (m_inf = 2 m32 ln(M_P/m32), κ dial). It is computed in the branch from m32 = √(g_s/8π) W0 M_P/Vol, the same thread the field uses.

The blowup.observables call then uses this N*. The derived N* is reported (infl_Nstar) and read by U4.

## Light rules
Unchanged: U4 n_s against the registry 0.9728 ± 0.0029 (2σ / 3σ ladder), COBE ln 3 / ln 10.
