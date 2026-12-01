# PREREG C214 — can the volume modulus's own decay make the asymmetry? (G24, non-thermal leptogenesis)

Locked 2026-12-01.

## Rule
Standard non-thermal leptogenesis from φ → N N, from knowledge (e.g. Lazarides–Shafi; Hamaguchi–Murayama–Yanagida):
- Y_B = (28/79) · (3/2) · Br(φ → N1 N1) · ε1 · T_d/m_φ.
- ε1 ≤ 3 M1 m_atm /(16π v²) (Davidson–Ibarra), with m_atm 0.05 eV, v 174 GeV.
- Needs T_d < M1 < m_φ/2, so the N1 decay is out of equilibrium and kinematically open.

Branching (estimate, declared ×10): Br(φ → NN) ≈ (M1/m_φ)²/(2z²). This is the chirality-suppressed fermion channel against the Giudice–Masiero Higgs channel Γ_H = 2z² Γ0 (moduli_dr.calc). Evaluated at the most favourable M1 = m_φ/2.

## Inputs
m_φ = m32/√Vol, T_d at z = 1 (rest) and at the fitted z (knob_zGM from the C213 fit-all).

## Lights
Y_max = the largest Y_B over M1 in (T_d, m_φ/2], against the observed 8.7e-11.
- IN if Y_max ≥ 8.7e-11 at the central estimate.
- EDGE if ×10 (the branching uncertainty) reaches it.
- OUT otherwise.
