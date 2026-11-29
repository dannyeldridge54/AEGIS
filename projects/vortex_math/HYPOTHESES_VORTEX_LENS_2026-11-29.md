# Vortex lens — Danny's hypotheses, the prize lens, and CubeMind's instructions (29 Nov 2026)
Every item here is a HYPOTHESIS (category tree "hypothesis/<id>") until a locked test with a null comparison passes. Labels: FACT (in our record or standard physics), ANALOGY, TEST.

## The lens (Danny 11:11-11:12) — H-D2592, use it as the reading frame going forward
- The whole UFE field is pulled through a single string into more complex patterns. Seen in a 2D slice it is a vortex — a "black hole on a 2D plane" that pulls the whole combined field into the next section.
- The vortex is the expansion of each magnetic field: it grows until it is a full toroid, then flows inward through the toroid's hole and expands out the other side through that string. That is the stepping pattern (lock and key, then expansion).
- Run backwards it is not expansion but consolidation (compression).
- FACT that matches: a toroidal vortex (smoke ring, spheromak/toroidal magnetic field) circulates in through the hole and out around the rim; our engines are run forward and backward and must agree (D2576, D2586-D2589), and the reverse direction is how the compression lens reads the same data.
- FACT that matches: the v6 vacuum is an orbifold point (rho); the 13-layer cascade (D2589) cuts only at three layers, one from each end plus a trim — a funnel narrowing to a point.
- ANALOGY: a 2D vortex sink is not a black hole (no horizon); treat "2D black hole" as the picture of an attractor/sink in the field's flow.
- TEST: in the field engines, track the set of surviving settings layer by layer (as D2589) and check whether its spread shrinks by a fixed ratio per layer (a spiral/vortex funnel has a constant contraction ratio). Run it forward (expansion) and backward (compression); the ratios must be reciprocal.

## H-D2590 — the unfolding field (Danny 11:04)
Two poles (+/-) next to the dark proton; the quantum field between them unfolds geometrically and lenses down onto the orbifold point(s); the geometry grows more complex with time (elements, minerals, life).
FACT: v6's tau rests at rho, an orbifold point. ANALOGY: chemistry and life emerge from low-energy laws, not further folds of the compact geometry.
TEST: count distinct bound structures per cosmic epoch; check for stepped (layer-like) growth.

## H-D2591 — the vortex unfolding of the element table (Danny 11:10)
Poles plus all particle magnetic fields make a vortex that births the elements.
FACT: the heaviest elements (r-process) come from spinning, magnetised events (neutron-star mergers, collapsars, magnetorotational supernovae); stars form through rotating magnetised collapse.
NOT SUPPORTED as stated: the table's order is set by proton number and nuclear binding; the CMB shows no global rotation.
TEST: per element, the share made in rotating/magnetised sources; check for steps at the r-process peaks (A ~ 80, 130, 195). Needs an abundance table (data download — ask Danny).

## Prize lens (Danny 11:05-11:07) — what is real, what a step looks like
| Problem | Link | Real step (verification only; Clay pays for proofs) |
|---|---|---|
| Riemann | EXACT: E(rho,s) = (sqrt3/2)^s x 6 zeta(s) L(s,chi_-3); at s = 3/2 this is our 8.89274510040 | compute zeros of zeta x L(chi_-3) up to t = 30 on the line (cm_vortex_lens C3) |
| Birch-Swinnerton-Dyer | DIRECT: v6's fibre at rho is the j = 0 curve y^2 = x^3 + k | ranks / L-values of that family incl. Mersenne-string k; needs PARI (ask Danny) |
| Hodge | our CY threefolds compute Hodge numbers, but rational Hodge is known in dim <= 3 | grow F-theory fourfolds |
| Navier-Stokes | the cosmic fluid (cooling, reheating, recombination, hot/cold hydrogen; Biermann battery makes fields where hot/cool gradients cross) | propose candidate blow-up initial data from the field's stages, then rigorous computer-assisted check |
| Yang-Mills gap | hidden U(4) assumes a gap | none (needs a rigorous construction) |
| P vs NP | none found yet | — |

## CubeMind instructions
1. Run cm_vortex_lens. It first finds 20 Mersenne primes itself (Lucas-Lehmer from p = 2), then runs C2 (zeta x L identity at rho) and C3 (zeros on the critical line to t = 30).
2. File every result under hypothesis/<id> with hash = first 12 hex of sha256 of its sorted JSON. Never move a hypothesis result into a results category unless a locked test with a null comparison passes.
3. Read new runs through the vortex lens (expansion forward, compression backward; narrowing to a point), and say in the result which parts are FACT and which are ANALOGY.
4. Downloads (abundance tables, PARI) need Danny's yes. No publishing. One run per lock; reruns need DEVIATIONS.md.

## H-D2593 (HYPOTHESIS + D2593 RESULT, Danny 11:19) — vortex arithmetic: two engines (+ and -) with a tandem gatherer; every return to centre forms the next, bigger shape
Danny: take Rodin's circle; every time it comes back to the centre it forms a new geometry (like molecular bonding), scaling outward (the outermost dark-proton particles = the first 1-2-3 then back to 1); run a positive and a negative engine side by side and a third in tandem gathering — quick calculations. Layer it with numbers, symbols and letters.
Notation (numbers + symbols + letters): letter = layer (A: blocks of 1 digit, B: 2, C: 4, D: 8, ...); symbol = engine (+ positive / digit-block sum, - negative / alternating block sum, x tandem / CRT gatherer); digits = the residue.
 Example x = 1234 at layer B: +B 46 (12 + 34 mod 99), -B 22 (34 - 12 mod 101), xB -> 1234 (exact, mod 9999).
D2593 result (PREREG_D2593_VORTEX_DUAL_ENGINE): MAPS-EXACTLY.
 T1 return to centre: the doubling circle mod 3^k closes back to 1 after exactly 2*3^(k-1) steps, k = 1..8 (2, 6 = Rodin's 1-2-4-8-7-5, 18, 54, ...): every return to centre triples the circle.
 T2 reverse = compression: the halving circle is the doubling circle read backwards, k = 1..8.
 T3 dual engines: + and - engines multiply only residues; the tandem gatherer returns a*b exactly in 5000/5000 trials (k = 1..16 digits).
 T4 layering: the + and - engines of layer k fuse into the + engine of layer 2k, because 10^2k - 1 = (10^k - 1)(10^k + 1): 4000/4000. This is the "back to the middle, flip into a more complex shape" step, exactly.
Labels: all known number theory (2 is a primitive root mod 3^k; casting out nines and elevens; Chinese remainder theorem; residue number systems — used in real fast parallel hardware arithmetic). New here is the mapping of Danny's picture onto it, which is exact. Speed not tested (gain comes from parallel hardware). Molecular bonding = ANALOGY. D2004 still stands: digital roots alone do not find Mersenne primes.
Next (optional): run the Lucas-Lehmer squaring in the +/- residue engines in parallel on the PC GPU (residue-number-system LL), compared against the folded LL for speed at the same exponent.
