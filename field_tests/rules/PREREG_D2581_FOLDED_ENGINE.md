# PREREG D2581 — the folded Mersenne engine (Danny 10:27: "speed it up by folding geometries and associate them with other numbers")
Locked 29 Nov 2026 before computing.
Fold 1 (the ring fold): in Lucas-Lehmer, reduce mod 2^p - 1 by folding the top p bits onto the bottom p bits: x -> (x & M) + (x >> p) (twice if needed), no division.
Fold 2 (the wheel): trial factors q = 2kp + 1 taken only from k-classes mod 4620 (= 4 x 3 x 5 x 7 x 11) with q = +-1 (mod 8) and q not divisible by 3, 5, 7, 11 (the classes that can hold
a factor; the rest are skipped at once).
Association: every factor found gets its string type: q = 1 (mod 3) splits at rho (a prime string there), q = 2 (mod 3) does not; q = 1 (mod 4) splits at i, q = 3 (mod 4) does not.
Validation (lock rule, before the long run): for every prime p <= 5000 the folded engine gives the same prime/composite answer as D2580's LL (and the same factor when trial factoring decides);
speed ratio measured at p = 9689, 19937, 44497. If any answer differs: STOP.
Long run: folded engine, two workers, 90-minute wall clock from its start; D2580 is stopped (its partial index kept as D2580-partial). Pass rule: found exponents = the known list up to the
largest p fully tested; every rho string verifies. Output: geometry/mersenne_index_v2.json (+ the factor association table).
