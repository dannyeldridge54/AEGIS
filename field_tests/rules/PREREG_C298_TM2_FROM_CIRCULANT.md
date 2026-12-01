# PREREG C298: does the lepton circulant (C295) also fix θ12? (locked 2026-12-01, before running)

## Reasoning (standard group theory)
- A Z3 circulant charged-lepton mass matrix is diagonalised by the Z3 Fourier ("magic") matrix.
- With any neutrino mass matrix that keeps the Z3-invariant vector (1, 1, 1)/√3 as an eigenvector, the PMNS keeps that vector as its second column. This is trimaximal mixing TM2.
- TM2 fixes sin²θ12 cos²θ13 = 1/3, so sin²θ12 = 1/(3(1 − sin²θ13)).

## Test
- Use sin²θ13 = 0.02195 (the wheel's anchor).
- Compare the prediction with sin²θ12 = 0.3036.
- The error used for the verdict is the experimental 1σ ≈ 0.012 (NuFIT 5.x/6.0 scale), not the wheel's looser 10 % flavour weight.

## Verdict
- **ADOPT** (a rail replacing knob_pmns12) only if |pull| ≤ 2 against the experimental σ, and the census rule holds.
- Otherwise **REJECT**: TM2 is recorded as disfavoured, and knob_pmns12 stays.
- TM1 (sin²θ12 = 1 − 2/(3 cos²θ13)) is reported for comparison only. TM1 does not follow from the Z3 circulant, so it is not adopted from this lock.

## Prediction (written before running)
**REJECT.** TM2 gives about 0.341, which is about 3σ high.
