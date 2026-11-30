# UFE full derivation — goalpost board (staged 29 Nov 2026, Danny 13:08: "stage all the goalposts and get it going ... I want a fully derived UFE")
Rule: a row is DERIVED only when a locked run (PREREG + sha256) or a cited theorem gives it with no fitted dial, and the compass (COMPASS_STANDARD) triangulates it. Engine home = aegis_engine field node.
Status codes: DERIVED · CONDITIONAL (derived given a named condition) · REQUIREMENT (we know the number it must have) · OPEN · INPUT (put in by hand).
| # | Goalpost | Engine node | Status now | Next lock |
|---|---|---|---|---|
| U1 | Knots rho, i; E(tau,3/2); plateau 7.2983 | inflation | DERIVED (A1-A6) | — |
| U2 | Why V = V_inf |grad ln E|^2 (founding step B1) | inflation | OPEN (reduced to one exponent, D2373) | species-scale derivation |
| U3 | Tilt C = chi/(4(2pi)^3 Vol) with the UPLIFTED volume | inflation x volume | DERIVED-CONDITIONAL (D2615): chi 12 passes at all volumes; centred chi 16 (u/x^{4/3}) / 20 (u/x^2) | candidate found: 0e52f78c5ce6 (chi 18, P^2, no singular curves) — compute its Hodge numbers |
| U4 | n_s, r, running from U1-U3 | inflation | DERIVED (D2556, re-scored D2615, triangulated) | — |
| U5 | Overall volume during inflation | volume | CONDITIONAL (D2617 F2): v6's own p = 2 plateau + Kahler bond beta >= 5 (m3/2 ~ 1e15) / >= 10 (5e14); zero bracket not required | derive beta from K(T_b, X) |
| U6 | Alignment of the two holds (lock and key) | volume_release | REQUIREMENT <= 2% (5e12) ... 40% (1.4e15) (D2614) | from U5's K |
| U7 | Visible cycle as a moving part (copy + racetrack) | visible_cycle | DECOUPLED (D2617 F3: mass ratio >= 169) — single-field release valid | — |
| U8 | Two couplings: hold g_s ~ 0.23 vs fibre at rho g_s = 1.155 | fibre_tau | OPEN (C13, D2604 beyond) | F-theory/dilaton split |
| U9 | Gravitino scale / W0 | moduli | CONDITIONAL window 2.7e12 - 9.9e14 GeV with the uplifted volume (D2616) | from U5 |
| U10 | Delta N_eff | negative_space + volume | CONDITIONAL 0.134 (heavy) - 0.166 (light, 1%) (D2614) | follows U6 |
| U11 | Baryogenesis (J1) | reheating | REQUIREMENT (D2616): thermal fails (T_rh < 1e9); inflaton -> N N needs Br_N >= 0.4-0.9% (M1 ~ 2e12) or 5-12% at M_N 1.84e11 | inflaton-N coupling |
| U12 | Higgs coupling Z (Giudice-Masiero) | visible | OPEN (Z = 1 used; intersection Higgs, 1204.2551) | magnetised-D7 Kahler metric |
| U13 | m_h = 125 GeV at high-scale SUSY (tan beta ~ 1, non-degenerate) | visible | CONDITIONAL (1706.00013) | spectrum run |
| U14 | alpha_s threshold (one vector-like pair) | visible | CONDITIONAL (D2316) | spectrum |
| U15 | Hidden condensate N_f = 2, bidoublet vev (term 12 RISK) | hidden_U4 | OPEN | del Pezzo hidden stack |
| U16 | Three families, rank-1 Yukawa, masses/mixing | electron, neutrinos | INPUT (corrections owed) | — |
| U17 | Dark matter 12.8 GeV + dark photon eps | dark_matter, dark_photon | CONDITIONAL | portal derivation |
| U18 | Dark energy thread | late_universe | OPEN (carrier, D2392) | — |
| U19 | Nucleosynthesis network (D/H, Y_p, Li) from the field's T(t) | nucleosynthesis | PASS across the Delta N_eff band via the engine's BBN pulls (D2617 F4); explicit network still owed | network engine (feeds fusion/medical) |
| U20 | Proton (QCD) from the gauge sector | proton | stub | lattice-informed estimate |
| U21a | Non-isolated Hodge counter (curves of singularities) | moduli | OPEN — blocks Hodge numbers of the chi 18 + P^2 candidate | build + validate |
| U21 | One explicit CY/F-theory fold hosting all of the above | moduli | OPEN; candidates with Hodge numbers: e300b44ea36f chi 12 (21,15), 59cd5a95d4a1 chi 12 (25,19), 0e52f78c5ce6 chi 18 (36,27) | layer 3: room for the MSSM stacks |
Index: geometry/aegis_index_v1.json (fields, runs, stored runs, 773 shapes, terms; prime flags vs a matched null); terminology: aegis_engine/lexicon.py; tokens: geometry/aegis_tokens.jsonl.
Languages: a separate language model layer later (Danny 13:08); the science layer keeps symbols, numbers and terms only.

## Connection points per goalpost (release / capture = the two rate equalities where it is measured; D2618-D2619)
| Goalpost | Release point | Capture point | Gap rule found |
|---|---|---|---|
| U4 n_s, r | end of inflation (epsilon = 1) | reheating (Gamma_inf = H) | N* = ... + 1/12 ln(rho_th/rho_end): dN*/d ln T_rh = 1/3 (D2619 Z-out) |
| U5/U6 volume hold, alignment | force/heat balance, 0.55-0.80 e-fold after inflation (universal, D2618) | curvature/twist balance, m_hold ~ H (mass-set) | residual set at release unless the gap < ~1 e-fold (D2619 Z-in) |
| U10 Delta N_eff | modulus starts as matter | modulus decay Gamma_phi = H | Delta N_eff(mod) ≈ 1.65 r T_rh/T_R in the sub-dominant regime (D2619 Z-mid) |
| U11 baryogenesis | inflaton -> N N at reheating | sphaleron freeze-out | Y_B ∝ eps Br_N T_rh/m_inf (D2616) |
| U19 BBN | weak freeze-out (Gamma_weak = H) | deuterium bottleneck | via Delta N_eff (D2617 F4) |
| U17 dark matter | portal decoupling T_dec ~ 3e7 GeV | sphalerons | n_X/B = 11/28 holds if T_dec < T_rh (3e7 < 3.7e8: holds) |

## Status after the Potter's Wheel sequence (29 Nov, D2636-D2639)
| U | Wheel result |
|---|---|
| U8 | two couplings (hold 0.23, fibre 1.155) confirmed; W0 order one with either (0.10-36.5 / 0.23-82) — OPEN which enters m3/2 |
| U10 | closed form (D2626) triangulated with the engine wherever s <= 0.075 |
| U11 | Br_min 0.37-0.90% triangulated — feasible |
| U13 | FAIL degenerate high-scale; CONDITIONAL tan beta ~ 1 + non-degenerate spectrum (1706.00013); a mh.py factor-2 bug fixed (D2638) |
| U14 | alpha_s 0.1177 (record values triangulated), IN vs PDG |
| U17 | m_X 12.8 GeV triangulated (Planck18, Planck18+BAO, record) |
| U19 | Y_p codes agree; D/H codes disagree by 5.6% (literature tension); NEW limit: delta <~ 0.015 at m3/2 ~ 2.7e12 |
| U20 | Lambda^(3) 334 MeV from the UFE alpha_s (FLAG 343) -> m_p 914 MeV, IN within the lattice error |
| U21 | LEAD: 467f6f7cb2fc (chi 24, (29,17); n_s 0.9746 IN at the uplifted volume, D2640; families IN, hypercharge OUT per cloud C58-C60); 6 P^2 candidates (chi +-12/+-18) as backups |
| U2, U5, U12, U15, U16, U18, U21-L3 | empty wheels: research-level derivations, each with its need named |
