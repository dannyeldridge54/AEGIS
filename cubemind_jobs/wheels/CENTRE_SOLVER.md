# Centre-out solver and fourth-dial spec (C433)

Teeth: {'base': True, 'base_score': [25, 15], 'w0_thread_string': True, 'planted': True, 'split': True, 'parallel': True}. Base (lead vacuum): OUT 25, EDGE 15. Run 74 s.

## A. Centre map (exact board; NOT vacua unless a real vacuum sits there)
| g_s | W0 | p | OUT | EDGE |
|---|---|---|---|---|
| 0.1049 | 2.51 | 0.75 | 25 | 15 |
| 0.1049 | 3.15 | 0.75 | 25 | 15 |
| 0.1095 | 3.97 | 0.75 | 25 | 15 |
| 0.1095 | 5 | 0.75 | 25 | 15 |
| 0.1144 | 6.29 | 0.75 | 25 | 15 |
| 0.1144 | 7.92 | 0.75 | 25 | 15 |
| 0.1194 | 9.98 | 0.75 | 25 | 15 |
| 0.1194 | 12.6 | 0.75 | 25 | 15 |
| 0.1246 | 15.8 | 0.75 | 25 | 15 |
| 0.1246 | 19.9 | 0.75 | 25 | 15 |

## A. Real flux vacua (C429 CURVE, 51) scored on the board
| g_s | W0 | p | OUT | EDGE |
|---|---|---|---|---|
| 0.1065 | 3.79 | 0.75 | 25 | 15 |
| 0.1081 | 3.89 | 0.75 | 25 | 15 |
| 0.1083 | 3.76 | 0.75 | 25 | 15 |
| 0.1090 | 3.77 | 0.75 | 25 | 15 |
| 0.1095 | 3.98 | 0.75 | 25 | 15 |
| 0.1055 | 3.74 | 0.75 | 25 | 16 |
| 0.1055 | 3.74 | 1.0 | 25 | 16 |
| 0.1059 | 3.74 | 0.75 | 25 | 16 |
| 0.1059 | 3.74 | 1.0 | 25 | 16 |
| 0.1065 | 3.79 | 1.0 | 25 | 16 |

## B. Fourth dial: best single shifts of one shared (string) value
| dial | factor | OUT | EDGE | lights still OUT (count) |
|---|---|---|---|---|
| room_left | 5.62 | 24 | 15 | 24 |
| dN_axion | 0.0316 | 24 | 15 | 24 |
| m32 | 17.8 | 24 | 18 | 24 |
| w0_thread | 0.562 | 25 | 14 | 25 |
| hyperD7_dev | 0.316 | 25 | 14 | 25 |
| gs_m | 0.178 | 25 | 14 | 25 |
| H_INF | 1 | 25 | 15 | 25 |
| LamD_ratio | 1 | 25 | 15 | 25 |
| M_PS | 1 | 25 | 15 | 25 |
| M_s_in | 1 | 25 | 15 | 25 |

## B+C. Pareto shifts and their split (centre-reachable part vs the new dial's gear spec)
| shift | OUT | EDGE | reachable by centre? | residual = new-dial spec (ln) |
|---|---|---|---|---|
| room_left x10, dN_axion x0.0316 | 23 | 15 | False (1.00) | dN_axion -3.45, room_left +2.30 |
| room_left x10, dN_axion x0.1 | 23 | 16 | False (1.00) | dN_axion -2.30, room_left +2.30 |
| room_left x10, w0_thread x0.316 | 24 | 14 | False (1.00) | room_left +2.30, w0_thread -1.15 |
| room_left x5.62 | 24 | 15 | False (1.00) | room_left +1.73 |
| w0_thread x0.316, hyperD7_dev x0.316 | 25 | 13 | False (1.00) | w0_thread -1.15, hyperD7_dev -1.15, W0 +0.03, W0_m +0.03, mnu1_pred_eV +0.03 |
| w0_thread x0.562 | 25 | 14 | False (1.00) | w0_thread -0.58 |
