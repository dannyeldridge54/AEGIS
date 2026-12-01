# C289 result: knob census (run 2026-12-01 10:05 CT, after the lock)

| Candidate | Knobs | Retired (now on the derived path) | Score | Φ after the joint refit |
|---|---|---|---|---|
| lbu | 36 | 5: EWSB, M1, branch, cpAD, dark_sign | 12 → 12 | 34.95 → 34.95 |
| one-host | 37 | 3: EWSB, cpAD, dark_sign | 56 → 56 | 1153.96 → 1153.96 |
| blow-up | 36 | 4: EWSB, branch, cpAD, dark_sign | 72 → 72 | 8862.7 → 8625.4 |
| mirror | 36 | 5: EWSB, MN2, cpAD, dark_sign, tauY | 148 → 148 | 2197.5 → 1953.1 |

**Predictions:**
- **P1 FAILED.** Only 3–5 knobs per candidate retire, not the 22–27 that are Fisher-dead. A zero Jacobian column means the knob is flat around its value. It does not mean the knob can be switched off: off switches the code path, and a light flips.
- **P2 held.** Ω_Λ, ⁷Li, the flavour ε/q, τ_Y and w0/wa all stay.
- **P3 held.** No score changed.

**Implementation:**
- The retired knobs are frozen at None in PINCH_STATE frozen; the backup is PINCH_STATE_pre_C289.json.
- The states of record take the joint-refit state (never backward: the same score and a lower or equal Φ); backups are C191_fitall_*_pre_C289.json.
- Parity between the sieve and lungs.score: PASS.

**What each remaining lbu knob holds** (the light that flips when the knob is switched off):

| Knob(s) | Lights held | What it stands in for |
|---|---|---|
| knob_eps_up | U42 up/down/lepton masses, nu_split, PMNS, CKM, U55:knob_up (7) | the flavour hierarchy (G48) |
| knob_w0, knob_wa | U58 drift, U62 DESI, U50 sound, U59 coupled, U63 axion (5) | the dark-energy thread (G16/G30) |
| knob_zGM | U60 axion DR, U48 extra radiation, U36 asymmetry, U4 dNeff, U41 leptogenesis (5) | Giudice–Masiero Z = 6.4 (G63; natural about 1) |
| knob_MN3 | U40 nu_inverse, nu_osc_scale, U42 nu_split (3) | heavy neutrino partner, 8.7e12 GeV (G49) |
| knob_tauY | U53 sin2w, hypercharge_D7 (2) | the D7 hypercharge cycle (G33) |
| eps_down, eps_lepton, q_up, q_down, q_lepton | U42 masses, U55 windows (2 each) | flavour (G48) |
| ckm12, ckm13, ckm23, ckmd, pmns12, pmns13, pmns23, btau, nuCP, MN2 | U42 CKM / PMNS / b_tau / nu_CP / nu_split (1 each) | flavour mixing (G48/G49) |
| knob_OmegaL | U44 Ω_Λ | the cosmological constant (G45); declared input |
| knob_Li7 | U44 ⁷Li | the lithium problem (G58); declared nuisance |
| knob_S8 | U48 S8 (DES) | extra small-scale suppression (G22) |
| knob_B | U61 IGMF | magnetogenesis (G64) |
| knob_n_dark | U43 neutron beam lifetime | beam/bottle gap (G57) |
| knob_beta | U36 birefringence | rolling-axion twist (G15) |
| knob_W0flux | U36 W0_explicit | an explicit flux vacuum (G26) |
| knob_hid | U22 hidden_EFT | the hidden-sector scale (G61; the derived Λ/M_s ≈ 0.37 vs the knob's 0.0089) |
| knob_mgD | U57 plasma | dark photon mass (G65) |
| knob_zD | U60 moduli_split | dark-Higgs coupling (G27) |

**Honest scoreboard, lbu:**
- 131 scored lights: 128 IN, 3 EDGE.
- Of the IN lights, **96 are IN with no knob holding them**; 32 are held by a knob.
