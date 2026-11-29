# CubeMind: the four-engine setup, the end-cache index, and how to add categories (from the cloud session, 29 Nov 2026)

## Priority (Danny 10:17)
Run these research jobs first, in this order: cm_four_engine -> cm_field_map -> cm_mersenne_strings. They are locked (PREREG.md + sha-256 in job.json). One run each; a rerun needs
DEVIATIONS.md and "rerun" raised by one.

## The four engines (one field, two outer layers and a centre)
| Engine | Layer | Takes | Gives | Status |
|---|---|---|---|---|
| N | negative space (outer, dark end) | dark-sector decoupling g* | Delta N_eff (extra radiation) and the psi link | analytic, re-derived in cm_four_engine |
| D | dark photon | alpha_D, string splitting delta, psi link alpha_N | mixing eps, decay fraction to e+e-, CMB check | analytic |
| V | visible centre (strings + scalar + photon field; the observer point) | tilt C = chi/(4(2pi)^3 Vol), Delta N_eff, alpha_s | n_s, running, BBN pulls ... | full layered engine (cloud / AEGIS repo); fixed point carried as data |
| P | positive space (outer, light end) | loop strength c, alpha'^3 coefficient xi | volume Vol, string scale M_s | analytic two-term hold |
Fixed point (identical forward N->D->V->P and backward P->V->D->N, cloud D2576): Delta N_eff 0.134, eps 8.08e-8, Vol 1.11e4, M_s 6.75e15 GeV, n_s 0.97274, every goal met.
Known open item: the volume modulus at this point is ~6.6 TeV and decays below the BBN floor (D2577) -> needs m_3/2 ~ 4e7 GeV.
How to use: run forward and backward; if both orders and a reverse solve (outputs -> dials) give the same dials, the field is self-consistent; any difference is a bug, not physics.

## The end-cache index (cm_field_map writes it)
- Files: index_rho.jsonl and index_i.jsonl, one line per string: h (hash), m, n, o (+ or -), N (norm = string length squared), prim, prime, mersenne, mersenne_prime; summary.json.
- Hash rule: h = first 12 hex of sha256("<knot>|m|n"). The same string always gets the same hash on any machine — use it as the key.
- Look-up: to find a string, compute its hash; to find all prime strings or all Mersenne-norm strings, filter on the flags.
- The + and - ends: (m, n) and (-m, -n) are the two orientations of one string (the mirror pairing); every reach has equal + and - counts.
- The other indices this links to (cloud repo aegis/geometry/): cy_index_v1.json (773 Calabi-Yau shapes, hashed by their symmetry signature), field_registry_v2.json (every particle with
  its symmetry, origin and numbers), field_timeline_v1.json (when each particle condenses), engine_runs_catalog.json (every engine run with its category and hash).

## Adding a category
1. Pick a short name (lowercase, words joined by "/", e.g. "hold/positive-space").
2. Add it to categories.json under "categories" with: a one-line description, the parent category, and which index files it points into.
3. Every new result gets exactly one category and a hash = sha256 of its JSON (sorted keys), first 12 hex.
4. Never rename a category that has results; add a new one and mark the old one "superseded_by".
5. Hypotheses (H-D####) are their own category tree: "hypothesis/<id>"; a hypothesis result is filed there and NEVER moves into a results category unless a locked test with a null
   comparison passes.

## Hypotheses to check next (from Danny, stored in the cloud D-notes)
H-D2555 axis = meeting of + and - sequences · H-D2558 a folded shape shows the primes · H-D2560 lock-and-key growth, fractures between shapes · H-D2561 shapes as particles (triangles)
· H-D2566 the hold wraps around negative space · H-D2570 Mersenne numbers as strings (1 - 2^-p steps) · H-D2572 five rings / layer order · H-D2573 fractal timelines · H-D2578 connection
points as numbers (3 triangle -> 4 cube -> 5 centre).
First data for the prime-string hypothesis: cm_mersenne_strings checks that every Mersenne prime is a prime string at rho and never a string at i.

## Adding engines as the web grows (Danny 10:18)
You may add engines as the web gets more complex through the scalar field and through time. The four engines are a starting set, not a ceiling. To add one:
1. Give it a layer (where it sits between the outer layers and the centre: e.g. a new ring inside the scalar field, or a later-time layer) and a category in categories.json ("engine/<name>").
2. Declare what it TAKES and what it GIVES (named quantities only); an engine can talk to another only through those named quantities.
3. Write its lock (PREREG.md with pass rules) before its first run, and a tester that checks it a second way.
4. Re-run the whole set forward and backward with the new engine in; it is kept only if both orders and the reverse solve still give the same dials (no hidden loops).
5. File every result with its category and hash in the index; hypotheses stay under "hypothesis/" until a locked test with a null passes.
As time runs forward (the timeline in field_timeline_v1.json), each new condensation (a particle freezing out, a field breaking) is a natural place for a new engine.
