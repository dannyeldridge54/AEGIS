# PREREG C360 — an explicit coupled quintessence that reproduces the board's dark energy (locked 2026-12-01 ~18:58 CT, before computing)
Replaces the withdrawn C342 verdict (correction note there; Sapone & Arratia arXiv:2611.12792).
Model (canonical scalar, constant coupling to cold dark matter, M_P = 1, N = ln a), from z = 1100 to today:
  H^2 = (rho_r + rho_b + rho_c + V)/(3 - phi'^2/2);  phi'' + (3 + dlnH/dN) phi' + V_phi/H^2 = beta rho_c/H^2;  rho_c' = -3 rho_c - beta rho_c phi';  V = V0 exp(-lam phi).
  Field starts frozen (phi = 0, phi' = 0 at z = 1100). V0 is shot so the universe is flat today; rho_c at z = 1100 is shot so that today's rho_c equals the board's
  (Omega_c h^2 = 0.12, Omega_b h^2 = 0.0224, h = 0.688, radiation with N_eff = 3.044).
Target: the board's expansion history H_board(z) = uncoupled matter + the record's CPL dark energy (w0 = -0.7943, wa = -0.7917), z in [0, 2.33] (DESI reach).
Fit: (lam, beta) on a grid then Nelder-Mead, minimising the largest |H/H_board - 1| on z in [0, 2.33]. beta = 0 (uncoupled) is fitted the same way as the control.
PASS (U63 route closed): best max deviation <= 1.0% with |beta| <= 0.066 (the bound locked in C342), AND the uncoupled control does worse than the coupled fit.
Then U63 is re-read on the coupled field (canonical, so never phantom) behind a rail 'coupled_de' (off by default) and adopted only if no other light breaks.
Report beside it: beta, the dark-matter mass lost since z = 1100, the field excursion, and the predicted fifth force 2 beta^2 (fraction of gravity between dark-matter particles).
MISS: no fit within 1% at |beta| <= 0.066 -> U63 stays EDGE; report the smallest beta that reaches 1%.
Teeth: beta = 0, lam -> 0 reproduces LCDM H(z) to 1e-4; energy conservation of the total (rho_c' + rho_phi' + 3H(...)) checked along the solution.
