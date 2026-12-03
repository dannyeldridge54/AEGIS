# PREREG C429 DFLAT - can a D7 flux D-term pin the hypercharge cycle at tau_Y ~ 84? (written 3 Dec 2026 18:52Z, before the run; Danny 12:05 "Go")
C210 found a divisor of the needed size is AVAILABLE on a723:x2 (non-discriminating; caveat: sampler left the Kahler cone). Here, with the cone enforced:
Kahler points j (13-dim, ring cache a723d5aa1c7b_x2) with every Mori row CURVE_ROWS.j > 0, rescaled to Vol 6.74e4 (the lead). tau_i = (1/2) Ke_ijk J^j J^k.
For each divisor Y with tau_Y > 0 on the whole sample and each D7 flux f (integer, support on 1-2 divisor classes, entries in {-2..2}), the FI term
xi_Y(f) = Ke_Yjk J^j f^k; the D-flat condition xi = 0 is met along the sample if xi changes sign among points with tau_Y in [79, 89] * 0.25/c^2, c = 1/2.
OUTPUT: per divisor, the number of fluxes whose D-flat locus crosses the window, and the number of Kahler moduli still free after Vol, tau_s and the D-term.
VERDICT: DERIVED if exactly one (Y, f) crosses and it leaves no free modulus touching tau_Y; NON-UNIQUE if several cross; BLOCKED if none.
