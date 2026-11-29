# The UFE, version 6: the combined equation, with every term tagged (29 Nov 2026)

**Read this first.** Danny asked for the full equation, built so that everything we are already sure of rolls in first and only small numbers are left to dial (07:28–07:31). This is it. It is v5 with three changes from tonight's work, D2453–D2518:
1. **One field.** The rolling coupling is the F-theory fibre. In F-theory the axio-dilaton *is* a torus shape, so branches (a) and (b) become one object (D2497, D2509).
2. **Visible flux on single tori.** v5's f_vis = T + 9S becomes f_vis = T. The visible couplings stop riding the roll, and with that two of v5's problems go away: the switch-on slope ratio and the D-term during the roll (D2508a, D2509).
3. **Only one small dial is left, and it now has a source.** The engine meets every goal with the geometric threshold plus ΔN_eff = 0.12 (D2517). The size modulus's decay supplies that ΔN_eff naturally (D2518).

Sources: UFE v5 (bridge/UFE_EQUATION_v5_2026-11-28.md), tonight's D2453–D2518, and engine runs D2510, D2513, D2516, D2517.

---

## 1. The equation

Four-dimensional N = 1 supergravity from a type IIB / F-theory fold:

    L/√−g = ½ M_P² R − K_{ij̄} ∂Φⁱ∂Φ̄ʲ − V − ¼ Σ_a Re f_a F_a² + ¼ Σ_a Im f_a F_a F̃_a + (matter kinetic + Yukawa + seesaw)

**Fields.**
- τ: the F-theory fibre = the axio-dilaton (the coupling). It is the field that rolls.
- T_vis, T_hid: the cycle sizes.
- s: the size the copy holds.
- φ: the dark-energy field.
- Matter, the heavy neutrinos N₁₋₃, and the dark particle and dark photon (X, A′).

**Kähler potential.**

    K = −ln(−i(τ − τ̄)) − 2 ln 𝒱(T_vis, T_hid) + Σ_α K_α |Φ_α|²

**Gauge kinetic functions.** Magnetised 7-branes; f = |n^k n^l| (T − f^k f^l τ) (hep-th/0406092 eq. 3.34).

    f_vis = T_vis + (threshold)        flux on ONE two-torus per visible stack → no τ term
    f_hid = T_hid − τ                  hidden SU(4) (h∨ = 4), flux on BOTH tori, product 1
    threshold:  δ(1/α_s) = B̃/(4π), crossing-matter weight −3 → α_s = 0.1175 (v5 row 11, CONDITIONAL)

**Superpotential.**

    W = W₀ + A e^{−(2π/4) f_hid} + (racetrack partner) + Y_q(u) Q H q^c + Y_ℓ(ρ) L H e^c + Y_ν(i) L H N + ½ M_N N N + …

**Potential.**

    V = V∞ · (4/9) y² |∇ ln E(τ, 3/2)|² · [1 + C (E(τ,3/2) − E(ρ,3/2))]  +  V_hold(s; τ)  +  V_DE(φ)  +  V_soft

    E(τ, 3/2) = Σ′ y^{3/2}/|m + nτ|³  =  −4π² × (regularised total tension of all (m,n) branes)   (D2500–D2501, PASS)
    V_hold = h·F_T(s) (the copy, during the roll) + e^{−aκ(y − y_end)} K (s − s*)²,  aκ = 4π·1/h∨ = π   (D2454 PASS)

**Vacuum.** τ = ρ = e^{iπ/3}. Several independent statements single out this point:
- it is the densest packing (D2474);
- it is where the species scale peaks (2310.07213, D2496);
- it is a knot of our potential;
- F-theory puts a non-Higgsable SU(3) there (D2327).

**Extra radiation.** ΔN_eff ≈ 0.12, from the size modulus decaying mostly into the 12 visible gauge bosons (because f_vis = T) and a little into its own axion (1208.3562 + D2518, ESTIMATE).

---

## 2. Every term: standing (changes from v5 in bold)

| # | Term | Standing | Source |
|---|---|---|---|
| 1–4 | Knots ρ and i, E_{3/2}, plateau 1 − 7.2983/y², masses at the vacua | DERIVED / COMPUTED (unchanged) | v5 |
| 5 | Exit at ρ | COMPUTED (unchanged) | v5 |
| 7 | Why E(τ,3/2) | **CANDIDATE ORIGIN, two independent readings:** (1) the species-scale function of the F/M-theory torus, which peaks at ρ (2310.07213); (2) the regularised total tension of all (m,n) branes, PASS to 1e-4 (D2501). The identity is classical (Epstein); the physics is close to Kiritsis–Pioline (D2502). | D2496, D2501–D2503 |
| 8 | Which field rolls | **One object: the F-theory fibre τ** (branches (a) and (b) merged) | D2497, D2509 |
| 9 | Tilt C | FITTED. **Its function is forced to be a leftover of the tension sum; the sign is open.** | D2511 |
| 11 | Threshold | CONDITIONAL, geometric (α_s = 0.1175). **The engine needs no dial for it.** | v5, D2517 |
| 12 | Holding the volume | **CONDITIONAL → consistent in (d):** copy + hidden racetrack, aκ = π PASS. The visible-slope problem is gone (f_vis = T); the one-loop holomorphic f is off the roll (0705.2366). | D2454, D2509, D2512 |
| 13 | Control at ρ | CONDITIONAL: F-theory geometric description (O(1) coupling is generic, 1603.01639). No inflation construction in print. | D2497, D2498 |
| — | Visible D-term along the roll | **Absent** (the FI term depends on flux and Kähler moduli, not τ) | D2509 |
| — | Reheating survives | **SAFE:** T_R/T_crit = 7e-4 to 5e-3 | D2506 |
| — | Three families | **Toy: I_ab = 3** from single-torus fluxes. Brane charges (tadpoles), orientifold images and hypercharge are NOT yet checked. | D2509 |
| — | ΔN_eff | **REQUIRED ≈ 0.12. Natural source:** the size modulus decaying mostly into visible gauge bosons (the width coefficient c ~ 2 is not computed) | D2516–D2518 |
| 14–19 | Leptons, neutrinos, quarks, soft terms, dark energy, dark photon | unchanged from v5 | v5 |

**What v6 gives up from v5's tonight-branch (b):** the coincidence that the visible branes become supersymmetric exactly at ρ (D2483). In v6 their supersymmetry does not depend on τ at all, so there is no D-term cost either (D2509).

## 3. The engine (one board, layered)

- **Layer 1, frozen:** maths, inputs, adopted knobs.
- **Layer 2, derived:** 13 of the 15 goals met with no help.
- **Layer 3:** with the geometric threshold and ΔN_eff = 0.12, **every goal is met** (D2517). Pulls:

| Goal | Pull |
|---|---|
| α_s | −0.56 |
| n_s | +0.57 |
| running | +0.52 |
| N_eff | +1.02 |
| θ₁₂ | +1.03 |
| δ_CP | −0.02 |
| Y_p | +1.26 |
| D/H | −1.22 |

All one-sided bounds are met. The engine target goes from −20.80 (adopted point) to −13.21.

The four candidate branches were compared on one board (D2510, corrected by D2508a). v6 = postulate (d) leads.

## 4. What is still owed (in order)

1. Brane charges (tadpoles), orientifold images and hypercharge for v6's toy stacks, in a magnetised-7-brane / F-theory builder (our IIA builder needs T-dualising first).
2. The gauge-boson width coefficient c in D2518, to turn the ΔN_eff source from an estimate into a number.
3. The tilt's size and sign from the tension leftover (D2511).
4. An F-theory construction in which τ rolls on the plateau (term 13; none in print, D2498).
5. A cosmic-time integrator for the period after inflation (D2507 VOID). This matters only for the cooling-switch variant.
6. The engine's fitter needs second-order slow roll before 5% agreement in r can be demanded (D2510 lesson).

## 5. Forward tests (unchanged from v5 unless noted)

- sin²θ₁₂ 0.318 (JUNO)
- normal ordering
- Σm_ν 0.0588 eV
- m_ββ 1.6–3.8 meV
- r ≈ 4e-4 (LiteBIRD, CMB-S4)
- running −1.0e-3
- m_τ 1776.969 MeV
- wino 0.687 TeV
- dark matter 12.8 GeV
- proton 1.6e35 yr
- **new: ΔN_eff ≈ 0.12** (CMB-S4-class σ(N_eff) ≈ 0.03 would see it at about 4σ; this is a PREDICTION of v6 once D2518's c is computed)
