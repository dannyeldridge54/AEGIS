"""Catalogue every engine run of the 29 Nov session: category, hash, lock, script, result, verdict (Danny 09:52)."""
import hashlib, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = [
 ('D2533', 'engine / dials', 'V2 + V8', 'PREREG_D2533_SET1', 'set1_d2533', 'V2 VOID (D2533a); V8 closed'),
 ('D2534', 'geometry / flavour', 'family tori', 'PREREG_D2534_SET2', 'family_tori_d2534', 'rank-1 Yukawa'),
 ('D2535', 'geometry / hold', 'hidden flavours', 'PREREG_D2535_SET3', 'hidden_flavours_d2535', 'RISK (N_f = 2 after D2535a)'),
 ('D2537', 'geometry / tilt', 'tilt = alpha-prime^3', 'PREREG_D2537_SET4', 'tilt_volume_d2537', 'CONSISTENT chi 4-14'),
 ('D2540', 'radiation', 'Delta N_eff redo', 'PREREG_D2540_NEFF_REDO', 'neff_redo_d2540', 'superseded by D2546/D2547'),
 ('D2541', 'radiation', 'modulus T_R', 'PREREG_D2541_V13', 'modulus_TR_d2541', 'tabulated'),
 ('D2542', 'dark matter', 'wino yield', 'PREREG_D2542_V14', None, 'OVERCLOSE (light modulus)'),
 ('D2546', 'radiation', 'Delta N_eff by mass', 'PREREG_D2546_NEFF_BY_MASS', 'neff_by_mass_d2546', 'superseded by D2547'),
 ('D2547', 'dark matter', 'g* + gravitino', 'PREREG_D2547_GSTAR_GRAVITINO', 'gstar_gravitino_d2547', 'TENSION'),
 ('D2549', 'geometry / grower', 'CY grower', 'PREREG_D2549_GEOMETRY_GROWER', 'cy_grower_d2549', 'FOUND 7'),
 ('D2550', 'geometry / library', 'CY library', 'PREREG_D2550_CY_LIBRARY', 'cy_library_d2550', 'BUILT 773'),
 ('D2551', 'side test (nuclear)', 'magic ladder', 'PREREG_D2551_MAGIC_LADDER', 'magic_ladder_d2551', 'FAIL as locked'),
 ('D2552', 'geometry / layer 2', 'singular points', 'PREREG_D2552_LAYER2', 'layer2_d2552', '14/14 compact, 4 P^2'),
 ('D2553', 'geometry / Hodge', 'Hodge v1', 'PREREG_D2553_HODGE', 'hodge_d2553', 'VOID'),
 ('D2554', 'geometry x primes', 'tandem', 'PREREG_D2554_TANDEM', 'tandem_d2554', 'all NULL; Hodge fixed'),
 ('D2556', 'geometry -> UFE', 'tilt from chi', 'PREREG_D2556_GEOMETRY_FILLS_TILT', 'geometry_tilt_d2556', 'GEOMETRY-FIT chi 8/12/14'),
 ('D2559', 'hold', 'hold chi = +12', 'PREREG_D2559_HOLD_ENGINE', 'hold_engine_d2559', 'NONE'),
 ('D2562', 'reverse', 'reverse run', 'PREREG_D2562_REVERSE', 'reverse_d2562', 'no point with collider limits'),
 ('D2563', 'dark side', 'dark-photon engine', 'PREREG_D2563_DARK_ENGINE', 'dark_engine_d2563', 'NONE (CMB)'),
 ('D2564', 'negative space', 'negative-space engine', 'PREREG_D2564_NEGATIVE_SPACE_ENGINE', 'negative_space_d2564', 'FIT dN 0.134'),
 ('D2565', 'full field', 'full field S1-S3', 'PREREG_D2565_FULL_FIELD', 'full_field_d2565', 'S3 21/22'),
 ('D2566', 'hold', 'mirror hold', 'PREREG_D2566_MIRROR_HOLD', 'mirror_hold_d2566', 'holds only at g_s 0.1'),
 ('D2567', 'pulse', 'three engines (capped)', 'PREREG_D2567_THREE_ENGINE_PULSE', 'three_engine_pulse_d2567', 'NOT-STABLE by 12'),
 ('D2568', 'pulse', 'three engines (uncapped)', 'PREREG_D2568_PULSE_UNCAPPED', 'pulse_uncapped_d2568', 'STABLE at 14'),
 ('D2569', 'round trip', 'backwards/forwards x2', 'PREREG_D2569_ROUND_TRIP', 'round_trip_d2569', 'CLOSES'),
 ('D2571', 'full read', 'timeline', 'PREREG_D2571_FULL_READ', 'full_read_d2571', 'CONSISTENT'),
 ('D2574', 'hold', 'strong-coupling xi', 'PREREG_D2574_FULL_E_HOLD', 'full_e_hold_d2574', 'STOPPED (Danny)'),
 ('D2575', 'hold / positive space', 'positive layer', 'PREREG_D2575_POSITIVE_SPACE_ENGINE', 'positive_space_d2575', 'STOPPED (Danny)'),
 ('D2576', 'four-engine system', 'forward/backward/reverse', 'PREREG_D2576_FOUR_ENGINE', 'four_engine_d2576', 'SAME-RESULTS; hold CONDITIONAL-PASS (analytic)'),
 ('D2577', 'outside-in / registry / checklist', 'outer layers inward', 'PREREG_D2577_OUTSIDE_IN', 'outside_in_d2577', 'PASS; new TENSION: volume modulus below BBN'),
 ('D2585', 'radiation', 'gravitino scan', 'PREREG_D2585_GRAVITINO_SCAN', 'gravitino_scan_d2585', 'axion channel >= 0.31'),
 ('D2586', 'helix bracket', 'endpoints', 'PREREG_D2586_HELIX_BRACKET', 'helix_bracket_d2586', 'ENDPOINTS-FOUND'),
 ('D2587', 'full web', 'coupled web', 'PREREG_D2587_FULL_WEB', 'full_web_d2587', 'NOT-CLOSED (one combination)'),
 ('D2588', 'centre engines', 'X, A, F', 'PREREG_D2588_CENTRE_ENGINES', 'centre_engines_d2588', 'NOT-CLOSED'),
 ('D2589', 'cascade', '13-point cascade', 'PREREG_D2589_CASCADE_13', 'cascade13_d2589', 'PATTERN'),
 ('D2593', 'vortex math (parked)', 'dual engine', 'PREREG_D2593_VORTEX_DUAL_ENGINE', 'vortex_dual_d2593', 'MAPS-EXACTLY'),
 ('D2594', 'hold / phi0', 'phi0 + baryogenesis', 'PREREG_D2594_PHI0_BARYO', 'phi0_baryo_d2594', 'phi0 ~ M_P; ROUTE-CLOSED'),
 ('D2595', 'ladder', '17 layers', 'PREREG_D2595_FULL_LADDER', 'full_ladder_d2595', 'SUPERSEDED (D2601a)'),
 ('D2596', 'ladder', 'sets 5-8', 'PREREG_D2596_SETS_5_8', 'sets5_8_d2596', 'SUPERSEDED (D2601a)'),
 ('D2597', 'ladder', 'EFT control', 'PREREG_D2597_EFT_CONTROL', 'eft_control_d2597', 'SUPERSEDED (D2601a)'),
 ('D2598', 'ladder', 'soft Majorana', 'PREREG_D2598_SOFT_MAJORANA', 'soft_majorana_d2598', 'SUPERSEDED (D2598a/D2601a)'),
 ('D2599', 'ladder', 'post-referee', 'PREREG_D2599_POST_REFEREE', 'post_referee_d2599', 'SUPERSEDED (D2599a)'),
 ('D2600', 'hold / start', 'hand-over start', 'PREREG_D2600_HANDOVER_START', 'handover_start_d2600', 'WITHDRAWN (D2600a)'),
 ('D2601', 'hold / requirement', 'modulus fraction', 'PREREG_D2601_MODULUS_FRACTION_REQ', 'modulus_fraction_d2601', 'REQUIREMENT-STATED (referee BALANCED)'),
 ('D2602', 'hold / centre', 'joint potential', 'PREREG_D2602_CENTRE_JOINT_POTENTIAL', 'joint_potential_d2602', 'WITHDRAWN (D2602a)'),
 ('D2603', 'hold / barrier', 'volume during inflation', 'PREREG_D2603_VOLUME_BARRIER', 'volume_barrier_d2603', 'NOT-HELD (D2603b)'),
 ('D2604', 'hold / routes', 'routes 1 and 2', 'PREREG_D2604_VOLUME_HOLD_ROUTES', 'volume_routes_d2604', 'Route 1 HELD-ALIGNED (D2604b)'),
 ('D2605', 'hold / flip-flop', 'flip-flop engine', 'PREREG_D2605_FLIPFLOP_ENGINE', 'flipflop_d2605', 'FAILURES (G3); table'),
 ('D2609', 'hold / flip-section', 'alternating push', 'PREREG_D2609_ALTERNATING_PUSH', 'alternating_push_d2609', 'FLIP-PARTIAL'),
 ('D2613', 'engine / package', 'regression', 'PREREG_D2613_ENGINE_PACKAGE', 'test_regression', 'NOT-VALIDATED as locked; reproduces D2605 at stop 100'),
 ('D2614', 'hold / response', 'package response + decays', 'PREREG_D2614_PACKAGE_RESPONSE', 'd2614_response', 'FAST-INVALID (S4 3%); tolerance table'),
 ('D2615', 'inflation / tilt', 'tilt re-score', 'PREREG_D2615_TILT_UPLIFTED', 'd2615_tilt', 'CHI12-PASSES; centring chi 16-20'),
 ('D2608', 'hold / volume-bracket', 'zero bracket', 'PREREG_D2608_ZERO_BRACKET', 'zero_bracket_d2608', 'BRACKET-NEEDS-n_X=2'),
]
HYP = ['H-D2555', 'H-D2558', 'H-D2560', 'H-D2561', 'H-D2566', 'H-D2570', 'H-D2572', 'H-D2573', 'H-D2578', 'H-D2582', 'H-D2590', 'H-D2591', 'H-D2592', 'H-D2593', 'H-D2605', 'H-D2606', 'H-D2607', 'H-D2608']
def find(name, folder):
    if not name: return None
    for d, _, fs in os.walk(os.path.join(ROOT, folder)):
        for f in fs:
            if f.startswith(name) and not f.endswith('.sha256'): return os.path.relpath(os.path.join(d, f), ROOT)
cat = []
for d, c, t, lock, script, verdict in RUNS:
    res = [os.path.relpath(os.path.join(ROOT, 'field_tests/results', f), ROOT) for f in sorted(os.listdir(os.path.join(ROOT, 'field_tests/results'))) if f.lower().startswith(d.lower())]
    row = dict(id=d, category=c, title=t, lock=find(lock, 'field_tests/rules'), script=find(script, 'tools'), results=res, verdict=verdict)
    row['hash'] = hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()[:12]; cat.append(row)
by = {}
for r in cat: by.setdefault(r['category'], []).append(r['id'])
json.dump(dict(note='Catalogue of the 29 Nov 2026 engine runs; hypotheses stored in the D-notes as H-D####.', runs=cat, by_category=by, hypotheses=HYP,
               data_stores=['geometry/cy_library_v1.json', 'geometry/cy_index_v1.json', 'geometry/field_registry_v1.json', 'geometry/field_timeline_v1.json', 'geometry/field_registry_v2.json', 'bridge/UFE_COMPLETE_FIT_CHECKLIST.md']),
          open(os.path.join(ROOT, 'geometry/engine_runs_catalog.json'), 'w'), indent=1)
print(len(cat), 'runs catalogued in', len(by), 'categories')
