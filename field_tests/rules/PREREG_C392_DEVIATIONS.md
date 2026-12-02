# C392 deviations (written before the rerun)
D1 (T2 plumbing): the C309 wrapper n_o3_toric reads hodge_all.json, which is not in this checkout (FileNotFoundError on first run). The same tool
(sieve.toric.analyse, flip (2,), ntri 10, seed 309) is called directly with w = (7,2,12,6,3), d = 30. chi(Fix) is taken from the tool's own chi_fix
(all O7 components + N_O3), as the lock allows ("other fixed components if the toric tool finds any"). Nothing else changes.
