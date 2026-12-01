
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

## SLOW track 2026-12-01 03:53
- controls: 26/26 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## SLOW track 2026-12-01 04:09
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## AUTO turn 2026-12-01 04:09
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu gate U31:higgs_count: None -> CLOSED
- quiver_onehost_bu gate U31:thread_visible: None -> CLOSED
- quiver_onehost_bu gate U32:alpha_drift: None -> CLOSED
- quiver_onehost_bu gate U32:EP: None -> CLOSED
- quiver_onehost_bu gate U34:yukawa: None -> CLOSED
- quiver_onehost_bu gate U34:light_generation: None -> CLOSED
- quiver_onehost_bu gate U36:birefringence: None -> OPEN
- quiver_onehost_bu gate U36:G3_room: None -> CLOSED
- quiver_onehost_bu gate U36:W0_explicit: None -> OPEN
- quiver_onehost_bu gate U36:O3_poles: None -> OPEN
- quiver_onehost_bu gate U36:matter_asymmetry: None -> OPEN
- quiver_onehost_bu gate U36:asymmetry_tuning: None -> OPEN
- quiver_onehost_bu gate U38:soft_scale: None -> CLOSED
- quiver_onehost_bu gate U38:no_tachyon: None -> CLOSED
- quiver_onehost_bu gate U39:susy_inflation: None -> CLOSED
- quiver_onehost_bu gate U39:r_prediction: None -> OPEN
- quiver_onehost_bu gate U39:lvs_barrier: None -> OPEN
- quiver_onehost_bu gate U40:nu_inverse: None -> OPEN
- quiver_onehost_bu gate U40:nu_osc_scale: None -> OPEN
- quiver_onehost_bu gate U43:muon_g_2: None -> CLOSED
- quiver_onehost_bu gate U43:muon_mu_e_gamma: None -> CLOSED
- quiver_onehost_bu gate U43:electron_EDM: None -> CLOSED
- quiver_onehost_bu gate U43:neutron_EDM: None -> CLOSED
- quiver_onehost_bu gate U43:neutron_lifetime_bottle: None -> CLOSED
- quiver_onehost_bu gate U43:neutron_lifetime_beam: None -> OPEN
- quiver_onehost_bu gate U43:neutron_n_nbar: None -> CLOSED
- quiver_onehost_bu gate U44:inflation_H_inf_lt_M_s: None -> CLOSED
- quiver_onehost_bu gate U44:reheating_T_rh_gt_5_MeV: None -> CLOSED
- quiver_onehost_bu gate U44:PS_breaking_T_rh_lt_M_PS: None -> CLOSED
- quiver_onehost_bu gate U44:moduli_volume_modulus_decays_before_BBN: None -> CLOSED
- quiver_onehost_bu gate U44:gravitino_decays_before_BBN: None -> CLOSED
- quiver_onehost_bu gate U44:electroweak_M_PS_gt_160_GeV: None -> CLOSED
- quiver_onehost_bu gate U44:BBN_elements_Li7H: None -> OPEN
- quiver_onehost_bu gate U44:BBN_elements_Li7H_with_stellar_diffusion: None -> CLOSED
- quiver_onehost_bu gate U44:dark_energy_Omega_Lambda: None -> OPEN
- quiver_onehost_bu gate U45:LVS_closure: None -> CLOSED
- quiver_onehost_bu gate U45:small_cycle_control: None -> CLOSED
- quiver_onehost_bu gate U46:hydrogen_ionization: None -> CLOSED
- quiver_onehost_bu gate U46:21_cm_line: None -> CLOSED
- quiver_onehost_bu gate U46:alpha_drift: None -> CLOSED
- quiver_onehost_bu gate U46:m_p_m_e_drift: None -> CLOSED
- quiver_onehost_bu gate U48:dark_amount: None -> CLOSED
- quiver_onehost_bu gate U48:gravity_omega_m: None -> CLOSED
- quiver_onehost_bu gate U48:lensing_S8_DES: None -> OPEN
- quiver_onehost_bu gate U48:lensing_S8_Planck: None -> CLOSED
- quiver_onehost_bu gate U48:extra_radiation: None -> OPEN
- quiver_onehost_bu gate U48:dark_condensation: None -> CLOSED
- quiver_onehost_bu gate U48:self_interaction: None -> CLOSED
- quiver_onehost_bu gate U48:lace_photon_eps: None -> CLOSED
- quiver_onehost_bu gate U48:lace_Higgs: None -> CLOSED
- quiver_onehost_bu gate U48:lace_neutrino: None -> CLOSED
- quiver_onehost_bu gate U49:chronometers: None -> CLOSED
- quiver_onehost_bu gate U50:sound: None -> OPEN
- quiver_onehost_bu gate U58:drift: None -> OPEN
- quiver_onehost_bu gate U59:coupled: None -> OPEN
- quiver_onehost_bu gate U60:moduli_axionDR: None -> OPEN
- quiver_onehost_bu gate U60:moduli_split: None -> OPEN
- quiver_onehost_bu gate U60:moduli_last: None -> OPEN
- quiver_onehost_bu gate U61:FIRAS: None -> CLOSED
- quiver_onehost_bu gate U61:IGMF: None -> OPEN
- quiver_onehost_bu gate U62:desi_dark_energy: None -> OPEN
- quiver_onehost_bu gate U64:portal_kinetic: None -> OPEN
- quiver_onehost_bu gate U64:portal_higgs: None -> OPEN
- quiver_onehost_bu gate U63:scalar_axion: None -> OPEN
- quiver_onehost_bu gate U63:scalar_dark_energy: None -> OPEN
- quiver_onehost_bu gate U51:growth: None -> CLOSED
- quiver_onehost_bu gate U51:G_drift: None -> CLOSED
- quiver_onehost_bu gate U52:fifth_force: None -> CLOSED
- quiver_onehost_bu gate U52:moduli_BBN: None -> CLOSED
- quiver_onehost_bu gate U52:GW_speed: None -> CLOSED
- quiver_onehost_bu gate U54:0vbb: None -> CLOSED
- quiver_onehost_bu gate U54:LHC_wino: None -> CLOSED
- quiver_onehost_bu gate U54:nHz_GW: None -> CLOSED
- quiver_onehost_bu gate U56:np: None -> CLOSED
- quiver_onehost_bu gate U56:alpha_MZ: None -> OPEN
- quiver_onehost_bu gate U57:cores: None -> OPEN
- quiver_onehost_bu gate U57:cluster: None -> OPEN
- quiver_onehost_bu gate U57:plasma: None -> OPEN
- quiver_onehost_bu gate U57:cores_ions: None -> OPEN
- quiver_onehost_bu gate U53:sin2w: None -> OPEN
- quiver_onehost_bu gate U53:a2_a3_meet: None -> OPEN
- quiver_onehost_bu gate U53:hypercharge_D7: None -> OPEN
- quiver_onehost_bu gate U42:nu_CP: None -> OPEN
- quiver_onehost_bu gate U42:fcontrol: None -> OPEN
- quiver_onehost_bu gate U42:up_masses: None -> OPEN
- quiver_onehost_bu gate U42:down_masses: None -> OPEN
- quiver_onehost_bu gate U42:lepton_masses: None -> OPEN
- quiver_onehost_bu gate U42:b_tau: None -> OPEN
- quiver_onehost_bu gate U42:CKM: None -> OPEN
- quiver_onehost_bu gate U42:nu_split: None -> OPEN
- quiver_onehost_bu gate U42:PMNS: None -> OPEN
- quiver_onehost_bu gate U41:leptogenesis: None -> OPEN
- quiver_onehost_bu gate U27:hypercharge: None -> CLOSED
- quiver_onehost_bu gate U27:D7_tadpole: None -> CLOSED
- quiver_onehost_bu gate U4:alpha_s: None -> CLOSED
- quiver_onehost_bu gate U4:n_s: None -> OPEN
- quiver_onehost_bu gate U4:r: None -> CLOSED
- quiver_onehost_bu gate U4:running: None -> CLOSED
- quiver_onehost_bu gate U4:dNeff: None -> CLOSED
- quiver_onehost_bu gate U4:alpha_drift: None -> CLOSED
- quiver_onehost_bu gate U4:sum_mnu: None -> CLOSED
- quiver_onehost_bu gate U4:delta_CP: None -> CLOSED
- quiver_onehost_bu gate U4:m_bb: None -> CLOSED
- quiver_onehost_bu gate U4:Yp: None -> CLOSED
- quiver_onehost_bu gate U4:DH: None -> CLOSED
- quiver_onehost_bu gate U6:centring: None -> OPEN
- quiver_onehost_bu gate U9w:window: None -> OPEN
- quiver_onehost_bu gate U12h:higgs_tanb: None -> CLOSED
- quiver_onehost_bu gate U13:stability: None -> CLOSED
- quiver_onehost_bu gate U13w0:wino0: None -> CLOSED
- quiver_onehost_bu gate U12t:ewsb: None -> CLOSED
- quiver_onehost_bu gate U13w:wino: None -> CLOSED
- quiver_onehost_bu gate U23:gluino: None -> CLOSED
- quiver_onehost_bu gate U24:decoupling: None -> CLOSED
- quiver_onehost_bu gate U24:Neff: None -> OPEN
- quiver_onehost_bu gate U25:visible: None -> CLOSED
- quiver_onehost_bu gate U26:tadpole_room: None -> CLOSED
- quiver_onehost_bu gate U26:FW: None -> CLOSED
- quiver_onehost_bu gate U26:decoupling_assumption: None -> CLOSED
- quiver_onehost_bu gate U26:sequestering: None -> CLOSED
- quiver_onehost_bu gate U22:hidden_cosmo: None -> CLOSED
- quiver_onehost_bu gate U22:hidden_EFT: None -> CLOSED
- quiver_onehost_bu gate U19:Yp19: None -> OPEN
- quiver_onehost_bu gate U19:DH19: None -> OPEN
- quiver_onehost_bu gate U20:mp: None -> CLOSED
- quiver_onehost_bu: 75/125 gates closed; containers not solid both ways: ['knob_nuCP', 'knob_zGM']
- TEETH FAIL (verdicts held until fixed): .py')).read(), g)
                                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 707, in <module>
KeyError: 'U4 n_s, r, running'


## AUTO turn 2026-12-01 04:28
- POST quiver_mirror FAILED:  ~~~~~~~~~~~~~~~^^
  File "/home/claude/wheels/wheel_memory.py", line 247, in _ensure_v6
    self.c.execute('INSERT OR IGNORE INTO vocab VALUES (?,?,1)', (f'KIND:{k}', i))
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.OperationalError: database is locked

- POST quiver_onehost_bu FAILED: ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      CREATE TABLE IF NOT EXISTS superseded (key TEXT PRIMARY KEY, by TEXT, reason TEXT, t REAL);''')
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sqlite3.OperationalError: database is locked

- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 76/126 gates closed; containers not solid both ways: ['W0', 'knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 04:35
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 76/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## SLOW track 2026-12-01 04:48
- controls: 26/26 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 3 amp 0.159; swing 2 out moved 4 amp 0.356; swing 3 in moved 1 amp 0.087; swing 4 out moved 2 amp 0.152 -> still ticking

## AUTO turn 2026-12-01 04:53
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 05:04
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## SLOW track 2026-12-01 05:06
- controls: 27/27 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## AUTO turn 2026-12-01 05:09
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 05:14
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T8 mirror    FAIL  differ ['darkmirror.py']; not in repo [] | quiver_onehost  T8 mirror    FAIL  differ ['darkmirror.py']; not in repo [] | quiver_onehost_bu T8 mirror    FAIL  differ ['darkmirror.py']; not in repo []

## SLOW track 2026-12-01 05:17
- controls: 27/27 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled

## SLOW track 2026-12-01 05:21
- controls: 27/27 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-12-01 05:22
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 05:26
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T8 mirror    FAIL  differ ['field.py', 'live_board.py']; not in repo [] | quiver_onehost  T8 mirror    FAIL  differ ['field.py', 'live_board.py']; not in repo [] | quiver_onehost_bu T8 mirror    FAIL  differ ['field.py', 'live_board.py']; not in repo []

## SLOW track 2026-12-01 05:27
- controls: 27/27 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-12-01 05:30
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 05:36
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 05:40
- quiver_mirror: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost: 81/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 77/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 06:02
- quiver_mirror gate U38:soft_scale: CLOSED -> OPEN
- quiver_mirror light U38:soft_scale: IN -> OUT
- quiver_mirror gate U39:lvs_barrier: OPEN -> CLOSED
- quiver_mirror light U39:lvs_barrier: EDGE -> IN
- quiver_mirror light U40:nu_inverse: IN -> EDGE
- quiver_mirror light U40:nu_osc_scale: IN -> OUT
- quiver_mirror light U45:LVS_closure: IN -> EDGE
- quiver_mirror light U60:moduli_last: IN -> OUT
- quiver_mirror gate U4:alpha_s: CLOSED -> OPEN
- quiver_mirror light U4:alpha_s: IN -> OUT
- quiver_mirror gate U4:n_s: CLOSED -> OPEN
- quiver_mirror light U4:n_s: IN -> OUT
- quiver_mirror gate U4:r: CLOSED -> OPEN
- quiver_mirror light U4:r: IN -> OUT
- quiver_mirror gate U4:running: CLOSED -> OPEN
- quiver_mirror light U4:running: IN -> OUT
- quiver_mirror gate U4:dNeff: CLOSED -> OPEN
- quiver_mirror light U4:dNeff: IN -> OUT
- quiver_mirror gate U4:alpha_drift: CLOSED -> OPEN
- quiver_mirror light U4:alpha_drift: IN -> OUT
- quiver_mirror gate U4:sum_mnu: CLOSED -> OPEN
- quiver_mirror light U4:sum_mnu: IN -> OUT
- quiver_mirror gate U4:delta_CP: CLOSED -> OPEN
- quiver_mirror light U4:delta_CP: IN -> OUT
- quiver_mirror gate U4:m_bb: CLOSED -> OPEN
- quiver_mirror light U4:m_bb: IN -> OUT
- quiver_mirror gate U4:Yp: CLOSED -> OPEN
- quiver_mirror light U4:Yp: IN -> OUT
- quiver_mirror gate U4:DH: CLOSED -> OPEN
- quiver_mirror light U4:DH: IN -> OUT
- quiver_mirror gate U12h:higgs_tanb: CLOSED -> OPEN
- quiver_mirror light U12h:higgs_tanb: IN -> OUT
- quiver_mirror gate U13:stability: CLOSED -> OPEN
- quiver_mirror light U13:stability: IN -> OUT
- quiver_mirror light U22:hidden_EFT: EDGE -> OUT
- quiver_mirror: 77/134 gates closed; containers not solid both ways: none
- quiver_onehost gate U38:soft_scale: CLOSED -> OPEN
- quiver_onehost gate U39:susy_inflation: CLOSED -> OPEN
- quiver_onehost gate U39:r_prediction: CLOSED -> OPEN
- quiver_onehost gate U43:muon_mu_e_gamma: CLOSED -> OPEN
- quiver_onehost gate U43:electron_EDM: CLOSED -> OPEN
- quiver_onehost gate U43:neutron_EDM: CLOSED -> OPEN
- quiver_onehost gate U48:self_interaction: CLOSED -> OPEN
- quiver_onehost gate U53:a2_a3_meet: CLOSED -> OPEN
- quiver_onehost light U53:a2_a3_meet: IN -> EDGE
- quiver_onehost gate U12h:higgs_tanb: CLOSED -> OPEN
- quiver_onehost gate U13:stability: CLOSED -> OPEN
- quiver_onehost gate U13w0:wino0: CLOSED -> OPEN
- quiver_onehost gate U12t:ewsb: CLOSED -> OPEN
- quiver_onehost gate U13w:wino: CLOSED -> OPEN
- quiver_onehost light U22:hidden_EFT: EDGE -> OUT
- quiver_onehost: 68/125 gates closed; containers not solid both ways: ['knob_MN3']
- quiver_onehost_bu gate U43:muon_mu_e_gamma: CLOSED -> OPEN
- quiver_onehost_bu gate U43:electron_EDM: CLOSED -> OPEN
- quiver_onehost_bu gate U43:neutron_EDM: CLOSED -> OPEN
- quiver_onehost_bu gate U48:lensing_S8_Planck: CLOSED -> OPEN
- quiver_onehost_bu gate U48:dark_condensation: CLOSED -> OPEN
- quiver_onehost_bu gate U48:self_interaction: CLOSED -> OPEN
- quiver_onehost_bu gate U54:LHC_wino: CLOSED -> OPEN
- quiver_onehost_bu light U53:a2_a3_meet: EDGE -> OUT
- quiver_onehost_bu gate U12h:higgs_tanb: CLOSED -> OPEN
- quiver_onehost_bu gate U13w0:wino0: CLOSED -> OPEN
- quiver_onehost_bu gate U12t:ewsb: CLOSED -> OPEN
- quiver_onehost_bu gate U13w:wino: CLOSED -> OPEN
- quiver_onehost_bu gate U22:hidden_EFT: CLOSED -> OPEN
- quiver_onehost_bu light U22:hidden_EFT: IN -> EDGE
- quiver_onehost_bu: 65/126 gates closed; containers not solid both ways: ['knob_nuCP']
- knots.py quiver_mirror FAILED: n run
    res = {a: float(b) for a, b in _fn(**kw).items()}
                                   ~~~^^^^^^
  File "<string>", line 199, in u9win
NameError: name 'w0' is not defined. Did you mean: 'W0'?

- knots.py quiver_onehost FAILED: n run
    res = {a: float(b) for a, b in _fn(**kw).items()}
                                   ~~~^^^^^^
  File "<string>", line 199, in u9win
NameError: name 'w0' is not defined. Did you mean: 'W0'?

- knots.py quiver_onehost_bu FAILED: n run
    res = {a: float(b) for a, b in _fn(**kw).items()}
                                   ~~~^^^^^^
  File "<string>", line 199, in u9win
NameError: name 'w0' is not defined. Did you mean: 'W0'?

- TEETH FAIL (verdicts held until fixed): quiver_mirror   T1 controls  FAIL  27/28 PASS ['c_u6'] | quiver_mirror   T2 wiring    FAIL  unwired dials []; loose data/strings ['fibre_ns_benchmark', 'fibre_Ne_benchmark'] | quiver_mirror   T6 numbers   FAIL  crashed []; non-finite outputs ['U12h tan beta from the Higgs mass.tanb_Higgs', 'U12h tan beta from the Higgs mass.mu_needed'] | quiver_mirror   T8 mirror    FAIL  differ ['u6hold_build.py', 'data_registry.json']; not in repo [] | quiver_onehost  T1 controls  FAIL  27/28 PASS ['c_u6'] | quiver_onehost  T2 wiring    FAIL  unwired dials []; loose data/strings ['fibre_ns_benchmark', 'fibre_Ne_benchmark']

## SLOW track 2026-12-01 06:47
- controls: 27/27 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control FAIL; new duplicates none
- C157 SN swap: Pantheon+ w0 -0.949 (1.1 sigma from -1, dchi2 3.9); DES-Dovekie w0 -0.926 (1.6 sigma, dchi2 4.4) -> SN-ROBUST

## AUTO turn 2026-12-01 06:53
- quiver_mirror: 77/134 gates closed; containers not solid both ways: ['knob_MN3']
- quiver_onehost gate U38:soft_scale: OPEN -> CLOSED
- quiver_onehost gate U39:susy_inflation: OPEN -> CLOSED
- quiver_onehost gate U39:r_prediction: OPEN -> CLOSED
- quiver_onehost gate U43:muon_mu_e_gamma: OPEN -> CLOSED
- quiver_onehost gate U43:electron_EDM: OPEN -> CLOSED
- quiver_onehost gate U43:neutron_EDM: OPEN -> CLOSED
- quiver_onehost gate U48:self_interaction: OPEN -> CLOSED
- quiver_onehost gate U12h:higgs_tanb: OPEN -> CLOSED
- quiver_onehost gate U13:stability: OPEN -> CLOSED
- quiver_onehost gate U13w0:wino0: OPEN -> CLOSED
- quiver_onehost gate U12t:ewsb: OPEN -> CLOSED
- quiver_onehost gate U13w:wino: OPEN -> CLOSED
- quiver_onehost: 80/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 65/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_onehost_bu T2 wiring    FAIL  unwired dials []; loose data/strings ['infl_Nstar_converged']

## AUTO turn 2026-12-01 06:59
- quiver_mirror: 77/134 gates closed; containers not solid both ways: none
- quiver_onehost gate U38:soft_scale: CLOSED -> OPEN
- quiver_onehost gate U39:susy_inflation: CLOSED -> OPEN
- quiver_onehost gate U39:r_prediction: CLOSED -> OPEN
- quiver_onehost gate U43:muon_mu_e_gamma: CLOSED -> OPEN
- quiver_onehost gate U43:electron_EDM: CLOSED -> OPEN
- quiver_onehost gate U43:neutron_EDM: CLOSED -> OPEN
- quiver_onehost gate U48:self_interaction: CLOSED -> OPEN
- quiver_onehost gate U12h:higgs_tanb: CLOSED -> OPEN
- quiver_onehost gate U13:stability: CLOSED -> OPEN
- quiver_onehost gate U13w0:wino0: CLOSED -> OPEN
- quiver_onehost gate U12t:ewsb: CLOSED -> OPEN
- quiver_onehost gate U13w:wino: CLOSED -> OPEN
- quiver_onehost: 68/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 65/126 gates closed; containers not solid both ways: ['knob_nuCP', 'dark_mismatch']
- TEETH: all PASS

## AUTO turn 2026-12-01 07:07
- quiver_mirror: 77/134 gates closed; containers not solid both ways: none
- quiver_onehost gate U4:n_s: CLOSED -> OPEN
- quiver_onehost gate U4:running: CLOSED -> OPEN
- quiver_onehost: 66/125 gates closed; containers not solid both ways: ['dark_mismatch']
- quiver_onehost_bu: 65/126 gates closed; containers not solid both ways: ['knob_nuCP', 'dark_mismatch']
- TEETH: all PASS

## AUTO turn 2026-12-01 07:14
- quiver_mirror gate U40:nu_inverse: OPEN -> CLOSED
- quiver_mirror gate U45:LVS_closure: OPEN -> CLOSED
- quiver_mirror gate U45:small_cycle_control: OPEN -> CLOSED
- quiver_mirror gate U4:n_s: OPEN -> CLOSED
- quiver_mirror: 92/134 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost gate U39:susy_inflation: OPEN -> CLOSED
- quiver_onehost gate U43:muon_mu_e_gamma: OPEN -> CLOSED
- quiver_onehost gate U43:electron_EDM: OPEN -> CLOSED
- quiver_onehost gate U43:neutron_EDM: OPEN -> CLOSED
- quiver_onehost gate U48:self_interaction: OPEN -> CLOSED
- quiver_onehost gate U12h:higgs_tanb: OPEN -> CLOSED
- quiver_onehost gate U13w0:wino0: OPEN -> CLOSED
- quiver_onehost gate U12t:ewsb: OPEN -> CLOSED
- quiver_onehost gate U13w:wino: OPEN -> CLOSED
- quiver_onehost: 75/125 gates closed; containers not solid both ways: none
- quiver_onehost_bu light U53:a2_a3_meet: OUT -> EDGE
- quiver_onehost_bu: 65/126 gates closed; containers not solid both ways: ['knob_nuCP', 'dark_mismatch']
- TEETH: all PASS

## AUTO turn 2026-12-01 07:21
- quiver_mirror: 92/133 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost gate U38:soft_scale: OPEN -> CLOSED
- quiver_onehost gate U39:r_prediction: OPEN -> CLOSED
- quiver_onehost gate U53:a2_a3_meet: OPEN -> CLOSED
- quiver_onehost gate U4:n_s: OPEN -> CLOSED
- quiver_onehost gate U4:running: OPEN -> CLOSED
- quiver_onehost gate U13:stability: OPEN -> CLOSED
- quiver_onehost: 81/125 gates closed; containers not solid both ways: ['p', 'dark_mismatch', 'W0']
- quiver_onehost_bu gate U43:muon_mu_e_gamma: OPEN -> CLOSED
- quiver_onehost_bu gate U43:electron_EDM: OPEN -> CLOSED
- quiver_onehost_bu gate U43:neutron_EDM: OPEN -> CLOSED
- quiver_onehost_bu gate U48:lensing_S8_Planck: OPEN -> CLOSED
- quiver_onehost_bu gate U48:dark_condensation: OPEN -> CLOSED
- quiver_onehost_bu gate U48:self_interaction: OPEN -> CLOSED
- quiver_onehost_bu gate U54:LHC_wino: OPEN -> CLOSED
- quiver_onehost_bu gate U12h:higgs_tanb: OPEN -> CLOSED
- quiver_onehost_bu gate U13w0:wino0: OPEN -> CLOSED
- quiver_onehost_bu gate U12t:ewsb: OPEN -> CLOSED
- quiver_onehost_bu gate U13w:wino: OPEN -> CLOSED
- quiver_onehost_bu: 76/126 gates closed; containers not solid both ways: ['knob_nuCP', 'dark_mismatch', 'p']
- quiver_onehost_lbu gate U31:higgs_count: None -> CLOSED
- quiver_onehost_lbu gate U31:thread_visible: None -> CLOSED
- quiver_onehost_lbu gate U32:alpha_drift: None -> CLOSED
- quiver_onehost_lbu gate U32:EP: None -> CLOSED
- quiver_onehost_lbu gate U34:yukawa: None -> CLOSED
- quiver_onehost_lbu gate U34:light_generation: None -> CLOSED
- quiver_onehost_lbu gate U36:birefringence: None -> OPEN
- quiver_onehost_lbu gate U36:G3_room: None -> CLOSED
- quiver_onehost_lbu gate U36:W0_explicit: None -> OPEN
- quiver_onehost_lbu gate U36:O3_poles: None -> OPEN
- quiver_onehost_lbu gate U36:matter_asymmetry: None -> OPEN
- quiver_onehost_lbu gate U36:asymmetry_tuning: None -> OPEN
- quiver_onehost_lbu gate U38:soft_scale: None -> CLOSED
- quiver_onehost_lbu gate U38:no_tachyon: None -> CLOSED
- quiver_onehost_lbu gate U39:susy_inflation: None -> CLOSED
- quiver_onehost_lbu gate U39:r_prediction: None -> CLOSED
- quiver_onehost_lbu gate U39:lvs_barrier: None -> OPEN
- quiver_onehost_lbu gate U40:nu_inverse: None -> OPEN
- quiver_onehost_lbu gate U40:nu_osc_scale: None -> OPEN
- quiver_onehost_lbu gate U43:muon_g_2: None -> CLOSED
- quiver_onehost_lbu gate U43:muon_mu_e_gamma: None -> CLOSED
- quiver_onehost_lbu gate U43:electron_EDM: None -> CLOSED
- quiver_onehost_lbu gate U43:neutron_EDM: None -> CLOSED
- quiver_onehost_lbu gate U43:neutron_lifetime_bottle: None -> CLOSED
- quiver_onehost_lbu gate U43:neutron_lifetime_beam: None -> OPEN
- quiver_onehost_lbu gate U43:neutron_n_nbar: None -> CLOSED
- quiver_onehost_lbu gate U44:inflation_H_inf_lt_M_s: None -> CLOSED
- quiver_onehost_lbu gate U44:reheating_T_rh_gt_5_MeV: None -> CLOSED
- quiver_onehost_lbu gate U44:PS_breaking_T_rh_lt_M_PS: None -> CLOSED
- quiver_onehost_lbu gate U44:moduli_volume_modulus_decays_before_BBN: None -> CLOSED
- quiver_onehost_lbu gate U44:gravitino_decays_before_BBN: None -> CLOSED
- quiver_onehost_lbu gate U44:electroweak_M_PS_gt_160_GeV: None -> CLOSED
- quiver_onehost_lbu gate U44:BBN_elements_Li7H: None -> OPEN
- quiver_onehost_lbu gate U44:BBN_elements_Li7H_with_stellar_diffusion: None -> CLOSED
- quiver_onehost_lbu gate U44:dark_energy_Omega_Lambda: None -> OPEN
- quiver_onehost_lbu gate U45:LVS_closure: None -> CLOSED
- quiver_onehost_lbu gate U45:small_cycle_control: None -> CLOSED
- quiver_onehost_lbu gate U46:hydrogen_ionization: None -> CLOSED
- quiver_onehost_lbu gate U46:21_cm_line: None -> CLOSED
- quiver_onehost_lbu gate U46:alpha_drift: None -> CLOSED
- quiver_onehost_lbu gate U46:m_p_m_e_drift: None -> CLOSED
- quiver_onehost_lbu gate U48:dark_amount: None -> CLOSED
- quiver_onehost_lbu gate U48:gravity_omega_m: None -> CLOSED
- quiver_onehost_lbu gate U48:lensing_S8_DES: None -> OPEN
- quiver_onehost_lbu gate U48:lensing_S8_Planck: None -> CLOSED
- quiver_onehost_lbu gate U48:extra_radiation: None -> OPEN
- quiver_onehost_lbu gate U48:dark_condensation: None -> CLOSED
- quiver_onehost_lbu gate U48:self_interaction: None -> CLOSED
- quiver_onehost_lbu gate U48:lace_photon_eps: None -> CLOSED
- quiver_onehost_lbu gate U48:lace_Higgs: None -> CLOSED
- quiver_onehost_lbu gate U48:lace_neutrino: None -> CLOSED
- quiver_onehost_lbu gate U49:chronometers: None -> CLOSED
- quiver_onehost_lbu gate U50:sound: None -> OPEN
- quiver_onehost_lbu gate U58:drift: None -> OPEN
- quiver_onehost_lbu gate U59:coupled: None -> OPEN
- quiver_onehost_lbu gate U60:moduli_axionDR: None -> OPEN
- quiver_onehost_lbu gate U60:moduli_split: None -> OPEN
- quiver_onehost_lbu gate U60:moduli_last: None -> OPEN
- quiver_onehost_lbu gate U61:FIRAS: None -> CLOSED
- quiver_onehost_lbu gate U61:IGMF: None -> OPEN
- quiver_onehost_lbu gate U62:desi_dark_energy: None -> OPEN
- quiver_onehost_lbu gate U64:portal_kinetic: None -> OPEN
- quiver_onehost_lbu gate U64:portal_higgs: None -> OPEN
- quiver_onehost_lbu gate U63:scalar_axion: None -> OPEN
- quiver_onehost_lbu gate U63:scalar_dark_energy: None -> OPEN
- quiver_onehost_lbu gate U51:growth: None -> CLOSED
- quiver_onehost_lbu gate U51:G_drift: None -> CLOSED
- quiver_onehost_lbu gate U52:fifth_force: None -> CLOSED
- quiver_onehost_lbu gate U52:moduli_BBN: None -> CLOSED
- quiver_onehost_lbu gate U52:GW_speed: None -> CLOSED
- quiver_onehost_lbu gate U54:0vbb: None -> CLOSED
- quiver_onehost_lbu gate U54:LHC_wino: None -> CLOSED
- quiver_onehost_lbu gate U54:nHz_GW: None -> CLOSED
- quiver_onehost_lbu gate U56:np: None -> CLOSED
- quiver_onehost_lbu gate U56:alpha_MZ: None -> OPEN
- quiver_onehost_lbu gate U57:cores: None -> OPEN
- quiver_onehost_lbu gate U57:cluster: None -> OPEN
- quiver_onehost_lbu gate U57:plasma: None -> OPEN
- quiver_onehost_lbu gate U57:cores_ions: None -> OPEN
- quiver_onehost_lbu gate U53:sin2w: None -> OPEN
- quiver_onehost_lbu gate U53:a2_a3_meet: None -> CLOSED
- quiver_onehost_lbu gate U53:hypercharge_D7: None -> OPEN
- quiver_onehost_lbu gate U42:nu_CP: None -> OPEN
- quiver_onehost_lbu gate U42:fcontrol: None -> OPEN
- quiver_onehost_lbu gate U42:up_masses: None -> OPEN
- quiver_onehost_lbu gate U42:down_masses: None -> OPEN
- quiver_onehost_lbu gate U42:lepton_masses: None -> OPEN
- quiver_onehost_lbu gate U42:b_tau: None -> OPEN
- quiver_onehost_lbu gate U42:CKM: None -> OPEN
- quiver_onehost_lbu gate U42:nu_split: None -> OPEN
- quiver_onehost_lbu gate U42:PMNS: None -> OPEN
- quiver_onehost_lbu gate U41:leptogenesis: None -> OPEN
- quiver_onehost_lbu gate U27:hypercharge: None -> CLOSED
- quiver_onehost_lbu gate U27:D7_tadpole: None -> CLOSED
- quiver_onehost_lbu gate U4:alpha_s: None -> CLOSED
- quiver_onehost_lbu gate U4:n_s: None -> CLOSED
- quiver_onehost_lbu gate U4:r: None -> CLOSED
- quiver_onehost_lbu gate U4:running: None -> CLOSED
- quiver_onehost_lbu gate U4:dNeff: None -> CLOSED
- quiver_onehost_lbu gate U4:alpha_drift: None -> CLOSED
- quiver_onehost_lbu gate U4:sum_mnu: None -> CLOSED
- quiver_onehost_lbu gate U4:delta_CP: None -> CLOSED
- quiver_onehost_lbu gate U4:m_bb: None -> CLOSED
- quiver_onehost_lbu gate U4:Yp: None -> CLOSED
- quiver_onehost_lbu gate U4:DH: None -> CLOSED
- quiver_onehost_lbu gate U4:cobe: None -> CLOSED
- quiver_onehost_lbu gate U6:centring: None -> OPEN
- quiver_onehost_lbu gate U9w:window: None -> CLOSED
- quiver_onehost_lbu gate U12h:higgs_tanb: None -> CLOSED
- quiver_onehost_lbu gate U13:stability: None -> CLOSED
- quiver_onehost_lbu gate U13w0:wino0: None -> CLOSED
- quiver_onehost_lbu gate U12t:ewsb: None -> CLOSED
- quiver_onehost_lbu gate U13w:wino: None -> CLOSED
- quiver_onehost_lbu gate U23:gluino: None -> CLOSED
- quiver_onehost_lbu gate U24:decoupling: None -> CLOSED
- quiver_onehost_lbu gate U24:Neff: None -> CLOSED
- quiver_onehost_lbu gate U25:visible: None -> CLOSED
- quiver_onehost_lbu gate U26:tadpole_room: None -> CLOSED
- quiver_onehost_lbu gate U26:FW: None -> CLOSED
- quiver_onehost_lbu gate U26:decoupling_assumption: None -> CLOSED
- quiver_onehost_lbu gate U26:sequestering: None -> CLOSED
- quiver_onehost_lbu gate U22:hidden_cosmo: None -> CLOSED
- quiver_onehost_lbu gate U22:hidden_EFT: None -> OPEN
- quiver_onehost_lbu gate U19:Yp19: None -> CLOSED
- quiver_onehost_lbu gate U19:DH19: None -> CLOSED
- quiver_onehost_lbu gate U20:mp: None -> CLOSED
- quiver_onehost_lbu: 82/126 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_onehost  T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U57:cores_ions'] | quiver_onehost_bu T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U57:cores_ions'] | quiver_onehost_lbu T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U57:cores_ions']

## SLOW track 2026-12-01 07:32
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control FAIL; new duplicates none
- metronome quiver_mirror: swing 1 in moved 6 amp 0.439 -> still ticking
- metronome quiver_onehost: swing 1 in moved 5 amp 6.896; swing 2 out moved 6 amp 6.896; swing 3 in moved 2 amp 0.893; swing 4 out moved 5 amp 3.661 -> still ticking

## AUTO turn 2026-12-01 07:49
- quiver_mirror: 92/133 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 76/125 gates closed; containers not solid both ways: ['knob_nuCP', 'knob_tauY']
- quiver_onehost_lbu: 82/125 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## SLOW track 2026-12-01 08:08
- controls: 29/29 PASS
- STAGE dupes FAILED: python dupes.py ::                                                         ~~~^^^
  File "/home/claude/wheels/dupes.py", line 25, in run
    off = moves(dict(BG), D)
  File "/home/claude/wheels/dupes.py", line 19, in moves
    for x in pulses(k, cen[k], B[k]):
                               ~^^^
KeyError: 'knob_EWSB'

- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- STAGE metronome FAILED: nice -n 19 python metronome.py quiver_mirror :: ^^^^
  File "/home/claude/wheels/lungs.py", line 66, in centre_of
    if prev.get(k): w = prev[k]['window']; B = boxes(cand)[k]; return mid(is_lin(k, B), w[0], w[1]) if not (not is_lin(k, B) and w[0] <= 0) else w[1]
                                               ~~~~~~~~~~~^^^
KeyError: 'knob_cpAD'

- STAGE metronome FAILED: nice -n 19 python metronome.py quiver_onehost :: ^^^^
  File "/home/claude/wheels/lungs.py", line 66, in centre_of
    if prev.get(k): w = prev[k]['window']; B = boxes(cand)[k]; return mid(is_lin(k, B), w[0], w[1]) if not (not is_lin(k, B) and w[0] <= 0) else w[1]
                                               ~~~~~~~~~~~^^^
KeyError: 'knob_EWSB'

- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.028 -> settled

## AUTO turn 2026-12-01 08:11
- quiver_mirror: 91/133 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 76/125 gates closed; containers not solid both ways: ['knob_nuCP', 'dark_mismatch']
- quiver_onehost_lbu: 82/125 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 08:19
- quiver_mirror: 91/133 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 81/124 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 76/125 gates closed; containers not solid both ways: ['knob_nuCP', 'dark_mismatch']
- quiver_onehost_lbu: 82/125 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U66:EW_precision', 'U70:stellar_axion', 'U73:superradiance', 'U74:katrin'] | quiver_onehost  T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U66:EW_precision', 'U70:stellar_axion', 'U73:superradiance', 'U74:katrin'] | quiver_onehost_bu T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U66:EW_precision', 'U70:stellar_axion', 'U73:superradiance', 'U74:katrin'] | quiver_onehost_lbu T5 gates     FAIL  closed but should not be []; gate cards out of step with lenses ['U66:EW_precision', 'U70:stellar_axion', 'U73:superradiance', 'U74:katrin']

## SLOW track 2026-12-01 08:21
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.000 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled
- C157 SN swap: Pantheon+ w0 -0.949 (1.1 sigma from -1, dchi2 3.9); DES-Dovekie w0 -0.926 (1.6 sigma, dchi2 4.4) -> SN-ROBUST

## AUTO turn 2026-12-01 08:25
- quiver_mirror gate U67:bsgamma: None -> CLOSED
- quiver_mirror gate U75:higgs_couplings: None -> CLOSED
- quiver_mirror: 97/139 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost gate U67:bsgamma: None -> CLOSED
- quiver_onehost gate U75:higgs_couplings: None -> CLOSED
- quiver_onehost: 87/130 gates closed; containers not solid both ways: none
- quiver_onehost_bu gate U67:bsgamma: None -> CLOSED
- quiver_onehost_bu gate U75:higgs_couplings: None -> CLOSED
- quiver_onehost_bu: 82/131 gates closed; containers not solid both ways: ['knob_nuCP']
- quiver_onehost_lbu gate U67:bsgamma: None -> CLOSED
- quiver_onehost_lbu gate U75:higgs_couplings: None -> CLOSED
- quiver_onehost_lbu: 88/131 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T8 mirror    FAIL  differ ['wheel_config.json', 'data_registry.json']; not in repo [] | quiver_onehost  T8 mirror    FAIL  differ ['wheel_config.json', 'data_registry.json']; not in repo [] | quiver_onehost_bu T8 mirror    FAIL  differ ['wheel_config.json', 'data_registry.json']; not in repo []

## AUTO turn 2026-12-01 08:30
- quiver_mirror: 98/140 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 88/131 gates closed; containers not solid both ways: none
- quiver_onehost_bu gate U68:direct_detection: CLOSED -> OPEN
- quiver_onehost_bu: 82/132 gates closed; containers not solid both ways: ['knob_nuCP']
- quiver_onehost_lbu: 89/132 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T8 mirror    FAIL  differ ['controls.py']; not in repo [] | quiver_onehost  T8 mirror    FAIL  differ ['controls.py']; not in repo [] | quiver_onehost_bu T8 mirror    FAIL  differ ['controls.py']; not in repo [] | quiver_onehost_lbu T8 mirror    FAIL  differ ['controls.py']; not in repo []

## AUTO turn 2026-12-01 08:34
- quiver_mirror: 100/143 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 84/135 gates closed; containers not solid both ways: ['knob_nuCP']
- quiver_onehost_lbu: 91/135 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## SLOW track 2026-12-01 08:36
- controls: 31/31 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none
- metronome quiver_mirror: swing 1 in moved 0 amp 0.007 -> settled
- metronome quiver_onehost: swing 1 in moved 0 amp 0.000 -> settled
- C157 SN swap: Pantheon+ w0 -0.949 (1.1 sigma from -1, dchi2 3.9); DES-Dovekie w0 -0.926 (1.6 sigma, dchi2 4.4) -> SN-ROBUST

## AUTO turn 2026-12-01 08:40
- quiver_mirror: 100/143 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 84/135 gates closed; containers not solid both ways: ['knob_nuCP']
- quiver_onehost_lbu: 91/135 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH FAIL (verdicts held until fixed): quiver_mirror   T8 mirror    FAIL  differ ['inventory.py']; not in repo [] | quiver_onehost  T8 mirror    FAIL  differ ['inventory.py']; not in repo [] | quiver_onehost_bu T8 mirror    FAIL  differ ['inventory.py']; not in repo [] | quiver_onehost_lbu T8 mirror    FAIL  differ ['inventory.py']; not in repo []

## SLOW track 2026-12-01 08:42
- controls: 37/37 PASS
- dupes quiver_onehost: control PASS; new duplicates none
- dupes quiver_mirror: control PASS; new duplicates none

## AUTO turn 2026-12-01 08:43
- quiver_mirror: 100/143 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 84/135 gates closed; containers not solid both ways: ['knob_nuCP']
- quiver_onehost_lbu: 91/135 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS

## AUTO turn 2026-12-01 08:58
- quiver_mirror: 100/143 gates closed; containers not solid both ways: ['p', 'dark_mismatch']
- quiver_onehost: 90/134 gates closed; containers not solid both ways: none
- quiver_onehost_bu: 84/135 gates closed; containers not solid both ways: ['knob_nuCP']
- quiver_onehost_lbu: 91/135 gates closed; containers not solid both ways: ['knob_nuCP']
- TEETH: all PASS
