
## AUTO turn 2026-11-30 17:58
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: ['knob_w0']
- TEETH: all PASS

## AUTO turn 2026-11-30 18:03
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: ['knob_w0']
- TEETH: all PASS

## AUTO turn 2026-11-30 18:06
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: ['knob_w0']
- TEETH: all PASS

## SLOW track 2026-11-30 18:07
- controls: 14/14 PASS
- C157 SN swap: Pantheon+ w0 -0.949 (1.1 sigma from -1, dchi2 3.9); DES-Dovekie w0 -0.926 (1.6 sigma, dchi2 4.4) -> SN-ROBUST

## AUTO turn 2026-11-30 18:10
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 18:12
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 18:15
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 18:18
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 18:21
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 18:26
- quiver_mirror: 92/116 gates closed; containers not solid both ways: none
- quiver_onehost: 79/106 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 18:33
- controls: 14/14 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 18:35
- quiver_mirror gate U56:np: None -> CLOSED
- quiver_mirror: 93/117 gates closed; containers not solid both ways: none
- quiver_onehost gate U56:np: None -> CLOSED
- quiver_onehost gate U56:alpha_MZ: None -> OPEN
- quiver_onehost: 80/108 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 18:38
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 18:46
- quiver_mirror: 93/117 gates closed; containers not solid both ways: none
- quiver_onehost: 80/108 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 18:54
- controls: 14/14 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 18:54
- quiver_mirror gate U57:cores: None -> OPEN
- quiver_mirror gate U57:cluster: None -> OPEN
- quiver_mirror: 93/119 gates closed; containers not solid both ways: none
- quiver_onehost gate U57:cores: None -> OPEN
- quiver_onehost gate U57:cluster: None -> OPEN
- quiver_onehost: 80/110 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 18:59
- quiver_mirror gate U57:cores_ions: None -> OPEN
- quiver_mirror: 93/120 gates closed; containers not solid both ways: none
- quiver_onehost gate U57:cores_ions: None -> OPEN
- quiver_onehost: 80/111 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 18:59
- controls: 16/16 PASS
- dupes quiver_onehost: control PASS; new duplicates [('dark_mismatch', 'dark_proton')]
- dupes quiver_mirror: control PASS; new duplicates [('dark_mismatch', 'dark_proton')]

## AUTO turn 2026-11-30 19:04
- quiver_mirror: 93/120 gates closed; containers not solid both ways: none
- quiver_onehost: 80/111 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 19:05
- controls: 16/16 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 19:09
- POST quiver_mirror FAILED:        ~~~~~~~~~~~~~~~^^
  File "/home/claude/wheels/wheel_memory.py", line 247, in _ensure_v6
    self.c.execute('INSERT INTO vocab VALUES (?,?,1)', (f'KIND:{k}', i))
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.IntegrityError: UNIQUE constraint failed: vocab.id

- quiver_mirror: 93/120 gates closed; containers not solid both ways: ['p']
- quiver_onehost gate U57:plasma: None -> OPEN
- quiver_onehost: 80/112 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U57:plasma']

## SLOW track 2026-11-30 19:10
- controls: 17/17 PASS

## SLOW track 2026-11-30 19:19
- controls: 19/19 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- C157 SN swap: Pantheon+ w0 -0.949 (1.1 sigma from -1, dchi2 3.9); DES-Dovekie w0 -0.926 (1.6 sigma, dchi2 4.4) -> SN-ROBUST

## AUTO turn 2026-11-30 19:20
- POST quiver_mirror FAILED:        ~~~~~~~~~~~~~~~^^
  File "/home/claude/wheels/wheel_memory.py", line 247, in _ensure_v6
    self.c.execute('INSERT INTO vocab VALUES (?,?,1)', (f'KIND:{k}', i))
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.IntegrityError: UNIQUE constraint failed: vocab.id

- quiver_mirror: 93/120 gates closed; containers not solid both ways: ['p']
- quiver_onehost gate U58:drift: None -> OPEN
- quiver_onehost gate U59:coupled: None -> CLOSED
- quiver_onehost: 81/114 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U57:plasma', 'U58:drift', 'U59:coupled']

## SLOW track 2026-11-30 19:25
- controls: 20/20 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## SLOW track 2026-11-30 19:36
- controls: 21/21 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 20:35
- POST quiver_mirror FAILED: e/wheels/sound.py", line 16, in E
    a = 1/(1 + z); return math.sqrt(Om*(1 + z)**3 + Or*(1 + z)**4 + Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a)))
                          ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: math domain error

- POST quiver_onehost FAILED: e/wheels/sound.py", line 16, in E
    a = 1/(1 + z); return math.sqrt(Om*(1 + z)**3 + Or*(1 + z)**4 + Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a)))
                          ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: math domain error

- quiver_mirror: 94/123 gates closed; containers not solid both ways: ['g_s', 'p']
- quiver_onehost: 81/114 gates closed; containers not solid both ways: ['W0']
- TEETH FAIL (verdicts held until fixed):  Or*(1 + z)**4 + Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a))
                          ~~~~~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
ValueError: math domain error


## AUTO turn 2026-11-30 20:59
- POST quiver_mirror FAILED: e/wheels/gapmap.py", line 25, in build
    for g in GP.build(cand) + [dict(id=f'D{i:03d}', source=x['source'], gap=x['gap'], kind=x['kind'], closes=x['closes']) for i, x in enumerate(GP.deep(cand)) if x['kind'] != 'info']:
             ^^^^^^^^
AttributeError: module 'gaps' has no attribute 'build'

- POST quiver_onehost FAILED: e/wheels/gapmap.py", line 25, in build
    for g in GP.build(cand) + [dict(id=f'D{i:03d}', source=x['source'], gap=x['gap'], kind=x['kind'], closes=x['closes']) for i, x in enumerate(GP.deep(cand)) if x['kind'] != 'info']:
             ^^^^^^^^
AttributeError: module 'gaps' has no attribute 'build'

- quiver_mirror light U48:extra_radiation: IN -> OUT
- quiver_mirror gate U60:moduli_axionDR: None -> OPEN
- quiver_mirror gate U60:moduli_split: None -> OPEN
- quiver_mirror gate U60:moduli_last: None -> OPEN
- quiver_mirror gate U61:FIRAS: None -> CLOSED
- quiver_mirror gate U61:IGMF: None -> OPEN
- quiver_mirror gate U62:desi_dark_energy: None -> OPEN
- quiver_mirror: 95/129 gates closed; containers not solid both ways: ['knob_cpAD', 'W0', 'g_s']
- quiver_onehost light U48:extra_radiation: IN -> OUT
- quiver_onehost gate U60:moduli_axionDR: None -> OPEN
- quiver_onehost gate U60:moduli_split: None -> OPEN
- quiver_onehost gate U60:moduli_last: None -> OPEN
- quiver_onehost gate U61:FIRAS: None -> CLOSED
- quiver_onehost gate U61:IGMF: None -> OPEN
- quiver_onehost gate U62:desi_dark_energy: None -> OPEN
- quiver_onehost: 82/120 gates closed; containers not solid both ways: ['W0']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T2 wiring    FAIL  unwired dials []; loose data/strings ['tau_reio'] | quiver_onehost  T2 wiring    FAIL  unwired dials []; loose data/strings ['tau_reio']

## AUTO turn 2026-11-30 21:03
- quiver_mirror: 95/129 gates closed; containers not solid both ways: ['W0']
- quiver_onehost: 82/120 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:07
- quiver_mirror: 95/129 gates closed; containers not solid both ways: ['p']
- quiver_onehost: 82/120 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:26
- quiver_mirror gate U40:nu_inverse: CLOSED -> OPEN
- quiver_mirror gate U40:nu_osc_scale: CLOSED -> OPEN
- quiver_mirror gate U45:LVS_closure: CLOSED -> OPEN
- quiver_mirror gate U45:small_cycle_control: CLOSED -> OPEN
- quiver_mirror: 91/129 gates closed; containers not solid both ways: ['W0']
- quiver_onehost: 82/120 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:30
- quiver_mirror gate U45:LVS_closure: OPEN -> CLOSED
- quiver_mirror gate U45:small_cycle_control: OPEN -> CLOSED
- quiver_mirror: 93/129 gates closed; containers not solid both ways: none
- quiver_onehost: 82/120 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:34
- quiver_mirror: 93/129 gates closed; containers not solid both ways: none
- quiver_onehost: 82/120 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:38
- quiver_mirror gate U45:LVS_closure: CLOSED -> OPEN
- quiver_mirror gate U45:small_cycle_control: CLOSED -> OPEN
- quiver_mirror gate U63:scalar_dilaton: None -> OPEN
- quiver_mirror gate U63:scalar_axion: None -> OPEN
- quiver_mirror: 91/131 gates closed; containers not solid both ways: none
- quiver_onehost gate U63:scalar_dilaton: None -> OPEN
- quiver_onehost gate U63:scalar_axion: None -> OPEN
- quiver_onehost: 82/122 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:41
- quiver_mirror gate U45:LVS_closure: OPEN -> CLOSED
- quiver_mirror gate U45:small_cycle_control: OPEN -> CLOSED
- quiver_mirror: 93/131 gates closed; containers not solid both ways: none
- quiver_onehost: 82/122 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## AUTO turn 2026-11-30 21:46
- quiver_mirror: 93/131 gates closed; containers not solid both ways: none
- quiver_onehost: 82/122 gates closed; containers not solid both ways: ['W0']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T8 mirror    FAIL  differ ['lungs.py', 'wheel_config.json']; not in repo [] | quiver_onehost  T8 mirror    FAIL  differ ['lungs.py', 'wheel_config.json']; not in repo []

## AUTO turn 2026-11-30 22:23
- quiver_mirror gate U38:soft_scale: CLOSED -> OPEN
- quiver_mirror gate U39:susy_inflation: CLOSED -> OPEN
- quiver_mirror gate U39:r_prediction: CLOSED -> OPEN
- quiver_mirror gate U40:nu_inverse: OPEN -> CLOSED
- quiver_mirror gate U40:nu_osc_scale: OPEN -> CLOSED
- quiver_mirror gate U43:muon_mu_e_gamma: CLOSED -> OPEN
- quiver_mirror gate U43:electron_EDM: CLOSED -> OPEN
- quiver_mirror gate U43:neutron_EDM: CLOSED -> OPEN
- quiver_mirror gate U48:lensing_S8_Planck: CLOSED -> OPEN
- quiver_mirror gate U48:self_interaction: CLOSED -> OPEN
- quiver_mirror gate U59:coupled: CLOSED -> OPEN
- quiver_mirror light U59:coupled: IN -> OUT
- quiver_mirror gate U63:scalar_dark_energy: None -> OPEN
- quiver_mirror gate U54:LHC_wino: CLOSED -> OPEN
- quiver_mirror gate U12h:higgs_tanb: CLOSED -> OPEN
- quiver_mirror gate U13:stability: CLOSED -> OPEN
- quiver_mirror gate U13w0:wino0: CLOSED -> OPEN
- quiver_mirror gate U12t:ewsb: CLOSED -> OPEN
- quiver_mirror gate U13w:wino: CLOSED -> OPEN
- quiver_mirror: 80/131 gates closed; containers not solid both ways: ['dark_mismatch']
- quiver_onehost gate U59:coupled: CLOSED -> OPEN
- quiver_onehost light U59:coupled: IN -> OUT
- quiver_onehost gate U63:scalar_dark_energy: None -> OPEN
- quiver_onehost: 81/122 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## SLOW track 2026-11-30 22:39
- controls: 23/23 PASS
- dupes quiver_onehost: control FAIL; new duplicates none
- dupes quiver_mirror: control FAIL; new duplicates [('r', 'knob_cpAD')]
- metronome quiver_mirror: swing 1 in moved 7 amp 5.457; swing 2 out moved 5 amp 0.460; swing 3 in moved 3 amp 2.627; swing 4 out moved 6 amp 0.763 -> still ticking
- metronome quiver_onehost: swing 1 in moved 4 amp 5.087; swing 2 out moved 2 amp 0.704; swing 3 in moved 1 amp 0.172; swing 4 out moved 2 amp 0.112 -> still ticking
- C157 SN swap: Pantheon+ w0 -0.949 (1.1 sigma from -1, dchi2 3.9); DES-Dovekie w0 -0.926 (1.6 sigma, dchi2 4.4) -> SN-ROBUST

## AUTO turn 2026-11-30 22:48
- quiver_mirror gate U38:soft_scale: OPEN -> CLOSED
- quiver_mirror gate U39:susy_inflation: OPEN -> CLOSED
- quiver_mirror gate U39:r_prediction: OPEN -> CLOSED
- quiver_mirror gate U43:muon_mu_e_gamma: OPEN -> CLOSED
- quiver_mirror gate U43:electron_EDM: OPEN -> CLOSED
- quiver_mirror gate U43:neutron_EDM: OPEN -> CLOSED
- quiver_mirror gate U48:lensing_S8_Planck: OPEN -> CLOSED
- quiver_mirror gate U48:self_interaction: OPEN -> CLOSED
- quiver_mirror gate U54:LHC_wino: OPEN -> CLOSED
- quiver_mirror gate U12h:higgs_tanb: OPEN -> CLOSED
- quiver_mirror gate U13:stability: OPEN -> CLOSED
- quiver_mirror gate U13w0:wino0: OPEN -> CLOSED
- quiver_mirror gate U12t:ewsb: OPEN -> CLOSED
- quiver_mirror gate U13w:wino: OPEN -> CLOSED
- quiver_mirror: 94/131 gates closed; containers not solid both ways: ['W0']
- quiver_onehost: 81/122 gates closed; containers not solid both ways: ['W0']
- TEETH: all PASS

## SLOW track 2026-11-30 22:49
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 23:07
- quiver_mirror: 94/131 gates closed; containers not solid both ways: ['W0']
- quiver_onehost: 81/122 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 23:12
- metronome quiver_mirror: swing 1 in moved 8 amp 5.457; swing 2 out moved 3 amp 1.492; swing 3 in moved 0 amp 0.026 -> settled
- metronome quiver_onehost: swing 1 in moved 1 amp 0.675; swing 2 out moved 2 amp 0.746; swing 3 in moved 1 amp 0.187; swing 4 out moved 2 amp 0.119 -> still ticking

## AUTO turn 2026-11-30 23:14
- quiver_mirror: 94/131 gates closed; containers not solid both ways: none
- quiver_onehost: 81/122 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-11-30 23:24
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 4 amp 0.546; swing 2 out moved 2 amp 0.233; swing 3 in moved 1 amp 0.063; swing 4 out moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 1 amp 0.187; swing 2 out moved 2 amp 0.119; swing 3 in moved 0 amp 0.029 -> settled

## SLOW track 2026-11-30 23:30
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-11-30 23:32
- quiver_mirror: 94/130 gates closed; containers not solid both ways: none
- quiver_onehost: 81/121 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 23:43
- quiver_mirror: 94/130 gates closed; containers not solid both ways: none
- quiver_onehost: 81/121 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 23:48
- quiver_mirror: 94/130 gates closed; containers not solid both ways: ['knob_cpAD', 'W0']
- quiver_onehost: 81/121 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-11-30 23:58
- quiver_mirror gate U40:nu_inverse: CLOSED -> OPEN
- quiver_mirror gate U40:nu_osc_scale: CLOSED -> OPEN
- quiver_mirror: 92/130 gates closed; containers not solid both ways: none
- quiver_onehost: 81/121 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T1 controls  FAIL  22/23 PASS ['c_dark_ions'] | quiver_onehost  T1 controls  FAIL  22/23 PASS ['c_dark_ions']

## AUTO turn 2026-12-01 00:03
- quiver_mirror gate U45:LVS_closure: CLOSED -> OPEN
- quiver_mirror gate U45:small_cycle_control: CLOSED -> OPEN
- quiver_mirror gate U64:portal_kinetic: None -> OPEN
- quiver_mirror gate U64:portal_higgs: None -> OPEN
- quiver_mirror: 90/132 gates closed; containers not solid both ways: ['g_s']
- quiver_onehost gate U64:portal_kinetic: None -> OPEN
- quiver_onehost gate U64:portal_higgs: None -> OPEN
- quiver_onehost: 81/123 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T6 numbers   FAIL  crashed []; non-finite outputs ['U64 portals stay cold after the last reheating (C205).lam_max_contact', 'U64 portals stay cold after the last reheating (C205).lam_max_mixing'] | quiver_onehost  T6 numbers   FAIL  crashed []; non-finite outputs ['U64 portals stay cold after the last reheating (C205).lam_max_contact', 'U64 portals stay cold after the last reheating (C205).lam_max_mixing']

## SLOW track 2026-12-01 00:06
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 3 amp 2.123; swing 2 out moved 8 amp 6.136; swing 3 in moved 5 amp 0.593; swing 4 out moved 5 amp 0.893 -> still ticking
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## AUTO turn 2026-12-01 00:07
- POST quiver_mirror FAILED: m else math.exp(-(m/T - 1)))/H(T) for T in Ts); return x, 1/math.sqrt(x1)
                                                                                                                                                                        ~^~~~~~~~~~~~~~
ZeroDivisionError: float division by zero

- POST quiver_onehost FAILED: m else math.exp(-(m/T - 1)))/H(T) for T in Ts); return x, 1/math.sqrt(x1)
                                                                                                                                                                        ~^~~~~~~~~~~~~~
ZeroDivisionError: float division by zero

- quiver_mirror: 90/132 gates closed; containers not solid both ways: none
- quiver_onehost: 81/123 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed):                                                                                                                                               ~^~~~~~~~~~~~~~
ZeroDivisionError: float division by zero


## AUTO turn 2026-12-01 00:13
- quiver_mirror gate U40:nu_inverse: OPEN -> CLOSED
- quiver_mirror gate U40:nu_osc_scale: OPEN -> CLOSED
- quiver_mirror gate U45:LVS_closure: OPEN -> CLOSED
- quiver_mirror gate U45:small_cycle_control: OPEN -> CLOSED
- quiver_mirror: 94/132 gates closed; containers not solid both ways: none
- quiver_onehost: 81/123 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U39:lvs_barrier'] | quiver_onehost  T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U39:lvs_barrier']

## SLOW track 2026-12-01 00:23
- controls: 24/24 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 7 amp 2.336; swing 2 out moved 4 amp 0.860; swing 3 in moved 1 amp 0.216; swing 4 out moved 2 amp 0.425 -> still ticking
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## SLOW track 2026-12-01 00:29
- controls: 25/25 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-12-01 00:37
- quiver_mirror gate U40:nu_inverse: CLOSED -> OPEN
- quiver_mirror gate U40:nu_osc_scale: CLOSED -> OPEN
- quiver_mirror gate U45:LVS_closure: CLOSED -> OPEN
- quiver_mirror gate U45:small_cycle_control: CLOSED -> OPEN
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 01:21
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 01:26
- quiver_mirror light U36:matter_asymmetry: IN -> EDGE
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost light U36:matter_asymmetry: IN -> EDGE
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T2 wiring    FAIL  unwired dials []; loose data/strings ['T_AD_eff'] | quiver_onehost  T2 wiring    FAIL  unwired dials []; loose data/strings ['T_AD_eff']

## SLOW track 2026-12-01 01:29
- controls: 25/25 PASS
- dupes quiver_onehost: control PASS; new duplicates [('knob_cpAD', 'knob_zD')]
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-12-01 01:30
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 01:34
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-12-01 01:35
- controls: 25/25 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-12-01 01:39
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 01:44
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 01:55
- quiver_mirror: 90/133 gates closed; containers not solid both ways: none
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 02:23
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- TEETH: all PASS

## SLOW track 2026-12-01 02:27
- controls: 25/25 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## AUTO turn 2026-12-01 03:30
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- TEETH: all PASS

## AUTO turn 2026-12-01 03:46
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- TEETH: all PASS
