# PREREG D2636 — open UFE goalposts on the Potter's Wheel, each with a three-vector compass (Danny 20:05)
Board: aegis_engine/runs/ufe_open_board.py (wheel_engine Board).
Grid: m3/2 in {2.72e12, 1e13, 1e14, 9.93e14} x delta in {0.01, 0.02, 0.05}; T_rh in {3.7e8, 5e8, 8.9e8} for U11.
Compass per wheel (median vote):
 TRIANGULATED if the spread is <= the stated tolerance; SPLIT otherwise. A split is reported with its outlier named, never resolved by hand.
| Wheel | V1 | V2 | V3 | tolerance |
|---|---|---|---|---|
| U8 g_s | aegis_engine constants (1.1547) | four_engine GS = 1/sin(pi/3) | wheels board (0.23) | 1% |
| U9 W0 | at the U8 median g_s | — | — | (output) |
| U10 Delta N_mod | D2626 closed form | decays engine (full ODE) | D2621 linear 1.65 s | 5% |
| U19 Y_p, D/H at dN_total = 0.134 D^(-4/3) + Delta N_mod, omega_b 0.02237 | PRIMAT 2021 table | PArthENoPE 880.2 table | four_engine BBN pulls (converted to IN/EDGE/OUT) | Y_p 0.5%, D/H 3%; lights agree |
| U11 Br_min | closed form at M1 = m_inf/2 | D2616 locked table (log-interp) | numerical minimum over M1 | 2% |
| U14 alpha_s | record: 1 vector-like pair 0.1177 | record: 3 pairs 0.1185 | record: D2339 best fit 0.1175 | light vs PDG 0.1180 +- 0.0009 |
| U13 m_h, U21 one fold | empty wheels (OPEN); the board names what each needs | | | |
Lights:
 - Y_p vs 0.245 +- 0.003 (PDG);
 - D/H vs (2.547 +- 0.025)e-5 (PDG), with the BBN theory error from PRIMAT added in quadrature;
 - Delta N_eff total vs <= 0.30 (allowance, as used in D2623);
 - Br_min <= 1 = feasible.
Output: field_tests/results/d2636_ufe_open_board.json; the board is saved for CubeMind.
U11 and U14 vectors are record lookups and formulas, labelled as such. No new physics is claimed from lookups.
