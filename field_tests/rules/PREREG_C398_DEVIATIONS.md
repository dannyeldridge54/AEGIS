# C398 deviations
D1 (R3 bug, found by its own output): first run used chi(O_D) = (D^3 + c2.D)/12 and kept 0 hosts. Checked on a723 (known dP3 divisors): the
correct CY formula is chi(O_D) = (2 D^3 + c2.D)/12 (K_D = D|_D, chi_top = c2.D + D^3). Fixed and rerun: 77 -> 66.
D2 (added gate, pattern-led per Danny 13:11): R3b keeps hosts with >= 1 dP3 divisor (the board's visible quiver point), before R4.
D3 (R5 tadpole operator): tau's imaginary unit realised by the Gauss-sum operator T = sum_u chi_D(u) X^u on the Omega-isotypic sublattice,
with the built-in checks T^2 = g^2 (T realises sqrt(-D)) and a definite tadpole form (ISD); a723 is run as the negative control (not induced).
D4 (screen correction, found by R5 on 7a634b246249): the weights-only test reads Omega's partners mod d; that equals the true Galois orbit only at
Fermat-type points. At chain points Omega's character order on G_max can differ (7a63: 70 vs d = 15; a723: 20 vs 30). The decisive test is per
symmetric point on the true orbit (host_scan2: omega_order, forbidden set from the Milnor ring). R5 now re-scans the 14 surviving (host, flip)
pairs point by point and presses only W0-direct points; the press takes its CM character from that point's own orbit.
PREDICTION (written before the run, 15:2x): ee57c8774a1b P5: q_min = phi(12)*12/2 = 24; N*g_s = 24/sqrt|disc|
