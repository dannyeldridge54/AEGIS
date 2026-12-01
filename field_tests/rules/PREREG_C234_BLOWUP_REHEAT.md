# PREREG C234 — reheating for the blow-up inflaton (replaces the D1637 placeholder on the blowup branch)

Locked 2026-12-01.

## Problem
D1637 sets m_inf = 0.866 H_inf (the SERAPIS plateau inflaton). For a blow-up modulus that gives m ~ 2e8 GeV and T_rh = 137 GeV, which is wrong for this branch: the blow-up mode's mass at its minimum is set by the gravitino mass, not by H_inf.

## Rule (from knowledge, not re-searched)
- Small-modulus mass in LVS: m_inf = 2 m32 ln(M_P/m32) (Conlon, Quevedo & Suruliz).
- Decay: Γ = κ m_inf³/(8π M_P²), the same form and κ dial (kappa_decay) as D1637.
- T_rh = (90/(π² g*))^{1/4} √(Γ M_P), g* = 228.75.

## Scope
- Applies only when inflation == 'blowup'.
- Cicoli & Mazumdar (1005.5076): when the visible sector does not wrap the inflaton cycle, the inflaton mostly reheats hidden fields. κ is then the visible branching. It stays an assumption dial (kappa_decay), flagged for this branch.
- The volume modulus still decays last (T_d), so BBN is set by T_d either way. This rule fixes T_rh, U28/U40 (PS dilution) and the moduli_last ordering.
