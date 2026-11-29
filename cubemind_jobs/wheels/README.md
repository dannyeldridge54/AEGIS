# Wheel Engine v2 (29 Nov 2026)

Equations go in as people write them (Greek letters, superscripts, `4(2π)³`). Every symbol, number, operator, exponent and constant becomes a token on a wheel. Lenses read each wheel, the wheel spins to a number, and the search can also run in reverse, from data back to an equation.

## Files
- `wheel_engine.py`: the engine (tokenizer, lenses, wheels, strings, tilt, reverse spin, vocabulary, constant recogniser).
- `practice_run.py`: first run on four AEGIS equations (U3 tilt, U9 gravitino, U5 volume mode, string scale). Run from the AEGIS repo root, because the step-back check uses the repo's own n_s evaluator.
- `improve_run.py`: the improvement round with speed measurements. Runs anywhere.
- `*_results.json`: the outputs of both runs.

## What each part does
| Part | Reads | Gives |
|---|---|---|
| Tokenizer | text, unicode, implicit multiplication | tokens sorted into 7 kinds, placed on rings by depth |
| Two settings | as written / canonical | keeps your symbols, and also the simplified maths |
| Lenses | structure, scaling, units, numbers | size and depth; power of every dial; dimension check; near-famous numbers (flag only) |
| Spin, spin-up, step back | dial values | output; sweep of every dial ±50%; comparison to the target |
| Strings, chains, hubs | the whole board | shared dials; one wheel's output feeding another; most-shared dial |
| Tilt | the board's response matrix | stiff and sloppy directions (SVD) |
| Vocabulary | every wheel | one id per token across the board; encode and decode both ways |
| Reverse spin | data | best equation by description length, with a shuffled-data random control |
| Constant recogniser | a fitted number | shortest clean form (integers × π^k × 2^j), with its own random control |
| Compression | a wheel plus its data | equation bits vs raw-data bits |

## Results
- The step back gave n_s = 0.9727437 from the tilt wheel, exactly the repo's value (difference 0).
- Reverse spin recovered `χ¹·Vol⁻¹` from noisy data that included decoy dials (p = 0.02 against shuffled controls). With 4 dials it searched 14,641 arrangements in 0.05 s. Pure noise was correctly rejected (p = 0.78).
- Speed: v2 is **243× faster** than the one-at-a-time loop, and 32× faster than v1, with the same answer.
- Hub: Vol sits on all four wheels. Chain: U9's gravitino mass feeds U5's volume mode.
- The constant recogniser read the fitted constant as 1/(32π³) = 1/(4(2π)³), only 0.008% off. **But its random control gives p = 0.42**: random numbers find equally short forms that often, so a clean-looking form is not evidence on its own.

## v3: the control panel (`Board`)
- `add`, `remove`, `swap`, `restore` change wheels at any time. A wheel with no equation yet still sits on the board, carrying its mark.
- Switches: lenses on and off, `auto_strings`, `as_written`. Dials: `set`, `freeze`, `unfreeze`. Manual wiring: `wire(src, out, dst, inp)`.
- `EngineWheel` wraps any computation (for example the repo's n_s evaluator) so it wires in like an equation wheel.
- `spin` fires wheels in dependency order and lists exactly which dials each unspun wheel still needs.
- `shadow_all` takes each wheel off in turn and shows what stops. `tilt` gives the stiff and sloppy directions. `save` and `load` handle the whole board as JSON.
- `units_fix` proposes the missing factor when the two sides of an equation disagree in units. `reverse_sums` searches constants plus up to two terms of the form x^p or ln x.

## v4: speed and coverage
- `memoize`: an engine wheel never computes the same input twice.
- `Surrogate` + `fast_wheel`: a checked stand-in for a slow wheel. It is checked at points it never saw, covers only the outputs that pass, and is refused if the check fails.
- `spin_changed` re-fires only the wheels whose inputs moved.
- `propagate` carries uncertainty from dials to outputs. `solve_for` and `window_to_dial` run a wheel backwards. `light` gives IN / EDGE / OUT against a data band.

### Round 3 results (`board_run.py`, `speed_run.py`; run from the AEGIS repo root)
- All 22 goalposts are on the board and 5 spin. U10 and U11 are wired but missing dials; the board names them. U3 and U9 are load-bearing.
- A sweep of the n_s wheel took 5.75 s with the real engine and 0.003 s with the stand-in (~1800×). An array of 10,000 points runs ~13 million× faster per point. The fast and real results agree to 1.2e-6.
- **The repo's `running` output jitters by ~0.4% from point to point.** That is numerical noise in the evaluator, so its stand-in was refused. Its n_s noise floor is ~1e-6, which sets the stand-in bar at 1e-5, still 300× under the data error.
- Changing W0 re-fires only U9. n_s is IN for CMB+DESI (z −0.02) and P-ACT-LB (z −0.82), and EDGE for CMB alone (z +1.42).
- The units fixer found a deliberately dropped M_P. `reverse_sums` recovered N* = 50.0 + 0.3333·ln T_rh, read the coefficient as 1/3, and rejected noise.

## v5: Wheel Memory (`wheel_memory.py`, `memory_run.py`), the layer that feeds CubeMind
Every wheel fire goes recall → compute → record. There are five layers: exact recall by fingerprint (the repo's `store.py` key scheme); `KIND:VALUE` tokens (CubeMind's `cm_tokenize` style); an inverted index over every token; merges learned from verified runs; and stand-ins refit from stored runs.
- **Sweep:** 576 board spins means 5,760 wheel fires, of which only **132 were computed**; the rest came from memory. The repeat sweep ran 81× faster (4.2 s → 0.05 s).
- **Index:** field queries answer in under 1 ms. For example, 11 of the 16 χ × volume n_s runs sit inside CMB+DESI 2σ.
- **Merges:** it learned `1/√Vol` (`Pow+Vol+−1/2`) as a single piece shared by U5 and U10a, which cuts U5's description from 28 to 17.5 bits.
- **Learning curve:** the n_s stand-in built from stored runs improves from 0.35% error (2 runs) to 6.5e-5 (4 runs) to 1.5e-6 (6 runs), then flattens at the engine's own noise floor.
- **Export:** `cubemind_wheels/` holds 132 records and 165 vocab entries, with zero round-trip mismatches and zero duplicate hashes: **PASS**.

## v6: upgrades without a reset (`upgrade_run.py`)
- **Raw runs are the ground truth and are never thrown away.** Tokens, the index and merges are *filing*: `refile()` rebuilds them from the raw runs under a new tokenizer without recomputing any physics. All 132 memories were re-filed in 0.03 s, versus 4.3 s to recompute (133×).
- **Token IDs are append-only.** 94 slots are reserved up front: 30 named kinds (LIGHT, TENSION, UNITS, NOISE, CONVERGE, FRAGILITY, SOURCE, LANG, …) plus 64 spares. After the upgrade, **every v1 token kept its ID**; new tokens start at 259. What CubeMind has already learned stays valid.
- `supersede()` marks a corrected run instead of deleting it. The run stays on record but drops out of searches and learning. This was tested and then reverted; no real correction is claimed.
- **First use of the new filing.** Cross-filing U3 and U4 shows that n_s is inside both CMB+DESI and P-ACT-LB for χ 12 and 14 at the AdS volume, and for χ 20 and 22 at the uplifted volume. That matches D2615's centring at χ 20 for the uplifted volume.
