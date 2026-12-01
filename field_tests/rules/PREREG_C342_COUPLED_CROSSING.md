# PREREG C342 — can a dark-matter <-> dark-energy coupling make the board's dark energy non-phantom? (locked 2026-12-01 ~16:45 CT, before computing)
Question: U63:scalar_axion is EDGE because the fitted dark energy (knob w0 = -0.7943, wa = -0.7917, CPL) crosses w = -1 at z > 0.35, which one canonical uncoupled field cannot do (C199 R2).
A DM-DE coupling re-splits the same total dark density: rho_phi = rho_DE,CPL - Delta, rho_c = rho_c0 a^-3 + Delta, Delta(1) = 0, so the background expansion is unchanged.
Method: over a in [1/(1+z_max), 1], z_max = 2.33 (DESI reach), Om = 0.1402/0.688^2: choose a non-increasing rho_phi >= rho_DE,CPL (field w >= -1) minimising the
largest local coupling |beta(a)| = |dln g/dlna| / |dphi/dlna|, g = rho_c a^3/rho_c0, (dphi/dlna)^2 = 3 (1 + w_phi) Omega_phi, M_P = 1.
Family: rho_phi(a) = max(rho_DE(a), rho_peak) * s(a), s = 1 + c (a_p - a)^n for a < a_p (a_p = the CPL peak), c > 0, n in [0.5, 4]; grid scan.
Pass: min over the family of max|beta| <= 0.066 (Planck 95% bound on a constant coupling, arXiv:1305.7457) -> a closing route exists; the light is re-evaluated only after the
coupling is wired as its own unit with its own light (not in this test). Fail: > 0.066 -> recorded MISS; the light stays EDGE.
Background only (perturbations and DM fifth-force clustering not tested; labelled).
