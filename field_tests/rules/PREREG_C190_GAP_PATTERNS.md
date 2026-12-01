# PREREG C190 — do the gap windows fit the field's structure and scaling, or tie to laws? (locked 2026-11-30, before reading the windows for this test)

Inputs: every OPEN container in CONTAINERS_<cand>.json at run time (centre = geometric mean for windows spanning > x20, else the arithmetic mid). Both candidates.

S1 LVS scaling (dimensionful containers: masses in GeV):
- p = ln(M_P / centre) / ln(Vol), with M_P = 2.435e18 GeV and the candidate's Vol.
- The field's ladder: p in {k/4 : k = 0..12} ∪ {k/6 : k = 0..12} (the LVS powers and the Z3 thirds; the ladder steps C172 found).
- Score: the fraction of centres within 0.02 of a ladder value. Compare it with 10,000 random centres drawn log-uniform inside each container's own knob box.
- A pattern counts only if the real fraction exceeds the 95th percentile of the random draws.

S2 Z3 rationals (dimensionless containers whose window lies inside (0, 10]):
- Is the centre within 2% of some k/3^n (k = 1..27, n = 0..3)? Same random comparison as S1.

S3 Laws (pass/fail, reported):
- (gravity/flatness) Omega_L window + omega_m/h^2 + Omega_r contains 1 within the window, using registry omega_m and h = 0.674.
- (energy conservation at the last reheating) the volume-modulus decay fractions (axion, visible, dark) sum to 1, at the knob_zGM/knob_zD centres if open, else z = 1.
- (thermodynamics, second law / ordering) the C185 ladder decreases monotonically in T, in cause -> effect order: string > PS > soft > reheating > dark decoupling > EW > QCD > nu decoupling > n/p freeze > BBN > recombination.

Positive control:
- S1 on a planted set of centres exactly on the ladder must score 1.0 and beat the random draws.
- S2 the same on planted k/3^n values.
