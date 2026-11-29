# PREREG D2551 — the packing ladder for nuclear shells: does packing (+ a magnetic-type coupling) reproduce the magic numbers with nothing fitted, and where does it put the next ones?
Locked 29 Nov 2026 before computing. Danny 08:36/08:42: superheavy elements via the growing-shapes / packing approach; "make a checklist ... and run it through the engine".
## Checklist
1. Target (data, standard): magic numbers 2, 8, 20, 28, 50, 82, 126 (protons and neutrons; 126 neutrons only observed).
2. Rung 1 — pure packing: identical spin-1/2 particles filling an isotropic 3D oscillator (the packing of states in a sphere): shell N holds (N+1)(N+2); closures = cumulative sums.
3. Rung 2 — packing + magnetic-type coupling (spin-orbit, Danny's magnetism term D2500): ONE qualitative rule, no parameter: in every shell N >= 3 the top level j = N + 1/2
   (2N + 2 states) drops into the shell below. Closures = cumulative oscillator count of shells 0..N-1 plus 2N + 2 ... computed in code from the level list, not from a formula.
4. Score: PASS if rung 2 reproduces all 7 target numbers exactly with no parameter; FAIL otherwise. Rung 1 is reported (expected to fail beyond 20).
5. Predictions (recorded BEFORE any comparison): the next two closures from rung 2.
6. Honesty checks: (a) rung 2 is the Mayer-Jensen shell model (1949) — not new physics; the content is the mapping to our ladder; (b) no Coulomb term, so proton closures above 82 are not
   predicted separately (literature: Z = 114, 120 or 126 depending on the model — reported, not scored); (c) deformation ignored.
