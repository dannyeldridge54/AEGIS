# PREREG C217 — the AD route on the board, with a two-sided tuning light (amends C211/C215)

Locked 2026-12-01.

## Assumption dial
AD_flat_n is the AD flat direction's lift order:
- 4 = L·H_u (adgen as before);
- 6 = u^c d^c d^c (C215);
- 8 = PS u^c d^c d^c ν^c_H with matter parity (C216).

Settings: one-host 6, mirror 8. These are the lowest valid D-flat directions found for each spectrum; stated as an assumption, listed with the others.

## Yield
- n = 4: the adgen FHY route.
- n > 4: the C215 formula. Y1 = Y(δ = 1), using T_R = min(T_rh, T_d).
- δ_needed = 8.7e-11 / Y1.

## New light: U36 asymmetry_tuning
P_win is the chance a uniform random phase gives |sin δ| within ×2 of δ_needed (enough, and not more than 2× too much):
- P_win = (2/π)[asin(min(2δ_needed, 1)) − asin(min(δ_needed/2, 1))].

Light:
- IN if P_win ≥ 10%;
- EDGE if P_win ≥ 1%;
- OUT otherwise (this includes δ_needed/2 > 1, i.e. not enough at any phase).

The old U36 matter_asymmetry light is kept as is. The 'alternatives' rule makes the new light carry the observable's vote: baryon_asymmetry gains U36:asymmetry_tuning.
