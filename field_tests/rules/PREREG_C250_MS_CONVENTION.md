# PREREG C250: one string-scale convention for the whole engine (locked 2026-12-01 before any change)

## Problem
The engine computes the string scale two ways on the same volume:
- u9win (U9w) uses M_s = g_s^{1/4} M_P / sqrt(4 pi V);
- about 14 other sites use M_s = M_P / sqrt(Vol).

On the candidates (g_s 0.084–0.12) the two differ by a factor of about 6.

## Rule (locked)
- **Volume.** Vol is the Einstein-frame volume in string units, the V of the LVS closure (field.py dP3 branch).
- **String scale.** M_s = g_s^{1/4} M_P / sqrt(4 pi Vol), with M_P = 2.435e18 GeV (reduced).
  - Source: Aparicio et al., arXiv:1409.1931, eq. (1.1). It matches the form u9win already uses.
- **KK scale.** M_KK = M_s / Vol^{1/6}.
- **PS-unification branch (field.py, Vol set from the unification scale).** The inversion becomes Vol = sqrt(g_s) M_P^2 / (4 pi M_s^2). M_s stays the unification scale.
- **Implementation.** One helper module, scales.py (MS, MKK, VOL_from_MS). Every site below uses it, and each unit that needs it gets g_s as the input gs_m.

## Sites changed
- **field.py:** strings() dP3 branch (M_s_in, M_PS, Ms_), the unify branch (Vol), the fixed-Vol branch, the AD heavy-partner M_N "at M_s" (C156 A2), and the AD cutoff _Mcut (C215 D1).
- **live_board.py:**
  - M_s and M_KK: u12t MX, u12h _MX, u22 Ms/Mkk, u23 MV, u25 Ms, u28 Ms, u36 Ms, u37 Ms, u38 Ms;
  - u9win switches to the helper, which gives the same numbers.

## Sites deliberately NOT changed (different physics, not M_s)
- m32/sqrt(Vol): the sequestered mu or seesaw scale in field.py (y_nu, nu knobs) and in u40 and u41. These are their own LVS scalings.
- m32 = sqrt(g_s/8pi) W0 M_P/Vol. The m32 prefactor convention is a separate open item (1409.1931 eq. 1.3 uses a different Kähler normalisation). It is NOT touched here.

## Controls (must pass, or the change is reverted)
1. scales.MS(Vol=1e4, gs=0.1) = 0.1^{0.25} * 2.435e18 / sqrt(4 pi 1e4), computed independently by hand, agrees to 1e-12.
2. u9win_control still passes (the old fold-point edges, within 2%).
3. E21 positive control PASS; controls.py all pass; teeth pass.

## What is reported
1. The light flips per candidate (mirror, one-host, one-host blow-up) from the switch alone, at unchanged dials, before any refit.
2. Then one composer refit per candidate (C251, same procedure as before), with the final lights.

No dial is turned to rescue a light during the switch. A light that goes OUT stays reported as OUT.
