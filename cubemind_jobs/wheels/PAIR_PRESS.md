# Pair press (C440): single + two-input moves alternated to null

Teeth {'T1': True, 'T2': True, 'T2_detail': {'broken': ['U12h:higgs_tanb', 'U12t:ewsb', 'U13w0:wino0', 'U13w:wino', 'U43:electron_EDM', 'U43:muon_mu_e_gamma', 'U43:neutron_EDM', 'U4:n_s', 'U4:r', 'U4:running', 'U54:LHC_wino', 'U66:EW_precision', 'U66:MW', 'U67:Bsmumu', 'U67:bsgamma', 'U75:higgs_couplings'], 'restored_state': {'seq_power': 1.7849963328991365, 'Vol': 6731.41572630175, 'C': 1.468977188786711e-06, 'w0_thread': -0.9009507673093053, 'hyperD7_dev': 0.1808550212082248, 'rotation_mechanism': 1.0, 'vol_stab_inf': 1.0, 'lepton_circulant': 1.0, 'xi_D': np.float64(0.0002), 'LamD_ratio': np.float64(0.20550290308915492), 'beta_dtheta': 3.0, 'beta_calibrated': 1.0}}}
Lead OUT+EDGE 38 -> 29 (189.8 s). Requirement state only; the lead is untouched.

## Requirement state (all moves)
- w0_thread [DIAL]: -1 -> -0.901 (x0.901)
- hyperD7_dev [DIAL]: 0.3871 -> 0.1809 (x0.467)
- rotation_mechanism [DIAL]: 0 -> 1
- vol_stab_inf [DIAL]: 0 -> 1
- lepton_circulant [DIAL]: 0 -> 1
- xi_D [DIAL]: 0.2 -> 0.0002 (x0.001)
- LamD_ratio [DIAL]: 205.5 -> 0.2055 (x0.001)
- beta_dtheta [DIAL]: 0 -> 3
- beta_calibrated [DIAL]: 0 -> 1

### cycle 0: 0 single + 2 pair accepted, 50 pairs pressed, failing after 29
- pair {'xi_D': np.float64(0.0002), 'LamD_ratio': np.float64(0.20550290308915492)} fixes ['U83:pi0_BBN', 'U83:relic_pion'] (traded none)
- pair {'beta_dtheta': 3.0, 'beta_calibrated': 1.0} fixes ['U36:birefringence'] (traded none)
- near miss {'xi_D': np.float64(0.0002), 'LamD_ratio': np.float64(0.20550290308915492)}: fixes ['U83:pi0_BBN', 'U83:relic_pion'] but breaks [] (net -2)
- near miss {'dD_h': np.float64(867874.8735051388), 'xi_D': np.float64(0.0002)}: fixes ['U83:pi0_BBN'] but breaks [] (net -1)
- near miss {'xi_D': np.float64(0.0002), 'LamD_ratio': np.float64(20.550290308915493)}: fixes ['U83:pi0_BBN'] but breaks [] (net -1)
- near miss {'beta_dtheta': 3.0, 'beta_calibrated': 1.0}: fixes ['U36:birefringence'] but breaks [] (net -1)
- near miss {'dD_h': np.float64(8678748.735051388), 'dark_U1_massless': 1.0}: fixes ['U83:pi0_BBN', 'U83:relic_pion'] but breaks ['U83:plasma'] (net -1)
- near miss {'dD_p': np.float64(84196.81608631944), 'dark_U1_massless': 1.0}: fixes ['U83:pi0_BBN', 'U83:relic_pion'] but breaks ['U83:plasma'] (net -1)

### cycle 1: 0 single + 0 pair accepted, 37 pairs pressed, failing after 29
- near miss {'gs_m': np.float64(0.01065), 'alpha_G_inv': np.float64(35.196997327486905)}: fixes ['U86:proton', 'U87:gauge_abs'] but breaks ['U45:LVS_closure', 'U82:vac_budget'] (net +0)
- near miss {'M_s_in': np.float64(1512440258391514.2), 'gs_m': np.float64(0.03367825708079324)}: fixes ['U86:proton'] but breaks ['U45:LVS_closure', 'U82:vac_budget'] (net +1)
- near miss {'m32': np.float64(8922201595918.586), 'gs_m': np.float64(0.03367825708079324)}: fixes ['U86:proton'] but breaks ['U45:LVS_closure', 'U82:vac_budget'] (net +1)
- near miss {'Vol': np.float64(67314.15726301749), 'gs_m': np.float64(0.03367825708079324)}: fixes ['U86:proton'] but breaks ['U45:LVS_closure', 'U82:vac_budget'] (net +1)
- near miss {'gs_m': np.float64(0.03367825708079324), 'alpha_G_inv': np.float64(35.196997327486905)}: fixes ['U86:proton'] but breaks ['U45:LVS_closure', 'U82:vac_budget'] (net +1)
- near miss {'M_s_in': np.float64(1512440258391514.2), 'seq_power': np.float64(0.23717082451262844)}: fixes ['U86:proton'] but breaks ['U12h:higgs_tanb', 'U13:stability', 'U38:soft_scale'] (net +2)

## Irreducible residue (29) under one- and two-input moves, by unit: U36, U41, U42, U43, U44, U48, U50, U53, U55, U56, U58, U59, U60, U61, U62, U76, U83, U84, U86, U87
- U36:O3_poles (EFT stage: NOT-EFT)
- U36:asymmetry_tuning
- U41:leptogenesis (EFT stage: NOT-EFT)
- U42:CKM (EFT stage: EFT-WINDOW)
- U42:PMNS (EFT stage: NOT-EFT)
- U42:down_masses (EFT stage: EFT-WINDOW)
- U42:lepton_masses (EFT stage: NOT-EFT)
- U42:nu_split (EFT stage: EFT-WINDOW)
- U42:up_masses (EFT stage: NOT-EFT)
- U43:neutron_lifetime_beam (EFT stage: TENSION)
- U44:BBN_elements_Li7H (EFT stage: TENSION)
- U44:dark_energy_Omega_Lambda (EFT stage: STRUCTURE)
- U48:extra_radiation (EFT stage: TENSION)
- U48:lensing_S8_DES (EFT stage: TENSION)
- U50:sound (EFT stage: EFT-WINDOW)
- U53:sin2w (EFT stage: NOT-EFT)
- U55:knob_down (EFT stage: STRUCTURE)
- U55:knob_up (EFT stage: STRUCTURE)
- U56:alpha_MZ
- U58:drift (EFT stage: EFT-WINDOW)
- U59:coupled (EFT stage: EFT-WINDOW)
- U60:moduli_axionDR (EFT stage: TENSION)
- U61:IGMF (EFT stage: NOT-EFT)
- U62:desi_dark_energy (EFT stage: EFT-WINDOW)
- U76:cmb_spectra (EFT stage: STRUCTURE)
- U83:relic (EFT stage: STRUCTURE)
- U84:nu_osc_scale (EFT stage: STRUCTURE)
- U86:proton (EFT stage: STRUCTURE)
- U87:gauge_abs (EFT stage: NO-SCALE)
