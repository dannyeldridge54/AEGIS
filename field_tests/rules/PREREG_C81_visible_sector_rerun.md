# PREREG C81 — visible-sector rerun with the corrected O7 index (locked before computing; 30 Nov 2026)
Reason: D2629. The fold wheel's I_S/I_A used 1/2 int D_a D_O7 F; the published control (0811.2936 Sec. 5) needs coefficient 1. All I_S/I_A verdicts C58–C80 suspended.

## Engine
- Index: fold_wheel.sa_index, I_S = -1/2 I_a'a - int D_a D_O7 F, I_A = -1/2 I_a'a + int D_a D_O7 F (O7C = 1), sigma-invariant divisors.
- Gate E21: every run script asserts fold_wheel.positive_control()['PASS'] (0811.2936: I_A = -2, I_S = 0 on D5 and D8) before any physics. A failed control = no verdict.
- Seam: c64_validate.py must report "all match: True".

## Rerun set (fixed now)
R1 467f, PS on the k = 0 copies (C61e): stacks on copies, check D_a.D_O7 = 0 and D_a.sigma(D_a) = 0 (then the index change cannot act). Pass = the C61e model stands.
R2 467f, U(5) on invariant big divisors D2, D4, D5, D7 (C61c/d): three 10s (I_A = -+3) with I_S = 0, FW flux |c| <= 2, F^2 < 0, budget 5(-F^2/2) + bulk <= room 13, D-term in curve cone, D7 tadpole effective.
R3 467f and f3bb, PS -> SM (C63, C65): the stage-3/4 battery below on each fold's own O7.
R4 Library: all 77 (fold, O7) pairs of the C66 stage-1 screen.

## Stage 3 pass (all required)
U(4)@A (invariant, D7 tadpole for (A,4) effective) x Sp(1)_L@B x Sp(1)_R@C (B, C spin in the refined ring, B|_B = B|_C = 0);
(A,B,C) tadpole effective; B-C meet; A-C breaking curve (>= 2 P1 with integral, mixed-sign per-component degrees, or genus >= 2);
F = D_A/2 + L - B, L on A's refined lattice, |c| <= 2; I_S = 0; n_L = +-3, n_R = -+3; F^2 < 0; 4(-F^2/2) + bulk <= room; D-term of A in the curve cone.
Search limits: |c| <= 2; all B-field classes; internal alarm 6600 s per pair. A timeout is reported as OPEN, never as a fail.

## Stage 4 pass (all required)
W = 8 D_O7 - 8A - 2B - 2C effective with W.D_O7 even; Whitney flux (sigma-odd copy classes, |c| <= 2, step 1/2) cancels I_AW with int_W F_W^2 <= 0 and total <= room;
SU(4) anomaly 2 n_L + 2 n_R = 0; I_S = 0 (re-checked with sa_index).

## Reading
Any stage-4 pass = a candidate SM-reachable visible sector (still needs the c_H wheel). 0 passes with 0 OPEN = library closed under this battery. Changes after this lock go to PREREG_C81_visible_sector_rerun_DEVIATIONS.md.
