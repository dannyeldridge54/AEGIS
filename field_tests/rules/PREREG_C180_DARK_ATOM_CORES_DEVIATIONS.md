# C180 deviations

D1 (2026-11-30, after the locked score): leftover dark ions.
- The locked score treated dark matter as neutral atoms. Solving dark recombination shows the field's heavy dark matter stays mostly ionized. The solver is Kaplan et al. 0909.0753 Eq. 5 with C = 1, which gives a lower bound on X_e. Its control on our hydrogen gives 4e-5, below the real 2e-4.
- Coulomb transport between dark protons, sigma = 4 pi alpha_D^2 lnL/(mu^2 v^4) with lnL = 30, is added with weight X^2. Atoms carry weight (1-X)^2.
- This is a NEW exploratory light, U57:cores_ions. It is not the locked score. The locked C180 verdict (atoms only) stands as written.
- Not modelled: plasma-instability (collective) scattering in cluster collisions, dark acoustic oscillations, and ion-atom cross terms.
