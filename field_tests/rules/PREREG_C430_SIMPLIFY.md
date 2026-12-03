# PREREG C430 SIMPLIFY - the simplified readout (P1, P4, P5, P10); written before the code runs
New stage SIMPLIFY (ufe_simplify.py), reporting only - no light, no dial changes:
1. Ladder (P1): each board scale s (M_s_in, m32, m_Phi = m32/sqrt(Vol), lepto_M1, T_rh, T_d_moduli, m_soft = m32 Vol^-p, H_INF, CKLQ ceiling m32^1.5/M_p^0.5) as s = c x M_p Vol^(-n/2) with n = round(2 ln(M_p/s)/ln Vol); reports n, c; 'on ladder' if 0.05 <= c <= 1.
2. Tuning pulls (P4): every TUNED dial vs its literature/derived band: pull = log10 distance outside the band (0 inside); bands fixed here:
   loop_R 0.185 vs [4.3e-4, 0.071]; p 0.57 vs [0.63, 0.75]; dd_beta -0.2 vs |beta| <= 0.073; lepto_phi0 0.014 vs [0.1, 1]; lepto_tau_M 1.847 vs the dP3 cycle 5.54 (band [5.0, 6.2]);
   dD_p_set 3460 vs running kappa 11.33 (band [5, 30]); beta_vol*Vol^(2/3) 1/3 vs no derived band (reported 'no band').
3. Block scoring (P5): one-number blocks counted once: hypercharge {U53:sin2w, U56:alpha_MZ, U53:hypercharge_D7}; flavour {U42:*}; baryogenesis {U36:*}; dark radiation {U48:extra_radiation, U60:moduli_axionDR}; dark energy {U58, U59, U62, U63}; dark pions {U83:pi0_BBN, U83:relic_pion}; S8 {U48:lensing_S8_DES, U85:S8_coupled}.
4. Requirement field (P10): LENS = U61:IGMF (and U83:cores, already n/a); DATA-TENSION = U44 Li7, S8 block; everything else REQUIRED.
Output per tier: OUT count raw, OUT blocks, OUT blocks that are REQUIRED (the 'real model failures' count).
