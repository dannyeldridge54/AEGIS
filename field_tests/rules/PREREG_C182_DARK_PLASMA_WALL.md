# PREREG C182 — the dark plasma wall (locked before scoring, 2026-11-30)

Found in C180 D1: the field's dark matter stays mostly ionized (X_e >= 0.99 at the derived r, and inside the ion core window). It is therefore a dark plasma charged under the dark photon, with alpha_D ~ 0.0078.

Two recent particle-in-cell studies bound dark plasmas through collective (Weibel and filamentation) instabilities in cluster mergers:
- arXiv:2411.11958: q < 2.8e-14 (m/GeV), i.e. alpha_D < 6.2e-29 (m/GeV)^2 with alpha = q^2/4pi
- arXiv:2411.15981: alpha_D ~ 4e-25 at m = 1 TeV

Rule, using the WEAKER of the two (the 2411.11958 form):
- alpha_max = 6.2e-29 (m_H,D/GeV)^2
- Light U57:plasma:
  - n/a when X_e < 0.01
  - OUT when alpha_D/alpha_max > 1e6. Six orders cover the idealizations both papers name: 2D, step-function slabs, no dark magnetic field.
  - EDGE when the ratio is between 1 and 1e6
  - IN when the ratio is below 1
- Report the ratio in orders of magnitude.

Not changed by this lock: the C180 atoms-only verdict and the D1 window. This is a new wall.

Positive control: the rule reproduces the published number at the paper's point. alpha_max(m = 1 TeV) = 6.2e-23 must equal (2.8e-14 * 1000)^2 / (4pi) within 1%.
