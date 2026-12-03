# PREREG C435 PRIZEFOLD - the seven Millennium Prize problems run through the node engine's fold-in (written 3 Dec 2026 ~20:55Z, before any computation)
Danny 14:49 CT: test the engine by running all the Millennium prizes through it.
STANDING LABEL (Danny's rule, C015 s6.4): numerical evidence is not proof; nothing here proves or disproves any prize problem. Every line carries its label.
Method per problem: data from a computation -> FOLD: the known/conjectured law (parameters fitted, Fisher errors) must beat a generic cubic in the same variable by
BIC by more than 2 to count as 'law preferred'; else 'cubic not beaten'. Residual size reported. Fixed now:
 RH1  N(T) = #zeros in the strip (mpmath nzeros), 60 T in [100, 3000]; law N = T/(2 pi) ln(T/(2 pi e)) + c (expect c = 7/8; the rest is S(T)). Cubic in ln T.
 RH2  zeros on the critical line (sign changes of Hardy Z, step <= 1/4 of the local mean spacing, refined) vs N(T) at T = 3000: equal -> evidence up to T only.
 RH3  normalised nearest spacings of zeros n = 1..2000 (mpmath zetazero, unfolded by the smooth N): pair-correlation law 1 - (sin pi u/(pi u))^2 (Montgomery/GUE)
      vs Poisson (flat) vs cubic in u, on the histogram of pair differences u < 3. Evidence of statistics only.
 BSD  curves 32a2 (r 0), 37a1 (1), 389a1 (2), 5077a1 (3): P(X) = prod_{p <= X} N_p/p for X <= 1e5; law P = C (ln X)^r (r fitted) vs cubic in ln ln X;
      PASS-evidence if the fitted r is within 0.5 of the known analytic rank for every curve (Goldfeld/Conrad caveats: convergence is slow; evidence only).
 NS   3D Taylor-Green, pseudo-spectral 48^3, 2/3 dealiasing, RK4, nu = 1/1600, t in [0, 6]: max vorticity w(t); laws w = A/(T* - t) (blow-up form) and
      w = A e^{b t} vs cubic in t on t >= 2; resolution check: the enstrophy spectrum tail at kmax must stay < 1e-6 of its peak, else 'under-resolved'.
      Label: a finite run says nothing about global smoothness.
 YM   toy gap: transverse-field Ising chain, L = 6..14, periodic, exact diagonalisation: at h = 0.5 law gap = g + c e^{-L/xi} (expect g = 1.0 = 2|1-h|) and at h = 1
      law gap = a/L (gapless, conformal: expect a = pi/2 x 2... fitted) vs cubic in 1/L. Distinguishes gapped from gapless. Toy (not 4D quantum Yang-Mills).
 PNP  random 3-SAT at clause ratio 4.26, n = 10..40 (step 2), 40 instances each, DPLL (unit propagation, first-unassigned branching): median decisions W(n);
      laws W = c e^{b n} and W = c n^k vs cubic in n. Empirical only.
 HODGE our lead host a723d5aa1c7b:x2 (h11 13, h21 49, chi -72): diamond symmetry and chi = 2(h11 - h21) bookkeeping; the classical theorem (Lefschetz (1,1) + hard
      Lefschetz) makes the Hodge conjecture true for smooth projective threefolds, so it holds for this host - stated as a known theorem, nothing new.
 POINC solved (Perelman): Ricci flow on the round 3-sphere reproduced (existing suite).
Also: the existing suite (sieve.tests --prize, T9) must still pass. TEETH (fold machinery): planted y = 3 + 2 ln x + noise: law preferred over a wrong law; planted cubic:
 a 2-parameter wrong law must NOT beat the cubic. Outputs cloud_runs/C435_prizefold.json, PRIZE_FOLD.md, wheel mode `python wheel.py prize`.
