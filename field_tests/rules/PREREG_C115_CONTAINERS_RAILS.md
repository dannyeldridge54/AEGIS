# PREREG C115 — particle containers and unfolding rails (locked before scoring)
Date 2026-11-30. Engine: cubemind_jobs/wheels/particles.py, lenses U43 (containers) and U44 (rails).

Containers: each species carries its measured properties (registry). Each property gets one predictor from the field strings and a class:
 null      = the field predicts the SM value (new-physics shift computed and shown to be below the data error) - a check, weak evidence
 disc      = the field picks between data that disagree, or predicts a nonzero deviation
 inherited = SM/QCD value carried through unchanged (no shift computed)
Shift estimates (order of magnitude, O(1) CP phases and flavour mixings = worst case), M = m32 Vol^-p (soft scale), tb = tan beta:
 Delta a_mu = 1.3e-9 (100 GeV/M)^2 tb ;  d_e = 5e-27 (1 TeV/M)^2 (tb/10) e cm ;  d_n = 1e-25 (1 TeV/M)^2 e cm (theta-bar relaxed by the axion if present)
 BR(mu->e gamma) = 3e-5 tb^2 (100 GeV/M)^4 ;  tau(n-nbar) = M_PS^5/Lambda^6, Lambda = 0.25 GeV ;  neutron lifetime = SM: 4908.6 s/(Vud^2 (1+3 lambda^2)), no dark decay channel
Rails (unfolding ladder, from strings): inflation H -> reheating T_rh -> PS breaking M_PS -> axion oscillation -> EW -> QCD -> nu decoupling -> BBN elements (Y_p, D/H, Li7)
 -> equality -> recombination (light) -> dark-energy era. Checks: ordering, heavy relics decay before BBN (T_decay > 5 MeV), element yields vs data,
 dark proportions Omega_c/Omega_b and Omega_Lambda vs Planck. Li7: standard-BBN value (no late decays on the field) vs observed, no depletion allowance.
Lights: |pull| <= 2 IN, <= 3 EDGE, else OUT; a container with no field prediction yet is EDGE ("not derived"), never IN.
