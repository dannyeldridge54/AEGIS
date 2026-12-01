# PREREG C266: the remaining volume-tied walls in one pass (locked 2026-12-01 07:25 CT, before any change)

## Pattern behind it (C264, C265 and the C259 wall trace)
In both earlier closures, one quantity was doing two jobs, and a missing intermediate scale or channel split the job:
- **C264:** the gauge couplings run to the winding scale M_X = V^{1/6} M_s.
- **C265:** the modulus decays mostly through the Higgs channel.

Both land on the volume rung V ~ 1e4–1e5. The walls still tied to Vol are:
- the AD asymmetry (U36), with its cutoff pinned at M_s;
- the inflaton (U4 n_s; U39 barrier and r).

## H1: AD heavy partner and lift cutoff at the winding scale
**Status: pattern hypothesis.** There is **no literature support**. The C266 research found no paper putting the AD lift for D3 at a singularity at a scale other than M_s or M_P. Conlon–Palti 0901.4350 covers gauge thresholds only.
- **Dial.** `AD_cut_winding` (0 = old; 1 = H1).
- **With 1 (and winding_running = 1).** In field.py's AD block, both M_N (the heavy partner, C156 A2) and _Mcut (the lift cutoff, C215 D1) use M_X = Vol^{1/6} · MS(Vol, g_s) instead of MS(Vol, g_s).
- **Unchanged.** Everything else.

## H2: loop blow-up inflation as an inflaton branch
**Status: literature.** Bansal, Brunelli, Cicoli, Hebecker, Kuespert, arXiv:2403.04831; overview arXiv:2502.14953. Scenario III has the SM on D3 at a singularity.
- **Potential.** V = V0 [1 − b c_loop/(V^{1/3} φ^{2/3})].
- **With A_s fixed** (formulas as given in 2502.14953):
  - φ* = 0.06 N*^{7/22};
  - n_s = 1 − (20/9) b c_loop/(V^{1/3} φ*^{8/3});
  - N* = (9/16) V^{1/3} φ*^{8/3}/(b c_loop).
  - Therefore **n_s = 1 − 5/(4 N\*)** and **r = (32/9)(b c)²/(V^{2/3} φ*^{10/3}) = (9/8) φ*²/N*²**.
- **New branch** inflation = 'loopblowup'. N* comes from the field's own matching:
  - nstar.Nstar(r, 1, T_rh), iterated until self-consistent with r(N*);
  - T_rh from the blow-up mode, m_inf = 2 m32 ln(M_P/m32), as for 'blowup' (C234);
  - H_INF from r and the observed A_s, as in every branch.
- **A_s is NOT derived here.** b and the LVS prefactor are not fixed by our inputs, so the normalisation is taken as satisfied.
  - infl_As = 1 is marked as an assumption (reported string As_assumed = 1).
  - The cobe light therefore cannot count as derived.

## Test candidate
**quiver_onehost_lbu** = quiver_onehost, unchanged, plus inflation 'loopblowup', winding_running = 1 and AD_cut_winding = 1. It sits on the same rung, V 5.6e4. The existing three candidates are not changed by this prereg.

## Predictions (written before computing)
- **P1 (H2).** U4 n_s is IN on quiver_onehost_lbu. The rule n_s = 1 − 5/(4N*) gives ≥ 0.972 for any N* ≥ 45.
- **P2 (H2; honest expectation of failure).** U39 lvs_barrier stays OUT. Loop blow-up has r ~ 2e-5, so H ~ 1e12 GeV, while the barrier is m32^{3/2}/M_P^{1/2} ~ 1.5e11 GeV at m32 3.7e13. Expect it about 7× over.
- **P3 (H1).** U36 matter_asymmetry: with the n = 4 route, the yield scales about ∝ M_cut. M_X/M_s = V^{1/6} ≈ 6.2 at V 5.6e4. No direction is predicted for whether that closes the gap; report as found.
- **P4.** No light that is IN on quiver_onehost goes OUT on quiver_onehost_lbu, other than the lights the inflaton branch reads (U4, U39, U29).

## Procedure
1. Self-checks:
   - at N* = 52: n_s = 0.97596 and r = (9/8)(0.06·52^{7/22})²/52²;
   - M_X matches scales.MX.
2. Score quiver_onehost_lbu at quiver_onehost's fitted dials.
3. One composer refit (never-backward).
4. Report everything; do not rescue anything.
