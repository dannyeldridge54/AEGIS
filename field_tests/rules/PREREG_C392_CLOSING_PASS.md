# PREREG C392 — closing pass on the half-turn: vacuum, return half, budget (Danny 11:50 "do it all together"). Locked 2 Dec 2026 before computing.

Host: lead a723d5aa1c7b:x2 = P(7,2,12,6,3)[30], O7 at y3 -> -y3, invertible point P1 = y1^4 y2 + y2^15 + y3^2 y4 + y4^5 + y5^10.
Board inputs used as recorded: m_3/2 = 4.07e13 GeV, Vol = 4.15e4, H_inf = 1.067e12 GeV, D3 room 136, room_left 88 (C146), thread_static = 1.

Disclosure (gate 0): before this lock, CYTools gave chi(D_y3) = c2.D + D^3 = 64 + 16 = 80 on the resolved host, and the rebuilt ring
(c67_inputs) reports h21_- = 35, h11_- = 1, cluster {16: 2} swapped. These are geometry inputs, not test outcomes; no criterion below was chosen after them
except that T2 uses chi = 80.

T1 third count of polynomial h21_- (C386 discrepancy 35 vs 36). Exact rank mod p = 2^61-1 of the degree-30 Jacobian piece, split by y3-parity,
at (a) P1 and (b) a random y3-even polynomial (seed 392). Teeth: Fermat quintic R_5 = 101. Method is PASS if (a) reproduces the P1 Groebner count (36 even).
Verdict: the generic count (b) decides which of 35 / 36 is right (a flat family keeps the parity split; a mismatch between (a) and (b) is reported as is).

T2 Lefschetz: L = 4 + 2(h11_+ - h11_-) - 2(h21_+ - h21_-) must equal chi(Fix) = chi(D_y3) + N_O3 (+ other fixed components if the toric tool finds any).
With h11_- = 1: h21_- = 35 -> L = 68; 36 (twisted even) -> 72; 42 -> 96. PASS for the value(s) consistent with chi(Fix); N_O3 from sieve.toric (C309) if clean.

T3 vacuum at P1 with W0 != 0 (no-scale spectrum, 2007.10381 eq. 2.28: scalar masses (m_3/2 +- m_lambda)^2, m_lambda = singular values of Z_ab = e^{K/2} D_a D_b W).
(a) teeth: numerical Hessian of V = sum_a |Z_ab phi_b + W0 conj(phi_a)|^2 for random complex symmetric Z with a forced kernel must give (|W0| +- sigma)^2,
including mass |W0| on the kernel (tolerance 1e-6 relative).
(b) symmetry: the (0,3) flux direction (Omega's character) is allowed at P1 (G_SL-trivial, orientifold-allowed): PASS / FAIL.
(c) the 10 quadratically massless directions (4 polynomial + 6 twisted, C387/C388) then get m = m_3/2: no flat scalar unless m_lambda = m_3/2 exactly.
(d) moduli problem: m_3/2 > H_inf (not displaced in inflation) and decay temperature T_d = (m^3/M_P)^{1/2} > 5 MeV: PASS / FAIL.
Verdict CONDITIONAL on the explicit flux solve (G13/G26) actually giving W0 != 0 inside the room.

T4 board input fix: fold_h21m 35 -> 42 (ring rebuilt with h21m = 42): bulk_min 14.04 -> 16.77; U26 tadpole light: room_left 88 >= bulk_min. Report flips.

T5 D7 cost (estimate): h^{2,0}(D_y3) from Noether chi(O_D) = (D^3 + chi(D))/12, h^{1,0} = 0 assumed; tadpole-menace lower bound Q >= (7/16) n (2112.00013)
for fixing n D7 deformation moduli by worldvolume flux, compared with room_left 88. Reported as ESTIMATE.

T6 return half. (a) coupled dark energy: already tested C360-C364 (MISS: best (w0, wa) breaks U50/U58/U59) - NOT rerun (no reruns to chase).
(b) Lambda by flux scanning (estimate): Ashok-Douglas count log10 N_vac = (K/2) log10(2 pi L) - log10((K/2)!), K/2 = b3_- = 2(h21_- + 1),
L in {88, 136}, geometric factor set to 1 (unknown). Weinberg/BP need: N_vac >= 1e120. Reported for h21_- = 35 and 42; verdict ESTIMATE.
(c) kination: record has thread_static = 1 (no post-inflation roll) -> the C391 palindrome stands: reported.

T7 the remaining open items (G48, G49, G27, G45, G31, G09/G10, G52, G13/G26): requirement sheet only (what input closes each), no scoring.
