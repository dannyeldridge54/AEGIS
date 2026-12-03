# PREREG C427 B2, C1, C2, A7 (written 2 Dec 2026 20:55 CST, before the engine stages run)
Disclosure: for C1 the blow-up model (blowup.py, C208 lock, Conlon-Quevedo hep-th/0509012) was evaluated once at the solved vacuum
(W0 2.107, g_s 0.1126) for A = 1e-3..1e2 before this lock (A_s / A_s,obs ~ 1.4e3-1.8e3, n_s ~ 0.964). The tests below are fixed now.

B2 flavour routes (ESTIMATE): (a) E3 lift of the zero mode m1/m3 ~ exp(-2 pi tau_s) with tau_s of the solved vacuum vs m_u/m_t = 1.3e-5,
m_d/m_b = 1.1e-3, m_e/m_tau = 2.9e-4 (PDG running masses at M_Z, ratios); (b) Kahler route: node-dependent wavefunction factors z_i = eps^i on
the right-quark nodes in the B1 mass matrix; find eps that gives m2/m3 = 3.6e-3 (up), 1.9e-2 (down). Verdict ESTIMATE always; the numbers are
reported, 'consistent' if (a) is within a factor 10 of one target ratio.

C1 inflaton: blow-up inflation at the solved Vol, W0, g_s for A in 1e-3..1e3 (log grid, 13 points), N* = 50 and 55.
PASS if some A in the grid gives |ln(A_s/A_s,obs)| <= ln 3 AND |n_s - 0.9728| <= 2 x 0.0029 (SPA+BK+DESI DR2). FAIL otherwise; then report
the volume the blow-up model would need (Vol scan at fixed W0 and g_s) and r.

C2 reheating + moduli: lightest modulus (volume mode) m_vol from stage 0.5; decay width Gamma = m^3/(4 pi M_P^2) (gravitational, O(1)
coefficient 1); T_dec = (90/(pi^2 g*))^(1/4) sqrt(Gamma M_P), g* = 106.75. PASS if T_dec > 5 MeV and m_3/2 > 30 TeV (no gravitino problem).

A7 control: 1/Vol^(2/3) < 0.1, g_s < 0.3, exp(-2 pi tau_s) < 0.1 -> PASS; tau_s < 3 (alpha' and loop corrections on the small cycle not
parametrically small) -> EDGE even if the three pass.
