# PREREG C439 PRIZEMONEY - fold the other cash-prize problems into the prize engine, and record every money route (written 4 Dec 2026 ~09:50Z, before computing)
Danny 03:43 CT: "Fold in millennial prizes and other money".
STANDING LABEL: numerical evidence is not proof; no computation here can win any prize (each pays only for a refereed proof or counterexample).
1 Engine: prize_fold.py gains beal() and collatz(); `python wheel.py prize` runs them with the seven Millennium problems; `python wheel.py nodes` ends with
  `prize_fold.py quick` (teeth + Beal + Collatz, minutes) - the full Millennium run stays on `wheel.py prize`.
2 BEAL ($1,000,000, AMS; A^x + B^y = C^z, x, y, z > 2 -> A, B, C share a prime): exhaustive search A, B <= 200, x, y in 3..7, all z >= 3 (table of perfect powers),
  coprime solutions = counterexample candidates (each re-verified with exact integers). TEETH: the search must find the known common-factor solutions
  3^3 + 6^3 = 3^5 and 2^3 + 2^3 = 2^4 (so it can see solutions); a planted coprime 'solution' in a test table must be flagged.
  Result label: evidence up to the bound (known to be far beyond: Norvig and others to bases 1000+).
3 COLLATZ (JPY 120,000,000 ~ $1.08M, Bakuage 2021): every n <= 1e7 reaches 1 (vectorised; stopping-time recursion on smaller verified values); total stopping
  times T(n); FOLD: the mean of T in 40 log-bins of n fitted by the heuristic law T = a ln n + b (random-walk expectation a = 2/ln(4/3) = 6.952) vs the generic cubic
  in ln n (law preferred if BIC better by > 2); PASS-evidence if a within 5 % of 6.952. TEETH: T(27) = 111, T(97) = 118, T(871) = 178.
  Label: evidence up to 1e7 (known verified to ~2^71).
4 MONEY LEDGER (cubemind_jobs/wheels/prizes.json + MONEY_LEDGER.md): every prize with amount, sponsor, what pays (proof / counterexample / publication rules),
  status, source URL and fetch date; plus funding routes open to an independent researcher (individual eligibility checked on the sponsor's page) and routes that
  need an institution (marked). Only sources opened on 3-4 Dec 2026 are cited as verified; others are marked 'from knowledge'.
