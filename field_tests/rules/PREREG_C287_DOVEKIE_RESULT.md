# C287 result (scored 2026-12-01, after the lock; implemented as a sieve data rail)

## Implementation
- U18 and U62 read the DES slot through `regcache.slot('DES_SN', ...)`.
- The default is DES-Dovekie (`DESI_w0wa_DESDovekie`). DES-SN5YR stays available as the other option on the rail (`{'data:DES_SN': 'DESI_w0wa_DESY5'}`).
- `DESI_w0wa_DESY5` is marked superseded in the registry.

## Check
The hand computation of the DES-slot Δχ² at (−1, 0) gives 15.8072. The unit gives 15.8072, so they agree.

## Predictions (locked) vs results, at the thread ≈ ΛCDM (w0 −1.000, wa 0.000)
| Prediction | Locked | Result |
|---|---|---|
| U18 DES-slot Δχ² | about 15.8 (was 21.0), OUT | 15.807, OUT ✓ |
| U62 DES σ | about 3.6 (was 4.31); U62 stays OUT | 3.561; U62 OUT ✓ |
| Light flips | none | none ✓ |

## At the fitted state of record (lbu)
The knob-held thread is w0 −0.794, wa −0.792. The DES-slot Δχ² falls from 0.580 to 0.119 and the U62 DES σ from 0.317 to 0.072. Both lights stay IN, and the score stays 12.

Parity between the sieve and lungs.score: PASS.
