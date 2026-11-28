# PREREG D2313 — One consolidated direction test: which change does the data actually ask for? (locked 28 Nov 2026 before running)
Danny 11:36: run a single consolidated test that gathers as much as possible so we know which way it is pointing. Method (standard in global fits):
one likelihood over all scored terms; for each candidate change, the gain in ln L minus a fixed price per added dial.
Scoreboard: the 13 terms of bloom_data.json through rings.one_pass (engine as is). Price per added dial: (1/2) ln N with N = 13 + 8 = 21 -> 1.522.
Baseline: ADOPTED (C = 1.25e-6, T_R = 8.94e8, s_m32 = 1), Btilde = 0.
Part 1 — where the misfit sits: each term's -z^2/2 at baseline, and its share of the total.
Part 2 — candidate changes, each scored as net = (ln L_new - ln L_base) - 1.522 x (dials added):
 a. Btilde free, scan -8..+2 step 0.02 (+1 dial)
 b. s_m32 free, scan 0.5..2.0 in 61 log steps (+1 dial)
 c. Btilde and s_m32 both free (grid of a x 21 steps of b) (+2 dials)
 d. tilt C at 8.0e-7, 1.0e-6, 1.25e-6, 1.5e-6 (0 dials added; C is already a fitted dial — sensitivity only)
 e. T_R at 3.7e8 vs 8.94e8 (0 dials; sensitivity only)
 f. hypothetical perfect theta12 (pull set to 0) (+1 dial) — the D2290 "small neutrino offset" idea
Rule fixed now: a change is WORTH IT if net > +1 (roughly 4:1 odds after the price), NOT WORTH IT if net < 0, MARGINAL between. The direction is the
WORTH-IT change with the largest net. If none is worth it, the verdict is "the scoreboard does not point anywhere; remaining problems are structural".
One run. Output field_tests/results/d2313_direction.json. Fixes only via DEVIATIONS.
