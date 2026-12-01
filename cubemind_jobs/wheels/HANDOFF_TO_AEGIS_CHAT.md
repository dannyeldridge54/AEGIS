# Hand-off from the cloud chat (29 Nov 2026, 13:00–15:25 CT) — read all of this before acting

You are the AEGIS chat connected to Danny's PC. A separate cloud chat (read-only on the repo, so it could not push) worked alongside you this afternoon. This note is everything it did and where it stopped. The attached `wheel_engine_v6.zip` holds all the code, results and data. Nothing in it has been committed yet: committing it is step 1 for you.

## 1. What Danny asked for, in order
1. Stage the UFE goalposts, run them through the engine ("the wheel"), and mark each one.
2. Build an engine that takes an equation, tokenizes every symbol, number, exponent and operator onto spinning wheels, reads them through lenses, spins them to numbers, and also runs in reverse (data → equation). Then improve its speed and coverage in rounds ("like we went 100× before").
3. Add a control panel: add and remove wheels, switches, wiring.
4. Add a layered memory and tokenizer that gets more accurate as it runs, built to feed CubeMind and to survive upgrades without a reset.
5. Get all of this to you (this note).

## 2. Goalpost audit (against branch unify-bg at 877249d, D2625)
- All 13 locks D2613–D2625 verified: the sha256 files match, and every lock commit precedes its result commit.
- The runs D2614–D2625 were re-run on a clean machine and **all reproduce bit for bit**. Timing fields are the only difference. d2615 needs `camb` installed.
- Marks confirmed as on `bridge/UFE_FULL_DERIVATION_GOALPOSTS.md`. No mark changed.
- Problems found:
  - Only **1 of 22 goalposts is registered** in `aegis_engine` (the volume node). The inflation node still says `stub` even though U1 and U4 are DERIVED.
  - `aegis_engine/runs/d2620_lens.py` and `d2620a_lens_v2.py` crash in `show()`: `KeyError: 'lambda_ratio'` (code drift in the lens).
  - The D2613 regression is still FAIL against D2605 (4.8–5.5% vs a 2% bar). This is already explained by the bond term (r_osc); recorded as a known gap.
- Literature leads for the open rows:
  - U8: non-Higgsable seven-branes sit at strong coupling with τ at ρ or i ([1603.01639], already cited). That supports g_s = 1.155 as a description gap, not a contradiction.
  - U12 and the visible/dark condition: hep-th/0701154 (not yet cited) gives magnetised-D7 couplings as Re T − f Re S. It does **not** supply the T_dark − T_vis form that condition needs.
  - U5 / Kallosh–Linde: 2308.00302 (not yet cited) stabilises two Kähler moduli with the inflaton as the volume, but its scale comes out about 10× off. It does not solve the problem.

## 3. Wheel Engine (in the zip: `wheel_engine.py`)
Equations go in as written (unicode, `4(2π)³`). Every token goes on rings by depth. There are two settings (as-written and canonical) and lenses for structure, scaling, units and famous numbers (flag only).
- **Forward:** spin, spin-up sweep, step back.
- **Reverse:** power laws plus sums and logs, scored by MDL against shuffled-data controls. A pattern counts only if p < 0.05.
- **Constant recogniser:** has its own random control.
- **Units fixer:** proposes the missing factor when the two sides disagree.
- **Board:** add, remove, swap and restore wheels; switches; manual wires; frozen dials; engine wheels (wrap any computation); dependency-ordered spin that names the missing dials; shadow test (what stops if a wheel is removed); tilt (stiff and sloppy directions); uncertainty propagation; backwards solving; IN/EDGE/OUT lights; save and load.
- **Speed:**
  - The vectorised reverse spin is 243× faster than a plain loop.
  - The repo's n_s evaluator is the bottleneck, at about 300 ms per new input. With caching plus a checked stand-in, a 20-point sweep went from 5.75 s to 0.003 s.
  - Changed-only spins re-fire just what moved.
  - Stand-ins are checked at unseen points, cover only the outputs that pass, and are refused otherwise.

## 4. The corrected 22-goalpost board (`fix_run.py` → `goalpost_board.json`)
- Volume is a switch: AdS reference 1.111e4, or the uplifted **1.92e4**, which is what the repo's U9/U10 work uses.
- m3/2 is the dial. U9 runs backwards: W0 = m32·Vol/(C_K·M_P).
- U10 is a wired chain: U10a μ = 0.348·m32/√Vol/H_INF → U10b Γφ = 2μ³(H_INF/M_P)²/(48π), plus U10c r from the stored D2614 S1 runs (the repo's own `r_of`) → U10 ΔN_eff = 1.65·r·√(Γinf/Γφ). **This reproduces all six stored D2621 predictions to 1e-16.**
- U11 is a lookup of the locked D2616 table (T_rh → minimum Br_N).
- 10 wheels spin; 15 rows have no equation yet. The 3D view is the artifact "Potter's Wheel Board" in Danny's gallery.

## 5. Wheel Memory (`wheel_memory.py`, `memory_run.py`, `upgrade_run.py`): the CubeMind feed
- Every wheel fire goes recall → compute → record.
  - L1: exact recall, with keys in the same scheme as `aegis_engine/store.py`.
  - L2: `KIND:VALUE` tokens in the `cm_tokenize` style.
  - L3: an inverted index.
  - L4: BPE-style merges learned from VERIFIED runs only.
  - L5: stand-ins refit from stored runs.
- **Sweep:** 576 board spins means 5,760 fires, of which 132 were computed. The repeat sweep was 81× faster. Index queries take under 1 ms.
- **Merges:** it learned `1/√Vol` as one piece (U5, U10a).
- **Learning curve:** the n_s stand-in error went 0.35% → 6.5e-5 → 1.5e-6 as stored runs grew from 2 to 6, then flattened at the engine's own noise floor.
- **Upgrades without a reset:** raw runs are never discarded, and tokens, index and merges are refiled from them (all 132 in 0.03 s vs 4.3 s to recompute). Token IDs are append-only, with 0–93 reserved (30 named kinds plus 64 spares). After the tokenizer v2 upgrade, every v1 ID was unchanged. `supersede()` marks corrections and never deletes.
- **Export** `cubemind_wheels/`: 132 records, 291 vocab entries, 0 round-trip mismatches, 0 duplicate hashes, **PASS** (the same three rules as `cm_tokenize`). `HANDOFF.md` inside has CubeMind's rules: learn only from VERIFIED:1; merges are priors, never evidence.

## 6. Findings for you to check (not yet in any D-note)
1. **The `running` output of `tools/rings/four_engine_d2576.py` jitters about 0.4% from point to point**: numerical noise in the evaluator. The n_s noise floor is about 1e-6. Running is a reported goalpost output, so this is worth a look.
2. At m3/2 = 1e14 GeV and Vol 1.92e4, the repo's own normalisation gives **W0 ≈ 8** (order one). At the AdS volume it is ≈ 4.8. The old whole-map gap row "W0 = 5.6e-9" looks like it is from the low-scale era and may be stale. Please confirm or correct it.
3. At the uplifted volume, χ = 12 gives n_s = 0.9680: EDGE for CMB+DESI, OUT for P-ACT-LB. χ 20–22 passes both, and at AdS χ 12–14 passes both. This is consistent with D2615's centring at χ 20. It is a reading, not a new claim.

## 7. What to do next, in order
1. Unpack the zip into `cubemind_jobs/wheels/`. In every script, change `HERE = '/home/claude/wheels'` to the unpacked path. Run from the repo root: `fix_run.py`, then `memory_run.py`, then `upgrade_run.py`. Each must end with `pass=True` and U10 max rel ≤ 1e-12. Commit, and auto-push per the standing rule.
2. Lock, then check finding 1 (running jitter) and finding 2 (the W0 gap row), the usual way: PREREG + sha256 first.
3. Fix the D2620/D2620a `KeyError` and register the goalposts in `aegis_engine/registry.py`, so the engine and the board agree.
4. Hand `cubemind_wheels/` to CubeMind, beside the `cm_tokenize` outputs.
5. Next board gain: give wheels to the rows that have equations in D-notes (U6 alignment, U19 via ΔN_eff), so more of the 22 spin.

Danny's standing rules apply as always: lock before computing; report failures as plainly as passes; keep cost low; and ask him only when a decision cannot be undone.

## 8. Added at 15:35: C1, the full-equation lens pass (`cloud_runs/`, locked in PREREG_C1_FULL_LENS.md, sha256 15241b6e…)
- **Phase A, fixed maths: 5/5 PASS.**
  - E(ρ,3/2) by Chowla–Selberg = 8.89274510040, matching constants.py to 3e-13. A brute lattice sum agrees to 3e-8.
  - Plateau 16ζ(2)/(3ζ(3)) = 7.29831.
  - aκ = π exactly.
  - g_s at ρ = 2/√3 = 1.15470.
  - n_X/B = 11/28.
- **Phase B, all 13 scored observables plus the BBN pulls,** at χ = 12 and both volumes, for ΔN_eff 0.134 and 0.166: **no term OUT in any of the four settings.**
  - EDGE (1–2σ): ΔN_eff (+1.1σ against Planck's −0.054 ± 0.17), θ12 (+1.03σ, JUNO), Y_p (+1.33σ), D/H (−1.12σ), and n_s at the uplifted volume only.
- **Phase C, scan of χ 8–22 × both volumes × both ΔN_eff values (32 settings): 22 have zero OUT.** The only blocker anywhere is n_s.
  - The passing window is χ 8–16 at the AdS volume and χ 12–22 at the uplifted volume.
  - **χ 12, 14 and 16 pass at both volumes.**
- **Phase D, lensing 13 written pieces of v6:** no unit clashes. The hubs are 𝒱 (5 pieces) and Im τ (3 pieces).

## 9. Added at 16:05: rounds C2–C5. Full notes in `cloud_runs/CLOUD_DERIVATION_LOG.md`; every round locked with sha256.
- **C2:** only 2 shapes sit in the χ 12–16 window with a P² point: 59cd5a95d4a1 (25, 19, no singular curves) and e300b44ea36f (21, 15). **U21a is stale on the board**: D2617 already gave 0e52f78c5ce6 its Hodge numbers (36, 27).
- **C3:** misalignment = 3/(2β), derived exactly, matches 14 engine points to 0.3%.
- **C4:** the bond from K. A positive-power X metric can never hold the volume. For K_XX̄ = Aτ^{−n1} − Bτ^{−n2}, β_eff = (3−n1)(3−n2)/3. Kallosh–Linde (arXiv:1112.4488) gives β_eff = 4 and m_T² = 24H².
- **C5:** with that in the volume engine, all 21 cases are held. FAIL as locked: 20 of 21 match, and the miss is in the safe direction. Alignment becomes centring β_KL(T+T̄) = 3/4 within 0.75%–22%.
- **Please confirm and commit these proposed marks:** U5 → DERIVED-CONDITIONAL (condition: a IIB origin of the Kallosh–Linde term); U6 sharpened; U21a → CLOSED-BY-D2617; U21 narrowed to 2 shapes.

## 10. Added at 16:30: rounds C6–C12 plus an independent referee. Read cloud_runs/CLOUD_DERIVATION_LOG.md and REFEREE_C1_C7.md.
- **All 25 rows now have a wheel.**
  - 21 spin.
  - U12 names its missing inputs: m_Hu², m_Hd², Bμ.
  - U15 names its missing inputs: an O(1) instanton, odd flux, and no vector-like zero modes. The rigid divisor is met by the P² point.
  - U18 carries the DESI goalpost.
- **Most important, for you to check first: U13 is now TENSION.** With tan β ≈ 1, vacuum stability caps M_S near 1e11 GeV, which is below the whole U9 window if M_S ≈ m3/2. Run a two-loop matching (SusyHD or FlexibleSUSY) at m_t = 172.52 and test sequestered soft masses.
- **U5 conflict:** the KL hold gives m_T = 2.4e13 GeV, but v6 §6 asks for 5e13. Reconcile D2603 against D2604.
- **New derived results:**
  - β_eff = (3−n1)(3−n2)/3 (C4).
  - A logarithmic coupling also holds the volume, with β_eff = 3/q (C11).
  - Misalignment = 3/(2β) (C3).
  - U6 is a centring TUNING (about 1 in 130 at the light end).
- **Literature not yet cited in the repo:**
  - 2506.08083 (a IIB log coupling)
  - 1404.0817 (the Higgs split needs hypercharge flux)
  - 2504.16337 (DESI thawing fit: w0 −0.863, wa −0.496; the reverse thread has −0.789, −0.355)
  - 2407.20788 (a weakly coupled heterotic dual at ρ)
  - 0811.4599 (the chiral-model template for 59cd and e300)
  - 2609.28740 (the SM instability scale)

## 11. Added at 17:05: the fold built on the wheel (C13–C16)
- The Reid counter validates 8/8 and the quasi-smoothness test 9/9.
- **The two P² candidates (59cd, e300) admit no O3/O7 orientifold** (single or triple flips).
- Seven other χ 12–16 shapes do. **Lead: d2b32128761b** (χ 12, (22, 16)): O7 at x0 = 0 or x4 = 0, with 5 rigid divisors off the O7.
- Next on the PC: del Pezzo type of those 5 divisors, the O7 tadpole, the Freed–Witten flux, and chiral intersections.

## 12. Added at 17:40: the LIVE BOARD (`live_board.py`). Everything from today is wired in as wheels.
- Run from the repo root: `python3 cubemind_jobs/wheels/wheels/live_board.py`. Turn any dial on the command line, e.g. `seq_power=0.5` or `m32=3e12` (repoint HERE first).
- 25 wheels: U1–U20, plus the hold strength (C4), centring (C5), the window, the Higgs-stability bound (C17), the wino (C21), DESI (C21) and the Higgs split (C22).
  - Every fixed number is a dial with its source (see `dials` in live_board_state.json).
  - Every row gets IN/EDGE/OUT lights.
  - Conflict rules run on each spin.
- First spin 1.6 s; repeat spin 0.00 s (25/25 recalled from memory). Turning one dial recomputes only the wheels that depend on it (2 of 25 for seq_power).
- **Conflicts it raises at the defaults** (m3/2 = 1e14, 𝒱 = 1.92e4, strong sequestering):
  1. the wino comes out at 1.4e7 GeV against the 0.687 TeV target (C21: stale low-scale prediction);
  2. the reverse thread is OUT against DESI+Pantheon+ and +Union3 at the assumed ρ = −0.85 (needs the real chains);
  3. H_u and H_d are degenerate until the hypercharge fluxes are set.
- **EDGE:** n_s (uplifted volume), ΔN_eff, θ12, Y_p, D/H.
- **Also from C21–C23:** the wino is stale on the high-scale branch; the U12 split comes from hypercharge flux on different curves; U2 and rung 3 come down to one exponent p (wall).
