# PREREG C180 — dark atoms vs small-galaxy cores and cluster limits (locked before computing, 2026-11-30)

Question (from C179): is there a dark-Higgs ratio r (dial dark_mismatch) where the field's dark atoms make small-galaxy cores without breaking galaxy-cluster limits? Is the derived r inside that window?

Physics (fixed now, not tuned):
- Dark constants from darkmirror.dilations(r): m_eD = d_e m_e, alpha_D = d_a alpha, m_pD = d_p m_p.
- Dark R = m_pD/m_eD; mu_D = m_eD m_pD/(m_eD+m_pD); a0_D = 1/(alpha_D mu_D); eps0 = alpha_D^2 mu_D.
- Transport cross section from the Cline, Liu, Moore & Xue fit (arXiv:1311.6468, Eq. 10, Table 1): sigma_t/a0^2 = 1/(c0 + c1 E + c2 E^2), with E = f(R)(v/(c alpha_D))^2 and f = R+2+1/R-alpha_D^2/2. Coefficients interpolated linearly in log R; R < 1 or R > 4500 is flagged out of range.
- Mass per particle is m_H,D = m_pD + m_eD - binding.
- Velocities: dwarfs v = 30 km/s; clusters v = 1000 km/s; a Milky Way check at 200 km/s is reported but not scored.

Scored windows:
- CORES: 0.5 <= sigma_t/m (30 km/s) <= 10 cm^2/g
- CLUSTER: sigma_t/m (1000 km/s) < 0.5 cm^2/g. 0.5 to 1 is EDGE. 1 or above is OUT.

Verdict:
- IN if some r in [100, 1e8] (log grid of 400 points) passes both.
- Report the r window, and say whether derived r = 4.89e7 lies in it.
- Flag R between 13 and 16 (near the singlet scattering-length zero R = 15.5, where the fit underestimates low-energy scattering by up to 100x) and R >= 15.42 (dark molecules may form, which is dissipative) as caveats. They are reported, not vetoes.

Positive controls (must pass or there is no verdict):
- (a) The energy mapping equals m_H,D v^2/eps0 within 1%.
- (b) sigma/m computed in atomic units and in cgs agree to 1e-6.
- (c) At R = 1 and E -> 0, the fit returns 1/0.011 a0^2.
