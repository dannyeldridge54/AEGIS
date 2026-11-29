# PREREG D2593 — Rodin-style vortex arithmetic as a dual (+/-) engine with a tandem gatherer (Danny 11:19, hypothesis H-D2593)
Locked 29 Nov 2026 before computing. Known prior: D2004 (Rodin digit/digital-root rules do NOT filter Mersenne exponents). This tests a different, arithmetic claim: that the "return to centre" structure can do exact fast calculation.
T1 return-to-centre scaling: the doubling circle 1-2-4-8-7-5 is the orbit of 2 mod 9. Claim: the orbit of 2 mod 3^k closes back to 1 after exactly 2*3^(k-1) steps for k = 1..8 (each new layer triples the circle). Pass: all 8.
T2 reverse = compression: the orbit of 2^-1 (halving) mod 3^k is the doubling orbit read backwards, k = 1..8. Pass: all 8.
T3 dual engines: positive engine P_k(x) = sum of the k-digit blocks of x, reduced mod 10^k - 1 (generalised digital root, "casting out nines");
 negative engine N_k(x) = alternating sum of the k-digit blocks, reduced mod 10^k + 1 ("casting out elevens"); tandem gatherer G combines the two by the Chinese remainder theorem into x mod 10^(2k) - 1.
 For k = 1, 2, 4, 8, 16 and 1000 random products a*b with a, b < 10^k: G must return a*b exactly, computed only from the residues of a and b in each engine (multiply residues, never the full numbers). Pass: 5000/5000.
T4 layering: the two engines at layer k fuse into the positive engine at layer 2k, since 10^(2k) - 1 = (10^k - 1)(10^k + 1). Check that G_k(x) = P_2k(x) for 1000 random x < 10^(4k), k = 1, 2, 4, 8. Pass: 4000/4000.
Labels: T1-T4 are known number theory (2 is a primitive root mod 3^k; casting out nines/elevens; CRT; residue number systems). The test is whether Danny's picture maps onto them exactly. Speed claim NOT tested here (a residue system's speed gain is parallel hardware, not Python).
Verdict: MAPS-EXACTLY (all pass) / PARTIAL (name failures).
