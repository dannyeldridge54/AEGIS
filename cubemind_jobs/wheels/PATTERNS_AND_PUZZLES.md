# The sieve: patterns, puzzles and classical ciphers
Code: `sieve/patterns.py` (self-test T10).

Agent verbs:
- `{"verb": "pattern", "terms": [...]}` names a run of integers.
- `{"verb": "pattern", "value": "2.4142..."}` names a constant.
- `{"verb": "cipher", "text": "..."}` analyses a text, then breaks it.

## What is built (2026-12-01)

**Integer sequences**
- 30 built-in families, matched exactly or as an affine copy (a·s + b):
  - primes, Fibonacci, Lucas, Pell, Pell–Lucas, tribonacci, Padovan, Perrin;
  - Markov, Catalan, Motzkin, Bell, partitions;
  - triangular numbers, squares, cubes, powers of 2 and 3, factorials;
  - Mersenne exponents, perfect numbers, φ(n), σ(n);
  - Collatz steps, look-and-say lengths, the vortex doubling cycle mod 9 and digital roots.
- **Recurrence finder.** Berlekamp–Massey finds the shortest linear recurrence. It is trusted only when the data is at least twice the order. It also gives the next terms and the growth rate, with flags for golden, golden² and silver.
- **Polynomial finder.** Finite differences find the degree of a polynomial in the index.

**Constants**
- mpmath `identify` against π, e, φ, the silver ratio, √2, √3, ln 2, ζ(3), Euler's γ and Catalan's constant.
- Checks for whole-number powers of φ, the silver ratio, π and e.
- The continued fraction: golden is all 1s, silver is all 2s.

**Classical ciphers**
- The analysis comes first:
  - index of coincidence: 0.066 means English letters, about 0.038 means random or polyalphabetic;
  - χ² against English letter frequencies;
  - quadgram English-likeness, built from word frequencies;
  - base64, base32, hex and binary decodings.
- Then the breaks are tried:
  - Caesar/ROT;
  - Atbash;
  - rail fence (2–10 rails);
  - Vigenère: key length from column IC, then each key letter by χ²;
  - simple substitution: steepest ascent over all 325 letter swaps, 12 restarts plus 150 kicks.
- The answer is the simplest method that reads as well as the best one.

## Out of scope, by design
- Modern encryption (AES, RSA, elliptic curves, hashes) is built so that analysis cannot break it.
- The bench does not attack keys, passwords or anyone's protected data.
- To learn how modern schemes fail when they are misused, the standard route is teaching sets such as the Cryptopals challenges, run on your own copies.

## The strategies people use

| Field | Strategies |
|---|---|
| Integer sequences | differences and ratios; linear recurrences (Berlekamp–Massey, Padé/"guess" packages); generating functions; behaviour mod m and digital roots; lookup in the OEIS; superseeker-style transforms (binomial, Euler, Möbius) |
| Real constants | integer-relation algorithms (PSLQ, LLL); inverse symbolic calculators; continued fractions; RIES-style equation search |
| Laws hidden in data | symbolic regression (PySR, AI Feynman); BIC/MDL with "simplest wins", as in sieve.datafit |
| Puzzles and optimisation | search (A*, beam, simulated annealing, iterated local search); SAT/SMT solvers (z3, PySAT); constraint programming (OR-Tools CP-SAT); dynamic programming; categorise first, then race solvers per category (sieve.pack) |
| Classical ciphers | frequency analysis; index of coincidence; Kasiski and Friedman tests for key length; n-gram hill climbing or annealing; cribs (known words); transposition anagramming; homophonic solvers (the 2020 Zodiac Z340 solution used AZdecrypt) |

## Where the data sets are

| Data set | What it holds | How the sieve can get it |
|---|---|---|
| OEIS | about 390,000 integer sequences | `stripped.gz` from oeis.org, or the official GitHub repository oeis/oeisdata. The shell here cannot reach oeis.org; attach the file or OK a GitHub clone. It drops into `cloud_runs/oeis/stripped` and is used automatically |
| LMFDB | elliptic curves, modular forms, L-functions, number fields | lmfdb.org (API, downloads); feeds the BSD and Riemann lenses |
| Inverse Symbolic Calculator (Plouffe), RIES | millions of named constants | partly covered by mpmath identify/PSLQ |
| DLMF / MathWorld | special-function identities | reference |
| Project Euler, Advent of Code | thousands of puzzles with checkable answers | puzzle text is public; good test packs |
| Kaggle Santa competitions, Kaggle "Ciphertext Challenge" I–III | big puzzle sets; ciphertext sets with known classical ciphers | Kaggle download (needs your login or your files) |
| American Cryptogram Association, MysteryTwister | graded classical-cipher puzzles | public puzzles |
| Famous unsolved texts | Kryptos K4, the Beale ciphers, Dorabella, Voynich (EVA transcriptions) | public transcriptions; good stress tests, solutions not expected |

## Next steps
1. Install the OEIS file once it is supplied.
2. Add transposition (columnar), Playfair and homophonic solvers.
3. Add a Project Euler-style puzzle pack.
4. Add the LMFDB curve family for the BSD lens.
