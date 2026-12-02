# PREREG C362 — other potential shapes and a coupling that grows with time (locked 2026-12-01 ~19:10 CT, before computing)
Follows C361 (exponential, constant beta: MISS). Same protocol and PASS rule as C361 (board lights judge the CPL projection; every IN light stays IN; U63 re-read on
the canonical field; CMB recomputed at the winner), over:
  potentials: exp V0 e^(-lam phi); hilltop V0 (1 - (phi/mu)^2/2) [phi starts at mu*1e-3]; pNGB V0 (1 + cos(phi/f)) [phi starts at f*0.1]; inverse power V0 phi^-n [phi starts at 1].
  coupling: constant beta (|beta| <= 0.066), or growing beta(a) = beta_today * a^3 with |beta_today| <= 0.20 (Antusch-King-Wang-type: |beta| at recombination < 1e-9,
  so the CMB bound holds; 0.20 is the largest value in the literature cited by 2611.12792).
Grid per shape: its slope parameter (lam, 1/mu, 1/f or n) on 12 values x beta on 9 values; best by fewest broken lights, ties by distance to the record's (w0, wa).
Labelled: the growing-coupling bound is a literature value, not a derived limit; a PASS with it carries a predicted fifth force 2 beta_today^2 today.
