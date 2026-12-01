# PREREG C205 — do the portals thermalize the two sectors after the last reheating?

Locked 2026-12-01 before any candidate is scored.

## Question
The volume modulus τ_b decays last (C186) at T_d. That decay sets the visible/dark temperature split ξ. If a portal brings the two sectors into contact after T_d (Γ > H at any T < T_d), it erases the split: ξ → 1, and the dark radiation becomes the full mirror's (C152: ΔN_eff 7.4). So every portal must stay out of equilibrium for all T < T_d.

## Rates (order of magnitude; declared uncertainty ×10 in Γ)
H(T) = 1.66 √g* T²/M_Pl, with g* = 106.75 above 100 GeV, 86.25 to 10 GeV, 61.75 below; M_Pl = 1.22e19 GeV.

1. **Kinetic mixing ε (photon lace).** SM f f̄ → γ* → e_D ē_D. Γ_ε(T) = 0.1 α² ε² T for T ≥ m_eD/3, and Boltzmann suppressed below (× e^{-(m_eD/T - 3)}). The maximum Γ/H is at T = max(m_eD/3, m_e/3). m_eD = d_e · m_e.
2. **Higgs portal λ_HD, contact.** H H → H_D H_D. Γ_c(T) = 2.2e-3 λ² T for T ≥ m_hD; × e^{-(m_hD/T - 1)} below. m_hD = r · m_h (r = dD_h).
3. **Higgs portal, mixing.** θ = λ v v_D / |m_hD² − m_h²|. The visible h decays to the dark fermions lighter than m_h/2 (mirror Yukawas, masses × r for quarks and × d_e for leptons): Γ_dec = Σ N_c m_h y² θ² /(16π) β³. Γ_m(T) = Γ_dec · n_h^eq(T)/n_rad(T), scanned over T from 1 GeV to min(T_d, 160 GeV).

Each test takes the max over T < T_d of Γ/H.

## Lights (per portal)
- IN if max Γ/H < 0.1.
- EDGE if 0.1–10 (inside the declared ×10 uncertainty).
- OUT if > 10.

The unit also reports ε_max and λ_max, the couplings where max Γ/H = 1.

## Positive controls (must pass before any verdict)
- Kinetic, at the exact mirror (m_eD = m_e, T_d ≫ MeV): ε_max must land in 3e-10 – 5e-9. Literature for twin and mirror photons: ε ≲ ~1e-9 (from knowledge, not re-searched).
- Contact: a light singlet scalar (m_hD → 0, so the peak is at the visible Higgs scale ~ m_h) must give λ_max in 1e-8 – 1e-6. Higgs-portal equilibration threshold ~1e-7 (from knowledge, not re-searched).

## Inputs
eps_D, lamHD, dD_h, dD_e, T_d_moduli from the board as wired. No new knobs. The current state is scored as it stands; the fit does not get to move λ_HD or ε for this lens before the first score.
