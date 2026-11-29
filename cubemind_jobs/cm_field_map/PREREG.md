# PREREG cm_field_map (29 Nov 2026, Danny 10:15: "map the entire field, bring it to an end cache index with the prime-number string hypothesis")
Locked before the job is queued. Pure Python (CubeMind runs stdlib only).
Map: every string (m, n) of the coupling-torus lattice with max(|m|,|n|) <= 512, at both knots: rho (norm m^2 + mn + n^2, Eisenstein) and i (norm m^2 + n^2, Gaussian).
Per string: hash = sha256("<knot>|m|n")[:12]; orientation + if (m > 0) or (m == 0 and n > 0) else -; norm; primitive (gcd = 1); prime string (Eisenstein / Gaussian prime);
norm a Mersenne number (2^k - 1); norm a Mersenne prime. Cache: index_rho.jsonl, index_i.jsonl (one line per string) + summary.json.
Pass rules (fixed now): (1) + and - strings equal in number at both knots (the mirror pairing); (2) the Eisenstein-prime counts at reach 2, 4, 8, 16, 32, 64 reproduce the cloud engine's
D2567 counts 16, 44, 118, 360, 1134, 3702 exactly (independent replication). Report-only: counts per reach of prime strings and of Mersenne-norm strings at each knot.
