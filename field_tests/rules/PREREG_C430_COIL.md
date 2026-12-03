# PREREG C430 COIL - Rodin-coil pattern in the engine's geometry (LENS track; written before computing)
Coil pattern (builder guide): 12 stations; wire steps 5 (gcd(5,12)=1 -> full {12/5} star); a second wire runs the other way; every 3rd position empty = the 3-6-9 axis; the doubling circuit 1-2-4-8-7-5 is the order-6 cycle of units mod 9.
Engine object: the lead geometry's isolated singular point C^3/Z12 (ufe_derive.d_A5c, WEIGHTS_LEAD -> weights (7, 2, 3), n = 12).
T1: a Z12 weight w acting on 12 stations traces: w in {5,7} -> the full 12-star (the coil winding; 7 = the 5-star run backwards); w in {2,10} -> a 6-cycle (doubling-circuit length); w in {3,9} -> the 4 positions {0,3,6,9} (the 3-6-9 axis).
Statistic: does the triple contain all three roles (one each)? Null: all Calabi-Yau Z12 triples (a,b,c in 1..11, a+b+c = 0 mod 12, unordered); p = fraction with all three roles.
T2 (descriptive): WP4 weights (7,2,12,6,3): digital roots split into coil digits {7,2} and axis digits {3,6,3}; binomial chance of >= 3 of 5 multiples of 3 at rate 1/3.
Labels: LENS-MATCH if p < 0.01; LENS-HINT if p < 0.05; LENS-NULL otherwise. One test (T1) scored; T2 descriptive.
