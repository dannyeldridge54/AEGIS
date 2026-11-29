# The UFE, version 6: the combined equation, with every term tagged (29 Nov 2026)

**Read this first.** Danny asked for the full equation, built so that everything we are already sure of rolls in first (07:28–07:31). This is it — but after the referee rounds (29 Nov 08:10–08:40) it has one open obstruction, the volume hold (term 12, RISK), and the extra radiation is in TENSION with the 0.687 TeV wino (D2547): no modulus mass gives both. It is v5 with three changes from tonight's work, D2453–D2518:
1. **One field.** The rolling coupling is the F-theory fibre. In F-theory the axio-dilaton *is* a torus shape, so branches (a) and (b) become one object (D2497, D2509).
2. **Visible sector = v5's supersymmetric fluxed 7-branes, f_vis = T_vis + 9S, S = −iτ (Re S = Im τ)** (corrected 29 Nov 07:45, D2520: a single-torus flux is not supersymmetric (hep-th/0406092 eq. 2.17), and it is not needed — the visible coupling's Kähler offset makes its slope harmless, so D2508a and D2509's d2 are withdrawn). The visible branes' SUSY condition involves only Kähler moduli, so there is still **no D-term along the roll**.
3. **ΔN_eff: the engine accepts 0.04–0.29 (D2515; best ≈ 0.12); status TENSION (D2547):** after the referee's correction (D2519a, D2540) a modulus of m_T ~ 4.3e9 GeV (T_R ~ 1e4 GeV, scalars above T_R) gives 0.19–0.32: PASS only for x ≳ 0.8 (v6's x = 0.72 FAILS), and its 1% gravitino channel over-closes the wino (Ω h² ≈ 2.1); a light modulus over-closes directly (D2542).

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

    f_vis = T_vis + 9S + (threshold), S = −iτ   v5's fluxed visible stacks; SUSY (eq. 2.17) fixed by Kähler ratios, not by τ
    f_hid = T_hid + S                  hidden U(4), flux on two tori, f²f³ = −1 (SUSY) → +τ (corrected D2540 fixes, referee R3)
    threshold:  δ(1/α_s) = B̃/(4π), crossing-matter weight −3 → α_s = 0.1175 (v5 row 11, CONDITIONAL)

**Superpotential.**

    W = W₀ + A e^{−(2π/4) f_hid} [on the plateau the cross term W₀·A e^{−(2π/N)Re f} dominates, so the switch-on exponent is aκ = 2π/(N_c − N_f) (D2543; replaces the |W|² reading 4π/N); its phase cos(a Im f_hid + arg) contains C₀, which must be stabilised along the roll] + (racetrack partner) + Y_q(u) Q H q^c + Y_ℓ(ρ) L H e^c + Y_ν(i) L H N + ½ M_N N N + …

**Potential.**

    V = V∞ · (4/9) y² |∇ ln E(τ, 3/2)|² · [1 + C (E(τ,3/2) − E(ρ,3/2))]  +  V_hold(s; τ)  +  V_DE(φ)  +  V_soft

    E(τ, 3/2) = Σ′ y^{3/2}/|m + nτ|³  =  −4π² × (regularised total tension of all (m,n) branes)   (D2500–D2501, PASS)
    V_hold = h·F_T(s) (the copy, during the roll) + e^{−aκ(y − y_end)} K (s − s*)²,  aκ = 2π/(N_c − N_f) = π   (D2543 cross-term form; D2454's PASS value; with D2543's cross-term reading the as-built N_f = 2 gives exactly aκ = π; RISK stands because det M ≠ 0 needs a bidoublet vev, D2535a)

**Vacuum.** τ = ρ = e^{iπ/3}. Several independent statements single out this point:
- it is the densest packing (D2474);
- it is where the species scale peaks (2310.07213, D2496);
- it is a knot of our potential;
- F-theory puts a non-Higgsable SU(3) there (D2327).

**Extra radiation (D2547, after four referee rounds):** TENSION — heavy displaced modulus: 0.19–0.32 (PASS only x ≳ 0.8) with gravitino-induced wino over-closure; light modulus: direct over-closure; inflation-safe modulus: no domination; the D2533 value 0.08–0.09 is VOID. Earlier text: the size modulus decays mostly into the 12 visible gauge bosons (it sits in f_vis) and a little into its own axion — computed band 0.08–0.43, 4 of 6 cases inside the D/H window (D2518, D2519).

---

## 2. Every term: standing (changes from v5 in bold)

| # | Term | Standing | Source |
|---|---|---|---|
| 1–4 | Knots ρ and i, E_{3/2}, plateau 1 − 7.2983/y², masses at the vacua | DERIVED / COMPUTED (unchanged) | v5 |
| 5 | Exit at ρ | COMPUTED (unchanged) | v5 |
| 7 | Why E(τ,3/2) | **CANDIDATE ORIGIN, two independent readings:** (1) the species-scale function of the F/M-theory torus, which peaks at ρ (2310.07213); (2) the regularised total tension of all (m,n) branes, PASS to 1e-4 (D2501). The identity is classical (Epstein); the physics is close to Kiritsis–Pioline (D2502). | D2496, D2501–D2503 |
| 8 | Which field rolls | **One object: the F-theory fibre τ** (branches (a) and (b) merged) | D2497, D2509 |
| 9 | Tilt C | **READ OFF THE GEOMETRY (D2556): C = χ/(4(2π)³𝒱), the α′³ Kähler factor (D2537); χ = 12 at the string-scale volume 𝒱 ≈ 1.1e4 puts n_s at +0.3/−0.2σ with no fit (χ = 8–14 all pass).** Sign needs χ > 0 (TENSION with published chiral LVS models, D2538a). | D2537, D2556 |
| 11 | Threshold | CONDITIONAL, geometric (α_s = 0.1175). **The engine needs no dial for it.** | v5, D2517 |
| 12 | Holding the volume | **RISK (D2535a, D2543): the hidden U(4) has N_f = 2 chiral flavours; the exponent is fine (aκ = π, cross term), but det M ≠ 0 needs a (2_L, 2_R) bidoublet vev that breaks SU(2)_L × SU(2)_R at ~1e14 GeV; needs a non-chiral hidden divisor (D2536).** Earlier: CONDITIONAL → consistent: copy + hidden SU(4) racetrack, aκ = π PASS; the visible slope (9τ) is harmless because of the Kähler offset (D2520); one-loop holomorphic f adds no τ (0705.2366). | D2454, D2512, D2520 |
| 13 | Control at ρ | CONDITIONAL: F-theory geometric description (O(1) coupling is generic, 1603.01639). No inflation construction in print. | D2497, D2498 |
| — | Visible D-term along the roll | **Absent:** the SUSY condition f^i/Im T^i = −f^j/Im T^j involves Kähler moduli only | D2520 |
| — | Reheating survives | **SAFE:** T_R/T_crit = 7e-4 to 5e-3 | D2506 |
| — | Yukawa structure | **tree-level RANK 1 (D2534, D2534a):** left families on T3, right on T2; one bidoublet → Y_u = Y_d = Y_e, no CKM, m1 = m2 = 0 at tree level |
| — | Three families | g = 3, I = 3 (hep-th/0412150; D2524, D2534) | D2524 |
| — | ΔN_eff | **TENSION (D2547): none of the record's three modulus masses (D2541) gives both ΔN_eff and a safe 0.687 TeV wino; exits: m_3/2 ≳ 1e6–2.4e7 GeV with another LSP, gravitino BR ≪ 1%, or another ΔN_eff source** | D2547, D2546, D2541a |
| 14–19 | Leptons, neutrinos, quarks, soft terms, dark energy, dark photon | unchanged from v5 | v5 |

**What v6 gives up from tonight's branch (b):** the coincidence that the visible branes become supersymmetric exactly at ρ (D2483). In v6 their supersymmetry does not depend on τ at all, so there is no D-term cost either (D2520).

## 3. The engine (one board, layered)

- **Layer 1, frozen:** maths, inputs, adopted knobs.
- **Layer 2, derived:** 13 of the 15 goals met with no help.
- **Layer 3:** with the geometric threshold and ΔN_eff = 0.12 **dialled (source in TENSION, D2547)**, every goal is met (D2517). Pulls:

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

All one-sided bounds are met. The engine target goes from −20.80 (adopted point) to −13.21. (Pulls above are D2517 at ΔN_eff = 0.12; D2547 at 0.19/0.24 gives N_eff +1.43/+1.75, both PASS; at 0.32 FAIL.)

The four candidate branches were compared on one board (D2510, corrected by D2508a). v6 = postulate (d) leads.

## 4. What is still owed (in order)

1. ~~Tadpoles, images, hypercharge~~ done at toroidal level (D2524–D2527, D2534a).
2. ΔN_eff source: modulus mass, T_R, which modulus dominates, τ → C₀ axions, the 9τ dilution and the LSP/gravitino yield (D2540, referee R4–R6).
3. The tilt's size and sign from the tension leftover (D2511).
4. An F-theory construction in which τ rolls on the plateau (term 13; none in print, D2498).
5. A cosmic-time integrator for the period after inflation (D2507 VOID). This matters only for the cooling-switch variant.
6. ~~Engine fitter second order~~ closed (D2533): the main engine already uses the exact background.
7. **NEW, top priority (D2535a–D2536):** the hidden condensate is blocked on the torus (N_f = 2 chiral flavours: exponent fine by D2543's cross-term reading, but det M ≠ 0 needs a (2_L, 2_R) bidoublet vev that breaks SU(2)_L × SU(2)_R at the hidden scale ~1e14 GeV). Needs ONE Calabi-Yau/F-theory fold with the visible MSSM stacks, a separated del Pezzo hidden stack with τ-dependent non-chiral flux, and a constant-coupling fibre at ρ — the same object items 4 and term 13 need.

## 4b. Geometry carried forward (D2549–D2557; index geometry/cy_index_v1.json)
- e300b44ea36f P(8,20,17,9,6)[60] and 59cd5a95d4a1 P(11,5,11,27,6)[60]: χ = +12 (tilt centred) with a P² point (hidden-stack home); Hodge numbers not yet computed.
- 70ddd85daa95 P(8,5,11,12,9)[45]: χ = +6, P², (h¹¹, h²¹) = (16, 13) (corrected D2554a; was (19, 16)) — edge of the tilt window.
- Hodge numbers (D2617): e300b44ea36f (21, 15); 59cd5a95d4a1 (25, 19); 0e52f78c5ce6 (χ = 18, P², centres the uplifted tilt) (36, 27).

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
- ~~ΔN_eff = 0.08–0.09~~ withdrawn (D2533a). No ΔN_eff forward number (TENSION, D2547).

## 6. Volume-modulus sector after the closure sets and four referee rounds (D2585-D2601a, 29 Nov 2026; referee NULL — BALANCED)
- BINDING OBSTRUCTION (D2603): the overall volume is NOT held during inflation by v6's own pieces in the 4D window — the two-term hold survives only for H_inf <= 0.1 m_vol (m3/2 >= 1.55e16 GeV, above M_KK); the copy + visible racetrack hold the visible cycle, not the volume (D2602a). Requirement: a volume stabiliser with m >~ 5e13 GeV during inflation, a sequestered inflaton, or ~10x lower H_inf.
- Downstream, stated as ONE requirement (D2601): the canonical volume modulus's energy fraction at the start of the radiation era must be below 1.8e-5 (m3/2 ~ 5e12 GeV) to 8.6e-2 (m3/2 ~ 1.4e15) for Z = 1
  (band +-0.2 dex from T_rh) — equivalently the LVS and racetrack minima differ by <~ 0.01-0.7 M_P. Needs one post-inflation potential containing both the racetrack (term 12) and the LVS pieces (referee R3-2).
- A gradual hand-over (k ~ 10, D2418) and the quantum floor sit far below the bound; a fast hand-over (k = 3) is excluded.
- In the allowed branch: Delta N_eff stays at the negative-space value 0.134 (not a new modulus prediction); m3/2 4.7e12 - 1.43e15 GeV (flux W0 >= 0.1 to the KK scale); gauginos >= 5e10 GeV.
- Withdrawn: the 0.687 TeV wino (forward test); the D2595/D2598/D2599 "closed" verdicts (superseded).
- Carried conditions: term 12 (copy + racetrack, CONDITIONAL); baryogenesis J1 (not derived); g_s = 1.155 > 1 (C13, needs the F-theory description); sqrt(F)/M_s up to ~10.
