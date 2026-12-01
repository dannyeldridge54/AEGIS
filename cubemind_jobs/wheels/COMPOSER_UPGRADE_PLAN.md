# Composer upgrade plan (written 2026-12-01, after C249)

## Where the time goes now (mirror candidate, one composer run ≈ 55 s)
| movement | time | note |
|---|---|---|
| breathe | ~29 s | 17-point dial grids plus bisection, spawn pool, reuse signatures |
| lungs | ~15 s | was 141 s |
| post (gates, scanner, thread, sound) | ~10 s | was 31 s; thread x1.9 in C249 |
| controls + teeth | rest | |

## Speed levers, in order of payoff
1. **sound.fit_drift**: the Nelder–Mead in the direct u58/_u58 fits costs about 7.8 s. Replace it with the linear-map chi2 already in sound.py (closed form) and keep Nelder–Mead only as a check every Nth turn.
2. **Per-spin engine overhead**: field.wire takes 18 ms per call. Memoise it on the dial tuple, as _mh_memo does.
3. **Breath reuse signatures**: hash only the units a dial actually feeds, so a dial that touches one unit doesn't re-breathe the rest.
4. **A compiled stiff solver** (numba or scipy LSODA with a Jacobian) for thread.run and the darkmirror X_e solve. Only worth it if 1–3 leave breathe on top.
5. **Rejected:** fewer probe points (C246): only 10–15% fewer spins, and 42% of dials shifted.

## Correctness items
- **Two M_s conventions in use:** u9win uses g_s^{1/4} M_P/√(4π Vol), while the AD cutoff uses M_P/√Vol. Pick one, then lock it with a prereg plus a control.
- **U6 per-volume table (C247):** being built now. Wire it in once its control passes (within 2% of the d2616 rows).
- **U11 table and U37 W0 window:** still typed-in literals. Move them to the registry, as was done for U9w.
- **u9win control:** it isn't fully independent of the unit. Give it a published-case check.
- **regress coverage:** add the post-stage outputs (thread, sound) to the drift hash.

## Physics walls (not speed problems)
- **G24 asymmetry:** no working mechanism on any candidate. AD fails once the cutoff is M_s.
- **G49/G50 inflation:** the blow-up exit gives N* ≈ 47, so n_s is about 5σ low.
- **G65 cores:** structural.
- **G33:** leftover moduli.
