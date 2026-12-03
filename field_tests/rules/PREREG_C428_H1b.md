# PREREG C428 H1b - every pull the board computes (written 3 Dec 2026 16:05Z; disclosure: the 21 unit pulls were listed once before this lock)
Set: (a) every gl(z) call recorded by h1_pulls.py (H1); (b) every numeric unit output named pull_* or *_pull from the board spin (WH._lights
outputs). Duplicates (same observable in both: running_ACT, theta12_JUNO) count once. Two observables appear with two data treatments:
Li7/H (Spite plateau vs stellar-diffusion corrected) and the neutron lifetime (bottle vs beam vs J-PARC). Main chi^2: Li7 with the diffusion-
corrected value (the board's own light uses it) and all three neutron-lifetime pulls (they are separate measurements). Also reported: chi^2
with the Spite value instead. Statistic: chi^2, dof = number of pulls, p from chi^2(dof); largest |z| listed.
Status: PASS if p > 0.05, EDGE if p > 0.003, else FAIL. H1 stays as recorded (gl pulls only).
