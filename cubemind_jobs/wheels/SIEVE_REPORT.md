# Sieve report (2026-12-01 13:50)

## quiver_onehost_lbu: score 16, not IN ['U39:lvs_barrier', 'U43:neutron_lifetime_beam', 'U63:scalar_axion', 'U76:cmb_spectra']
- Fit: χ²/dof 1.37 over 33 data pulls (p 0.1); 1.4 EDGE expected by chance.
- Ledger: 34 free dials, 17 do nothing at the fit, 8 directions the data actually fixes. 80 of 106 residuals are untouched by any knob (they test the theory); 26 are held by knobs.
- What pins the centre: W0 by S9 (72%); g_s by S9 (97%); lamHD by S11 (100%); mp_scale by S3 (100%); p by S9 (100%); theta2_D by S11 (100%); thread_amp by - (0%)
- Walls and what moves them: U43:neutron_lifetime_beam (EDGE, r -2.624) <- nothing (no free dial moves it: a physics wall); U63:scalar_axion (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J; U76:cmb_spectra (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J
- Directions shared across sectors: λ 9.67e+06: S9, S15; λ 5.24e+06: S15, S9; λ 3e+03: S12; λ 1.85e+03: S5; λ 207: S13
- Forecast r: 1.826e-05 (2σ band 1.756e-05 to 1.896e-05); LiteBIRD (~2032); kill if a detection above 0.00302 [design goal delta r < 1e-3 (to verify)]
- Forecast n_s: 0.9762 (2σ band 0.9755 to 0.9769); CMB-S4 / Simons Observatory; kill if a measurement outside [0.97, 0.983] [design goal sigma(n_s) ~ 2e-3 (to verify)]
- Forecast sum_mnu_eV: 0.06357 (2σ band 0.04278 to 0.08436); DESI DR3 + CMB / KATRIN-final; kill if a detection above 0.144 [cosmology sigma(sum m_nu) ~ 0.02 eV (to verify)]
- Forecast dN_total: 3.092e-05 (2σ band -0.0001469 to 0.0002087); CMB-S4; kill if a measurement outside [-0.0901, 0.0902] [design goal sigma(N_eff) ~ 0.03 (to verify)]
- Forecast m_a_eV: 2.861e-09 (2σ band -4.114e-09 to 9.836e-09); haloscopes / ABRACADABRA-class [mass reach only (no sigma)]

## quiver_onehost: score 60, not IN ['U36:matter_asymmetry', 'U39:r_prediction', 'U39:lvs_barrier', 'U63:scalar_axion', 'U57:cores', 'U76:cmb_spectra']
- Fit: χ²/dof 1.59 over 33 data pulls (p 0.042); 1.4 EDGE expected by chance.
- Ledger: 42 free dials, 23 do nothing at the fit, 12 directions the data actually fixes. 75 of 105 residuals are untouched by any knob (they test the theory); 30 are held by knobs.
- What pins the centre: W0 by S9 (40%); dark_mismatch by S11 (100%); g_s by S9 (53%); lamHD by S11 (100%); mp_scale by S3 (100%); p by S11 (100%); theta2_D by S11 (100%); thread_amp by - (0%)
- Walls and what moves them: U57:cores (OUT, r 33.424) <- g_s, p, dark_mismatch, W0; U63:scalar_axion (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J; U76:cmb_spectra (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J
- Directions shared across sectors: λ 1.92e+07: S9, S11, S8; λ 1.31e+06: S11, S9, S8; λ 7.87e+05: S15, S8, S11; λ 3.07e+05: S15, S8, S11; λ 3.36e+03: S4
- Forecast r: 0.0005111 (2σ band 0.0004392 to 0.0005829); LiteBIRD (~2032); kill if a detection above 0.00358 [design goal delta r < 1e-3 (to verify)]
- Forecast n_s: 0.9769 (2σ band 0.9711 to 0.9827); CMB-S4 / Simons Observatory; kill if a measurement outside [0.965, 0.989] [design goal sigma(n_s) ~ 2e-3 (to verify)]
- Forecast sum_mnu_eV: 0.06403 (2σ band 0 to 0.2715); DESI DR3 + CMB / KATRIN-final; kill if a detection above 0.331 [cosmology sigma(sum m_nu) ~ 0.02 eV (to verify)]
- Forecast dN_total: 0.000219 (2σ band -0.004462 to 0.0049); CMB-S4; kill if a measurement outside [-0.0945, 0.0949] [design goal sigma(N_eff) ~ 0.03 (to verify)]
- Forecast m_a_eV: 3.118e-09 (2σ band 2.007e-09 to 4.229e-09); haloscopes / ABRACADABRA-class [mass reach only (no sigma)]

## quiver_onehost_bu: score 72, not IN ['U36:matter_asymmetry', 'U39:r_prediction', 'U39:lvs_barrier', 'U72:lyman_alpha', 'U63:scalar_axion', 'U57:cores', 'U53:a2_a3_meet', 'U4:n_s', 'U76:cmb_spectra']
- Fit: χ²/dof 2.50 over 33 data pulls (p 0.00012); 1.4 EDGE expected by chance.
- Ledger: 39 free dials, 19 do nothing at the fit, 11 directions the data actually fixes. 75 of 106 residuals are untouched by any knob (they test the theory); 31 are held by knobs.
- What pins the centre: W0 by S11 (95%); dark_mismatch by S11 (100%); g_s by S11 (98%); mp_scale by S3 (100%); p by S11 (100%); theta2_D by S11 (100%); thread_amp by - (0%)
- Walls and what moves them: U4:n_s (OUT, r -4.928) <- g_s, W0; U53:a2_a3_meet (EDGE, r 6.558) <- g_s, W0, p; U57:cores (OUT, r 87.864) <- g_s, p, dark_mismatch, W0; U63:scalar_axion (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J; U72:lyman_alpha (EDGE, r 28.361) <- g_s, p, dark_mismatch, W0; U76:cmb_spectra (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J
- Directions shared across sectors: λ 3.79e+06: S11; λ 3e+03: S12; λ 2.1e+03: S9, S11, S3; λ 273: S11, S4, S3; λ 205: S13
- Forecast r: 8.901e-13 (2σ band 0 to 1.832e-12); LiteBIRD (~2032); kill if a detection above 0.003 [design goal delta r < 1e-3 (to verify)]
- Forecast n_s: 0.9585 (2σ band 0.9536 to 0.9634); CMB-S4 / Simons Observatory; kill if a measurement outside [0.948, 0.969] [design goal sigma(n_s) ~ 2e-3 (to verify)]
- Forecast sum_mnu_eV: 0.05865 (2σ band 0 to 1.515); DESI DR3 + CMB / KATRIN-final; kill if a detection above 1.58 [cosmology sigma(sum m_nu) ~ 0.02 eV (to verify)]
- Forecast dN_total: 0.07005 (2σ band -0.217 to 0.3571); CMB-S4; kill if a measurement outside [-0.307, 0.447] [design goal sigma(N_eff) ~ 0.03 (to verify)]
- Forecast m_a_eV: 3.344e-08 (2σ band 1.282e-08 to 5.406e-08); haloscopes / ABRACADABRA-class [mass reach only (no sigma)]

## quiver_mirror: score 152, not IN ['U36:matter_asymmetry', 'U39:r_prediction', 'U39:lvs_barrier', 'U63:scalar_axion', 'U55:knob_up', 'U55:knob_down', 'U55:knob_lepton', 'U42:nu_CP', 'U42:up_masses', 'U42:down_masses', 'U42:lepton_masses', 'U42:nu_split', 'U29:breaking_during_inflation', 'U76:cmb_spectra']
- Fit: χ²/dof 1.62 over 33 data pulls (p 0.038); 1.4 EDGE expected by chance.
- Ledger: 39 free dials, 17 do nothing at the fit, 13 directions the data actually fixes. 80 of 109 residuals are untouched by any knob (they test the theory); 29 are held by knobs.
- What pins the centre: W0 by S9 (100%); dark_mismatch by S11 (100%); g_s by S9 (93%); lamHD by S11 (100%); mp_scale by S3 (100%); p by S11 (100%); theta2_D by S11 (100%); thread_amp by - (0%)
- Walls and what moves them: U42:down_masses (OUT, r 7.417) <- knob_eps_down; U42:lepton_masses (OUT, r 17.765) <- knob_eps_lepton; U42:nu_CP (EDGE, r 2.1) <- knob_nuCP; U42:nu_split (OUT, r 15.041) <- nothing (no free dial moves it: a physics wall); U42:up_masses (OUT, r 12.032) <- knob_eps_up; U55:knob_down (OUT, r 14.348) <- knob_eps_down; U55:knob_lepton (OUT, r 24.697) <- knob_eps_lepton; U55:knob_up (OUT, r 18.964) <- knob_eps_up; U63:scalar_axion (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J; U76:cmb_spectra (EDGE, r 2.5) <- not traced (discrete residual): what moves it cannot be read off J
- Directions shared across sectors: λ 5.48e+06: S15; λ 1.75e+06: S9; λ 4.27e+04: S8; λ 1.7e+04: S8; λ 5.4e+03: S8
- Forecast r: 0.0004415 (2σ band 0.0003776 to 0.0005054); LiteBIRD (~2032); kill if a detection above 0.00351 [design goal delta r < 1e-3 (to verify)]
- Forecast n_s: 0.971 (2σ band 0.9652 to 0.9768); CMB-S4 / Simons Observatory; kill if a measurement outside [0.959, 0.983] [design goal sigma(n_s) ~ 2e-3 (to verify)]
- Forecast sum_mnu_eV: 0.05398 (2σ band 0.04586 to 0.06211); DESI DR3 + CMB / KATRIN-final; kill if a detection above 0.122 [cosmology sigma(sum m_nu) ~ 0.02 eV (to verify)]
- Forecast dN_total: 9.511e-05 (2σ band -0.000119 to 0.0003092); CMB-S4; kill if a measurement outside [-0.0901, 0.0903] [design goal sigma(N_eff) ~ 0.03 (to verify)]
- Forecast m_a_eV: 3.948e-09 (2σ band 3.547e-09 to 4.348e-09); haloscopes / ABRACADABRA-class [mass reach only (no sigma)]
