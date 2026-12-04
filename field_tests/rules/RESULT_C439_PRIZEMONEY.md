# RESULT C439 PRIZEMONEY (PREREG_C439_PRIZEMONEY + DEVIATIONS D1). Teeth: fold 2/2, money 4/4 (Beal finds 3^3+6^3=3^5 and 2^3+2^3=2^4; planted coprime hit flagged;
# Collatz T(27)=111, T(97)=118, T(871)=178). No computation here can win any prize; evidence only.
BEAL ($1M, AMS): A, B <= 200, x, y in 3..7, all z >= 3: 0 coprime counterexamples; 153 common-factor solutions (as the conjecture allows). 0.4 s.
COLLATZ (JPY 120M, Bakuage): every n <= 1e7 reaches 1; longest 685 steps at n = 8,400,511 (the known record below 1e7). Fold: mean total stopping time vs ln n -
 the law a ln n + b; a = 10.79 +- 0.14. As locked (6.952, shortcut-map constant) FAIL; after the disclosed convention fix D1 (standard steps: 10.428) 3.5 % off ->
 pass-evidence. 4.3 s.
ENGINE: `python wheel.py prize` now runs the 7 Millennium problems + Beal + Collatz; `python wheel.py nodes` ends with `prize_fold.py quick` (teeth + Beal + Collatz).
MONEY: cubemind_jobs/wheels/prizes.json + MONEY_LEDGER.md: 5 prizes (Clay x6 problems, Beal, Collatz, abc-flaw [terms unverified], Hutter) and 4 funding routes; the one
 open to an independent researcher with no institution is Emergent Ventures (mercatus.org, fetched 4 Dec 2026; AI-written applications are not accepted).
