# D2631 deviations (written before the rerun)
D1. Run 1 FAIL (6 of 30 points, all at t >= 14): V1 off by 2e-7 to 8e-7 relative, while V2 and V3 agree to 1e-17.
 Cause: V1's lattice cutoff Q < 14 leaves a tail ~ e^(-14 pi) that is multiplied by 1/|Gamma(s)| ~ e^(pi |t|/2) (1.8e9 at t = 14).
 The cutoff must grow with |t|.
D2. Fix (V1 only): Q < 14 + |Im s|, lattice range R = 12 + int(|Im s|). No change to V2, V3, the points or the tolerance.
D3. Run 1 stays on record as FAIL; one rerun, verdict from it.
