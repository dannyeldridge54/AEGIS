# Prize-equation suite: the sieve on the seven Millennium Prize problems

Run by `python -m sieve.tests --prize` (test T9), or one at a time with the agent: `{"verb": "explore", "lens": "riemann"}`.

**Read this first:** every result here is a computation the engine can do and check: known solutions, numerical evidence up to a limit, toy models, or bookkeeping. **None of it proves or disproves any prize problem.** Each line carries its label.

## Riemann hypothesis
| check | result | label | value |
|---|---|---|---|
| series vs Euler prime product at s = 2 (both must equal pi^2/6) | PASS | computed | {'series': 1.6449330668487263, 'product': 1.6449339553686277, 'exact': 1.6449340668482264} |
| functional equation xi(s) = xi(1-s) at 6 random complex s (relative difference) | PASS | computed | 6.289676051020488e-21 |
| zeros up to height T = 200: on the 1/2 line (sign changes of Hardy Z) vs all zeros in the strip (argument principle) | PASS | evidence up to height T (not a proof of RH) | {'T': 200.0, 'on_critical_line': 79, 'all_in_strip': 79} |
| explicit formula: the prime sum psi(x) rebuilt from the zeros, mean error over 100 < x < 1000 | PASS | computed (shows zeros and primes are one structure) | {'x_range': [100.5, 1000.5], 'mean_error_10_zeros': 2.383, 'mean_error_K_zeros': 1.741, 'K': 100} |

## Navier–Stokes existence and smoothness
| check | result | label | value |
|---|---|---|---|
| 2D Taylor-Green vortex: momentum x, y and continuity residuals | PASS | checks a known exact solution | ['0', '0', '0'] |
| 3D ABC (Beltrami) flow decaying as e^(-nu t), pressure -|u|^2/2: residuals | PASS | checks a known exact solution | ['0', '0', '0', '0'] |
| dissection: how much of the x-momentum change is advection vs viscosity (Taylor-Green, t = 0) | PASS | computed | {'nu=0.01': {'advection_share': np.float64(0.976), 'viscous_share': np.float64(0.024)}, 'nu=1.0': {'advection_share': np.float64(0.287), 'viscous_share': np.float64(0.713)}} |
| 3D blow-up question (the prize problem) | PASS | these checks say nothing about global smoothness in 3D | not addressed |

## Yang–Mills existence and mass gap
| check | result | label | value |
|---|---|---|---|
| BPST instanton: F equals its dual (self-dual, so it solves D*F = 0) and matches -4 eta rho^2/(x^2+rho^2)^2, 20 random points | PASS | checks a known classical solution | 2.220446049250313e-16 |
| instanton action (1/4) int F^a F^a = 8 pi^2 (topological charge 1) | PASS | computed | {'S': 78.95683520871486, 'expect': 78.95683520871486} |
| mass-gap toy: transverse-field Ising chain (12 sites), gap vs field h; the exact infinite-chain gap is 2|1-h| | PASS | toy model (not the 4D quantum Yang-Mills gap) | {0.5: {'gap': 1.066, 'infinite_chain': 1.0}, 0.9: {'gap': 0.5342, 'infinite_chain': 0.2}, 1.0: {'gap': 0.1311, 'infinite_chain': 0.0}, 1.1: {'gap': 0.2617, 'infinite_chain': 0.2}, 1.5: {'gap': 1.003, 'infinite_chain': 1. |

## Birch and Swinnerton-Dyer
| check | result | label | value |
|---|---|---|---|
| 32a2 (rank 0): y^2 = x^3 - x: growth of prod N_p/p ~ (log X)^r up to X = 20000 | PASS | evidence for these curves (not a proof of BSD) | {'slope_estimate': -0.11, 'known_rank': 0} |
| 37a1 (rank 1): y^2 + y = x^3 - x: growth of prod N_p/p ~ (log X)^r up to X = 20000 | PASS | evidence for these curves (not a proof of BSD) | {'slope_estimate': 1.03, 'known_rank': 1} |
| 389a1 (rank 2): y^2 + y = x^3 + x^2 - 2x: growth of prod N_p/p ~ (log X)^r up to X = 20000 | PASS | evidence for these curves (not a proof of BSD) | {'slope_estimate': 2.12, 'known_rank': 2} |
| 5077a1 (rank 3): y^2 + y = x^3 - 7x + 6: growth of prod N_p/p ~ (log X)^r up to X = 20000 | PASS | evidence for these curves (not a proof of BSD) | {'slope_estimate': 3.39, 'known_rank': 3} |

## Hodge conjecture
| check | result | label | value |
|---|---|---|---|
| quintic in P4 (h11 1, h21 101, literature values): diamond symmetries and chi = 2(h11 - h21) | PASS | bookkeeping check (the Hodge conjecture itself is not testable numerically) | {'symmetric': True, 'chi': -200, 'chi_formula': -200} |
| mirror quintic (h11 101, h21 1, literature values): diamond symmetries and chi = 2(h11 - h21) | PASS | bookkeeping check (the Hodge conjecture itself is not testable numerically) | {'symmetric': True, 'chi': 200, 'chi_formula': 200} |
| P5[3,3] complete intersection (h11 1, h21 73, literature values): diamond symmetries and chi = 2(h11 - h21) | PASS | bookkeeping check (the Hodge conjecture itself is not testable numerically) | {'symmetric': True, 'chi': -144, 'chi_formula': -144} |

## P vs NP
| check | result | label | value |
|---|---|---|---|
| random 3-SAT, 22 variables: satisfiable fraction and solver work against clause ratio | PASS | empirical pattern (not a resolution of P vs NP) | {'by_alpha': {3.0: {'sat_fraction': 1.0, 'median_work': 11.0}, 3.5: {'sat_fraction': 1.0, 'median_work': 10.5}, 3.8: {'sat_fraction': 0.875, 'median_work': 13.5}, 4.0: {'sat_fraction': 0.9583333333333334, 'median_work':  |

## Poincaré conjecture (solved, Perelman)
| check | result | label | value |
|---|---|---|---|
| Ricci flow on a round 3-sphere: Ric = 2 g/r^2, so d(r^2)/dt = -4 and r^2 = r0^2 - 4t (shrinks to a point at t = r0^2/4) | PASS | reproduces a proved result (Perelman 2003; solved) | {'Ric_over_g_times_r2': '2', 'flow': 'Eq(R(t), C1 - 4*t)'} |

