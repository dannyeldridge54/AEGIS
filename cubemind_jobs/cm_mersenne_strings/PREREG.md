# PREREG cm_mersenne_strings (29 Nov 2026; hypotheses H-D2558, H-D2570, H-D2578)
Locked before the job is queued. Pure Python.
Statement (a number-theory fact, checked here, not assumed): for odd p, M_p = 2^p - 1 is = 1 (mod 3) and = 3 (mod 4). So every Mersenne prime M_p (p odd) is the norm of a PRIME STRING on the
rho lattice (Eisenstein: m^2 + mn + n^2 = M_p has solutions), and is NEVER the norm of a string on the i lattice (m^2 + n^2 = M_p has none). M_2 = 3 is the special (ramified) prime at rho,
also not a sum of two squares.
Check: for the known Mersenne exponents p in {2, 3, 5, 7, 13, 17, 19, 31}: search all (m, n) with m^2 + mn + n^2 = M_p (n >= 0) and all m^2 + n^2 = M_p; count solutions (the full count
including signs/units: 12 for a split prime at rho, 6 for the ramified 3, 0 at i).
Pass rules: (1) every M_p (p odd) has exactly 12 solutions at rho; (2) M_2 = 3 has 6 at rho; (3) zero solutions at i for all eight. Also reported: one representative string (m, n) for each.
