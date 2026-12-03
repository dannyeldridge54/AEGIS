# Selection-rule table: lead visible sector (dP3 18-field quiver, U3 = node 5, U2 = node 3)

Source: `python3 /tmp/claude-0/agentSEL/selection.py` (tests: `--test`, all PASS). Read only: dpsuper.py, dpquiver.py, C122_dPn_quivers.json (A), agentPD/proton.py (instanton rule), agentZ/z_gm.py (hypercharge scan), agentK2/NORM.md.

## Conventions
- **Charges.** An arrow t -> h has Q_t = +1 and Q_h = -1.
- **Hypercharge benchmark** (z_gm config (n_Hu, n_Hd) = (2,1)): Y = -sum c_a Q_a with c = (-1/2, -1/2, +1/2, 0, +1/2, 1/6). The fields are:
  - H_u = a_03, a_13
  - H_d (or L) = a_23
  - e^c-like = a_04, a_14
  - N (Y = 0) = a_24
  - u^c = b_0a, b_1a
  - d^c = b_2a
  - Q = c_3k
  - exotic D = c_4k (Y = -1/3)
- **U(1)_5 = 3B.** Each triplet has Q_5 = +-1 (test).
- **D3-D7 fields** (leptons, and possibly N and e^c) carry +-e_a on the node where they end. The orientation is D7 data, so every orientation is scanned and the best case is kept.
- **Anomalies.** The D7-independent mixed anomalies N_a A_ab are:
  - with SU(2) (node 3): (1, 1, 1, -, 0, -9)
  - with SU(3) (node 5): (-2, -2, -2, 6, 3, -)

  So **every node U(1) is anomalous** taken alone (GS-massive, perturbative global).
- **Hypercharge (D3 part).** Y . diag(N)A = (-1/2, -1/2, -1/2, 2, 2, -5/2), which is not zero. The massless hypercharge must therefore contain D7 U(1)s (DERIVED).
- **Instanton rule** (agent PD): dQ_a = N_a sum_b m_b A_ab. The action is S = 2 pi sum m_b alpha_b^-1 with alpha_b^-1 = 1/(6 g_s). At g_s = 0.1065 one node unit is S1 = 9.833 and e^-S1 = 5.4e-5.
  - **PURE**: all six node charges must match. There are no D3-D7 zero modes, so this is the quiver-only statement.
  - **LOOSE**: only the nodes outside supp(m) must match. The residual on supp(m) is the number of D3-D7 legs the vertex must carry. By default no coloured legs are allowed (the same reason agent PD keeps m_5 = 0).
- **Controls (test).**
  - SU(2)-node instanton gives dQ_5 = -9, so dB = 3 (the 't Hooft 3-family vertex, reproducing agent PD).
  - The regular D(-1), m = (1,...,1), is neutral.
  - The Yukawa triangles are neutral.

## New DERIVED structure: four instanton-exact U(1)s
The left null space of diag(N)A has dimension 4: **Q1-Q0, Q2-Q0, 2Q4-Q3, 9Q0+3Q3+Q5**. No fractional instanton of any class m shifts these combinations.
- The reason is that rows 0, 1, 2 of A are identical and rows 3 and 4 are proportional.
- Any operator charged under one of these combinations is therefore **zero to all orders in pure-quiver instantons**, not just for m <= 3.
- Every perturbatively forbidden operator below carries such a charge (see the exact-U(1) column). The PURE column therefore reads "none, any m" throughout. **Only instantons with D3-D7 zero modes, which need D7 data, can generate them, and then only with extra D3-D7 legs.**
- **Charge-neutral W corrections** (relevant to the B2 Yukawa lift) come only from classes with sum m = 6, i.e. S = 2 pi/g_s = 59.0 and e^-S = 2.4e-26. That is the regular D(-1) and 29 relatives.

## Table (benchmark hypercharge; min over embeddings; g_s 0.1065, M_s 1.5e15)
| # | operator | best embedding | Q (n0..n5) | pert. | cheapest class m (pure) | S | e^-S | exact-U(1) charges (Q1-Q0, Q2-Q0, 2Q4-Q3, 9Q0+3Q3+Q5) | loose class m [residual = D3-D7 legs] | S_loose | e^-S_loose | tag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Giudice-Masiero z H_u H_d (K) | Hu0 Hd | [1, 0, 1, -2, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [-1, 0, 2, 3] | [1, 1, 1, 1, 1, 0] res [3, 2, 3, -8, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 2 | mu-term H_u H_d (W) | Hu0 Hd | [1, 0, 1, -2, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [-1, 0, 2, 3] | [1, 1, 1, 1, 1, 0] res [3, 2, 3, -8, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 3 | Higgs-sector H_u0 H_u1 / H_u0^dag H_u1 (lambda5-type, K) | Hu0^dag Hu1 | [-1, 1, 0, 0, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [2, 1, 0, -9] | [1, 1, 1, 1, 1, 0] res [1, 3, 2, -6, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 4 | lambda2 |H_i|^2|H_j|^2 (D-term quartic) | Hu0 Hu0^dag Hd Hd^dag | [0, 0, 0, 0, 0, 0] | ALLOWED | - | 0 | 1 | [0, 0, 0, 0] | - | - | - | DERIVED |
| 5 | holomorphic quartic (H_u H_d)^2 (W/M) | Hu0 Hd Hu0 Hd | [2, 0, 2, -4, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [-2, 0, 4, 6] | [1, 1, 1, 1, 1, 0] res [4, 2, 4, -10, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 6 | lepton Yukawa L H_d e^c | L+ Hd S-12 | [0, 0, 0, 0, 0, 0] | ALLOWED | - | 0 | 1 | [0, 0, 0, 0] | - | - | - | CONDITIONAL |
| 7 | Weinberg L L H_u H_u (W/M_s) | L+ L+ Hu0 Hu0 | [2, 0, 0, 0, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [-2, -2, 0, 18] | [1, 1, 1, 1, 1, 0] res [4, 2, 2, -6, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 8 | Majorana N N, N = a_24 (D3-D3, Y = 0) | N N | [0, 0, 2, 0, -2, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [0, 2, -4, 0] | [1, 1, 1, 1, 1, 0] res [2, 2, 4, -6, -5, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 9 | Majorana N N, N = D3-D7 | S10 S10 | [2, 0, 0, 0, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [-2, -2, 0, 18] | [1, 1, 1, 1, 1, 0] res [4, 2, 2, -6, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 10 | quark mass lift (B2 massless family): any Q H u^c / Q H d^c beyond the toric W | Q Hu0 U0 | [0, 0, 0, 0, 0, 0] | ALLOWED | - | 0 | 1 | [0, 0, 0, 0] | - | - | - | DERIVED |
| 11 | cross-node Yukawa Q H_u(node1) u^c(node0) | Q Hu1 U0 | [-1, 1, 0, 0, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [2, 1, 0, -9] | [1, 1, 1, 1, 1, 0] res [1, 3, 2, -6, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 12 | UDD (u^c d^c d^c) | U0 D D | [-1, 0, -2, 0, 0, 3] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [1, -1, 0, -6] | [1, 1, 2, 1, 2, 0] res [2, 3, 1, -8, -4, 0] | 68.83 | 1.3e-30 | CONDITIONAL |
| 13 | QLD, L = a_23 (D3-D3) | Q L=a23 D | [0, 0, 0, 0, 0, 0] | ALLOWED | - | 0 | 1 | [0, 0, 0, 0] | - | - | - | DERIVED |
| 14 | QLD, L = D3-D7 | Q L+ D | [0, 0, -1, 2, 0, 0] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [0, -1, -2, 6] | [1, 1, 1, 1, 1, 0] res [2, 2, 1, -4, -3, 0] | 49.16 | 4.4e-22 | CONDITIONAL |
| 15 | LLE | L+ L=a23 S-12 | [0, 0, 0, 0, 0, 0] | ALLOWED | - | 0 | 1 | [0, 0, 0, 0] | - | - | - | CONDITIONAL |
| 16 | QQQL (dim-5 proton) | Q Q Q L+ | [0, 0, 0, 4, 0, -3] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [0, 0, -4, 9] | [1, 1, 3, 1, 2, 0] res [3, 3, 3, -6, -5, 0] | 78.66 | 6.9e-35 | CONDITIONAL |
| 17 | UUDE (dim-5 proton) | U0 U1 D S14 | [-1, -1, -1, 0, 1, 3] | forbidden | none, any m (exact U(1)) | inf | 0 (exact) | [0, 0, 2, -6] | [0, 0, 1, 1, 0, 0] res [0, 0, 0, -2, 0, 0] | 19.67 | 2.9e-09 | CONDITIONAL |
| 18 | dark-pion portal pi_D |H|^2 / M_s (visible part H^dag H) | Hu0 Hu0^dag | [0, 0, 0, 0, 0, 0] | ALLOWED | - | 0 | 1 | [0, 0, 0, 0] | - | - | - | CONDITIONAL |

If coloured D3-D7 legs are allowed (node 5 in supp), the minimum S over embeddings is:

| Operators | S | node units |
|---|---|---|
| GM, mu, lambda5, NN (a_24), cross Yukawa, UDD, QLD (D7) | 39.3 | 4 |
| Weinberg, NN (D7), QQQL | 29.5 | 3 |
| UUDE | 19.7 | 2 |
| (H_u H_d)^2 | 49.2 | 5 |

### Row notes
- **Tags.** W-type rows also need the extra neutral zero modes of an unorientifolded instanton to be lifted. The catalogue (Q21) records no involution at dP3. Every instanton-generated W row is therefore CONDITIONAL even before the D7 legs. K-type rows (GM, lambda5) do not need lifting, but they still need D7 legs.
- **Lepton Yukawa.** It is ALLOWED perturbatively only if the D7 data put L as a fundamental at node 3 and e^c as an antifundamental at node 2 (a D3-D3-D7 triangle). Otherwise it is forbidden. CONDITIONAL; this is the known status (catalogue Q19/B3b): there is no D3-D3 lepton.
- **LLE.** It shows as allowed only with L = a_23. If a_23 is H_d, then with two D3-D7 doublets the charge is +-e_a or 2e_3 +- e_a, which is never zero, so LLE is forbidden.
- **QLD** with L = a_23 is the down-Yukawa triangle itself (lambda' ~ 1). The benchmark must take a_23 = H_d. With L from D7, QLD is exactly zero in the pure quiver.
- **Massless family (B2).** All Q H q^c are charge-neutral, so **the B2 zero is not a U(1) selection rule**. It comes from the toric W (each field appears in exactly two terms) together with holomorphy. Fractional instantons can only add neutral W at S = 59, i.e. 2.4e-26 against the m_u/m_t of 1.3e-5 that is needed. Cross-node Yukawas (Q H_u1 u^c_0) are exactly zero (charge under Q1-Q0).
- **Higgs potential.**
  - lambda2 |H_i|^2|H_j|^2 is neutral and comes from tree D-terms (agent Q: lambda2 >= 0).
  - lambda5-type H_0^dag H_1 and holomorphic (H_u H_d)^2 are exactly zero in the pure quiver.
- **Proton.** Perturbatively tau_p is infinite (U(1)_5 = 3B).
  - The cheapest dB = 1 term is UUDE with class e_2 + e_3 (two units, S = 19.7) plus two D3-D7 SU(2) legs. So the effective operator is UUDE x (doublet pair), CONDITIONAL.
  - Even taken as dim-5, c5 = 1.9e-24 GeV^-1. Gaugino-dressed with m_soft = 1e10, this gives C6 ~ 1e-36 GeV^-2, about 3e3 below GUT dim-6 strength (3e-33), so tau is about 1e7 x GUT. **Safe.**
  - UDD and QQQL need 4 to 8 units (to 3 with colour legs).
- **Dark-pion portal.** pi_D |H|^2 / M_s is neutral under all visible U(1)s, so it is not selection-forbidden. The obstruction is that no state couples both sectors (the dark sector is not on this quiver). CONDITIONAL (mediator / D7 or closed-string data).

## What it implies for the 9 required failures
| Failure | Selection-rule verdict |
|---|---|
| Dark radiation (GM z) | **Truly zero.** The pure quiver gives z = 0 exactly (charges under Q1-Q0, Q2-Q0, 2Q4-Q3, 9Q0+3Q3+Q5). With D7 legs, z <= e^-39..49 = 1e-17..4e-22. No instanton rescue. BLOCKED confirmed. |
| Neutrino scale | **Truly zero from this sector.** Weinberg and NN are exactly zero in the pure quiver. With D7 legs, S >= 29.5, which gives m_nu ~ v^2 e^-S/M_s ~ 3e-24 GeV and M_N <= 230 GeV (colour legs) or <= 7e-7 GeV. The neutrino scale has to come from elsewhere (E3 on tau_s, LVS Weinberg), not from fractional instantons. |
| Baryogenesis | **Truly zero on the quiver route.** It needs M_1 ~ 2e10, i.e. S ~ 11 (about 1.1 node units), but the smallest NN class is 3 units (with D7 legs) or none at all. The board's tuned Majorana cycle is a closed-string E3, outside this table. |
| Flavour (B2 massless family) | **Truly zero at the needed size.** It is not a U(1) zero, but the only pure correction is e^-59 = 2.4e-26. A lift needs an E3/D7 or geometric texture, not fractional instantons (consistent with Q21/Q20). |
| Hypercharge | **DERIVED structural.** The D3-only Y is anomalous (Y . diag(N)A != 0), so the massless Y must mix in D7 U(1)s. This fits the board's need for a D7 hypercharge and its k_Y problem. Not instanton-related. |
| Dark pions | **Not a selection zero.** The |H|^2 portal is charge-allowed. The failure is the missing mediator, so it is CONDITIONAL on D7/closed-string couplings. |
| Volume hold, gauge abs, dark energy | Untouched by visible-sector selection rules. They are moduli or normalisation questions. |

Collateral wins (not failures):
- Proton is safe: perturbatively exact, at most e^-19.7 suppressed with D7 legs.
- The mu-term is mu <= 7e-7 GeV, effectively zero. This is a mu-problem: mu must come from SUSY breaking, and the GM route is zero too. **Flag it to the lead.**

**Bottom line.** None of the 9 failures becomes "instanton-suppressed by a usable e^-S". The pure quiver has 4 instanton-exact U(1)s that make every forbidden operator an exact zero. Rescue routes go through D3-D7 zero modes (CONDITIONAL on D7 data) and cost >= 2 to 5 node units, i.e. e^-20 to e^-49. They are usable only for the proton (as protection), and are far too small for GM z, the neutrino mass, M_N, mu or flavour. The open caveats are:
- the D7 intersection data;
- zero-mode lifting without an orientifold;
- alpha_b^-1 = 1/(6 g_s) is the symmetric-point value. Blow-up moduli shift the node couplings while keeping sum = 1/g_s, so a single node unit could be smaller, but the exact-U(1) zeros are unaffected.
