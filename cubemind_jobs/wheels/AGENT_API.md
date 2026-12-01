# The sieve: agent API
For a person or an AI agent (Claude, CubeMind). Send one JSON request and get one JSON answer back.

**How to call it**

| Mode | Command | Use |
|---|---|---|
| one request | `python -m sieve.agent '{"verb": "...", ...}'` | single call |
| quick paste | `python -m sieve.agent --text "zeta(s) = 0"` | same as the `examine` verb |
| warm server | `python -m sieve.agent --serve` | one JSON request per line on stdin, one answer per line on stdout; answers in milliseconds once warm |

Run every command from `/home/claude/wheels` (the repo copy is `cubemind_jobs/wheels`).

**What comes back**
- `{"ok": true, "result": ...}` on success.
- `{"ok": false, "error": "plain words"}` on failure. Errors are never stack traces.

**What you can paste**
- Plain text works: `^`, `×`, `·`, `−`, `²`, `√`, `π`, `ζ`, `Γ`, Greek letters, and implicit multiplication.
- Separate several equations with `;` or new lines.
- Code-like text is refused (`__`, `import`, `lambda`, `exec`, `eval`, `open`).

## Verbs
| Verb | Request | Answer |
|---|---|---|
| lens | `{"verb": "lens", "name": "golden"}` (name optional) | every test lens on every dimensionless set of the field, with hits, what chance gives, and the Holm-corrected p; plus the fact and analogy readings (SIEVE_MASTER_PLAN 16.3) |
| pattern | `{"verb": "pattern", "terms": [1, 2, 5, 13, 29]}` or `{"verb": "pattern", "value": "2.41421356"}` | the matching sequence families, the recurrence with its next terms and growth rate (golden or silver flags), the polynomial degree, OEIS ids when the file is installed; or a named constant with its continued fraction |
| cipher | `{"verb": "cipher", "text": "Wkh vlhyh..."}` | IC, χ², English-likeness and base decodings, then the Caesar, Atbash, rail fence, Vigenère and substitution breaks; the simplest that reads best wins (classical ciphers only; see PATTERNS_AND_PUZZLES.md) |
| examine | `{"verb": "examine", "text": "n_s = 1 - 5/(4(N+0.625))"}`; options: `values`, `solve_for`, `depth`, `generic`, `cross` | symbols, functions, class, simplest solution, symbols matching UFE names (N → infl_Nstar), structure tree with values and shares, symmetries / limits / zeros, prize lenses that apply, UFE units with the same equation shape |
| fit | `{"verb": "fit", "text": "T = sqrt(k*a^3)", "data": {"a": [...], "T": [...]}, "params0": {"k": 1}, "sigma": [...]}` | parameters with errors, χ²/dof, p |
| compare | `{"verb": "compare", "texts": ["y = a*x^b", "y = c0 + c1*x + c2*x^2"], "data": {...}}` | ranking by BIC; the simplest within ΔBIC < 2 wins, with the reason |
| dissect | `{"verb": "dissect", "text": "E = m c^2", "values": {"m": 1, "c": 3}}`, `{"verb": "dissect", "cand": "quiver_onehost_lbu"}` or `{"verb": "dissect", "node": "U72:dark_rec_T_GeV"}` | the term tree with values and shares; or the UFE layers and patterns; or one equation inside a unit |
| explain | `{"verb": "explain", "node": "U39:lvs_barrier"}`; also `"R3"`, `"field"`, `"U72:dark_rec_T_GeV"` | the plain-words chain: value ← terms ← inputs ← dials, with what tests it and what moves it |
| explore | `{"verb": "explore", "lens": "riemann", "options": {"T": 200}}` or `{"verb": "explore", "text": "zeta(s) = 0"}` | lens probes; each carries an honest label |
| ufe | `{"verb": "ufe", "spec": {...intake spec...}}` | F0–F4 report (the prereg is locked first); see `sieve/specs/` for examples |
| query | `{"verb": "query", "what": "holds", "name": "U39:lvs_barrier"}`, `"moves"` + a dial, or `"rail"` | the dials that move a light, the lights a dial moves, or the rail settings |
| timeline | `{"verb": "timeline", "cand": "quiver_onehost_lbu"}` | rings Big Bang → today: what each holds, what it hands on, and the energy shares of baryons, dark matter, radiation and dark energy through time |
| solve | `{"verb": "solve", "pack": "sequences", "options": {"opts": {"n": 800}}}` | category report, totals, submission path |
| status | `{"verb": "status"}` | last runner cycle, parity, tests |
| run | `{"verb": "run", "steps": [{...}, {...}], "continue": false}` | the steps in order; an agent's instruction list |

**Lens names:** riemann, navier_stokes, yang_mills, bsd, hodge, p_vs_np, poincare.

## Adding a new problem pack (for example Santa 2026)
Write `sieve/packs/<name>.py` with these functions:
- `items(opts)`
- `features(item)`
- `SOLVERS = [(name, cost, fn)]`
- `score(item, sol)` (lower is better)
- `complexity(sol)`
- `valid(item, sol)`
- optional: `write(best, path)`, `truth(...)`

Then call `{"verb": "solve", "pack": "<name>"}`.

- **Unknown file formats:** `sieve.pack.generic_features(path)` categorizes them before a specific adapter exists.
- **Resuming and changes:** results persist in `cloud_runs/packs/<name>.sqlite`. They never go backward, and a changed item voids its old best.
