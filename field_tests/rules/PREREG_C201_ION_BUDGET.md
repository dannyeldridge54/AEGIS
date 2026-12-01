# PREREG C201 — how far must the leftover dark ions fall for the p_D = 3/2 dark atoms to make cores? (locked 2026-11-30, overnight loop)
Setting: mirror, p_D = 3/2 (C192, uud proton): r = m32 Vol^(-3/2)/v.

Ion budget:
- X_max = sqrt(1 / (sigma_ion/m at 30 km/s)), i.e. ions contribute at most 1 cm^2/g in dwarfs.
- X_now = darkmirror.ionization_at.
- Required factor F = X_now / X_max.
- Since X_freeze is proportional to H/(n <sigma v>_rec), F is the factor by which n <sigma v> would have to rise. Report which field input could supply it: alpha_D (fixed by the copy at 1.08 alpha), m_H,D (fixed by r), or the recombination coefficient C (C = 1 is already the best case).

Verdict:
- REACHABLE if some field input moves inside its locked window by F.
- WALL otherwise: cores then need a non-minimal dark sector (extra dark species or a different dark force).

Control: the recombination solver on our hydrogen with C = 1 gives X < 2.5e-4 (c_dark_ions).
