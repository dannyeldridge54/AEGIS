# C281 deviations (the sieve fit layer, 2026-12-01)

## D1: hard conditions
C281 says a point that violates a theory condition is infeasible. Some conditions already fail at every island of record; for example U36:O3_poles is EDGE on lbu. Read literally, the rule would reject every step.

Implemented reading:
- No condition that holds at the start may fail.
- No condition that already fails may get worse (its margin may not increase).

## D2: acceptance objective
The acceptance objective is Φ = Σ r² over pulls, softplus bound penalties and discrete fallbacks, all in the same vector.

On top of that, the light score of record (scanner.score) may not get worse. C281's "χ² + bound penalty" is read as this one sum of squares.

## D3: Jacobian step sizes
- **LM iterations** use the h1 = 1e-3 central step only (speed).
- **The final Fisher** uses both h1 = 1e-3 and h2 = 3e-3 for the non-smooth flag, as locked.

## D4: discrete residuals
Lights the recording rewriter cannot trace carry a discrete residual: 0 for IN, 2.5 for EDGE, 3.5 for OUT. There are 54–57 such lights per candidate, listed in cloud_runs/SIEVE_PARITY.json. They enter Φ but have zero gradient. The next action is for the units to emit their pulls as outputs.
