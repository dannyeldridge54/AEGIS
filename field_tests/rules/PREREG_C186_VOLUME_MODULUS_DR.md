# PREREG C186 — the last reheating: the LVS volume modulus sets the dark split and adds axion dark radiation (locked 2026-11-30)

Context:
- G27 (the visible/dark reheating split, knob_branch) is a knob.
- C184/C185 show it is the lever for N_eff, the ruler and H0.
- In LVS the volume modulus tau_b is light. It is displaced during inflation, dominates, and decays last.
- If it decays below the dark side's decoupling, its decay fixes the split.

Physics (fixed now):
- m_tau_b = m32 / sqrt(Vol), the standard LVS scaling with O(1) coefficient 1.
- Rates (arXiv:1208.3562, 1403.6810 Eq. 2.8):
  - Gamma(tau_b -> axion a_b) = m^3/(48 pi M_P^2)
  - Gamma(-> visible Higgs) = 2 z^2 n_H m^3/(48 pi M_P^2)
  - Gamma(-> dark Higgs) = 2 z_D^2 n_H,D m^3/(48 pi M_P^2)
  - Gauge channels are loop-suppressed because both sectors are sequestered at singularities.
- Decay temperature T_d = (90/(pi^2 g*))^(1/4) sqrt(Gamma_tot M_P), with g* = 106.75 (x2 if the dark side is still coupled - it is not; see C185).
- Axion dark radiation: dN_a = (43/7)(10.75/g*)^(1/3) Gamma_a/Gamma_vis.
- Dark split: branching = Gamma_dark/Gamma_vis.

Defaults are the field's natural values: z = 1 (shift-symmetric Higgs), n_H = 1 (one Higgs pair), and copy symmetry z_D = z, n_H,D = n_H.

Lights (U60):
- moduli_last: IN if T_d < T_rh (tau_b decays last, so it does set the split); otherwise n/a.
- moduli_axionDR: dN_a scored against the registry N_eff (2.99 +- 0.07). Pull <= 2 is IN, <= 3 is EDGE, else OUT.
- moduli_split: IN if branching lies in the knob_branch container (<= 0.0067). Within x3 of it is EDGE, else OUT.

Reported: the z and z_D/z needed for IN.

Positive control:
- With g* = 247/4, n_H = 1 and the paper's convention, the formula prefactor (43/7)(10.75/g*)^(1/3) must equal 3.43 within 1%. 1403.6810 quotes about 3.4.
- Rates: Gamma_H/Gamma_a = 2 z^2 n_H.
