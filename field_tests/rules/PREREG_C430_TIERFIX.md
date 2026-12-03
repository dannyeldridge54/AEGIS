# PREREG C430 TIERFIX - agent findings that demote dials and fix two rails (written 3 Dec 2026 13:25, before the board run)
Findings (agents V, LG, S, R2; scripts in cloud_runs/C429/agents/):
- VOLSTAB (V): no derived hold; CKLQ LVS bound H <~ m32^(3/2) violated x312; Kahler-moduli inflation with r 4.6e-4 needs Vol <~ 620. The beta coupling (~1e-5) is TUNED.
- LEPTO (LG): field.py mixes g* MSSM with SM sphaleron 28/79 and 16pi DI bound; the rail ignores volume-modulus late entropy D = 1 + (phi0/M_P)^2 T_rh/(6 T_d).
- S8 (S): board S8 has no coupling term; NATURAL dd_beta -0.2 violates the CMB bound |beta| < 0.073 (2611.12792) and raises S8 (0.853 CMB-anchored).
- LOOP R (R2): literature R = 0.0127 (band 4.3e-4 - 0.071); hypercharge needs R ~1.13: loop_R ~1 is TUNED; C^W > 0 not justified.
- Sfermion channel (M): p = 0.57 +- 0.01 is TUNED and gives EDGE only.
Changes:
1. Lepto rail: SUSY-consistent (DI 8 pi, sphaleron 8/23, g* MSSM) and x dilution D with dial lepto_phi0 (in M_P; default 1.0 = generic displacement during inflation since the volume is not held).
2. New unit U85 'coupled-field growth': S8 = s8c.s8_coupled(coupled_beta, dd_slope, cmb_anchored=True) x 0.8269/0.832 (U48 condensation factor at its default) vs DES Y6 (lights 2/3 sigma), and light_beta_CMB: |beta| <= 0.073 IN, <= 0.1 EDGE, else OUT. Only active when coupled_de/dark_drift is on (else IN by construction, beta = 0).
3. Tiers: RAILS = lepto (phi0 1), coupled_de (rail default dd_beta), tauY_loop with loop_R 0.0127 (literature central).
   NATURAL = RAILS + thread_amp 0.01 (unchanged) only.
   CONDITIONAL = NATURAL + TUNED (infl_vol_coupling, sfermion p 0.57, loop_R 1.13, dd_beta -0.2/slope 1.5, lepto_phi0 0.014) + KNOBS (unchanged).
Expected: OUT counts rise in RAILS and NATURAL. They are recorded as they come; no dial is moved to recover a light.
