"""Single source of truth. Every value carries its provenance; change a value here and every engine sees it."""
import math
MP = 2.435e18                     # reduced Planck mass, GeV
H_INF = math.pi*MP*math.sqrt(2.10e-9*4e-4/2)   # v6: A_s 2.10e-9 (Planck), r 4e-4 (UFE v6 sec. 5) -> 4.96e12 GeV
XI = 12*8.89274510040/(4*(2*math.pi)**3)       # alpha'^3 term: chi = 12, E(rho, 3/2) = 8.89274510040 (D2537, D2556)
C_LOOP = 1.62                     # loop term c (D2576 DIALS)
VOL_ADS = (40*C_LOOP/(27*XI))**3  # two-term AdS minimum, 1.111e4 (P engine, D2576)
G_S = 2/math.sqrt(3)              # tau at rho (v6) — FLAG: > 1 (C13)
C_K = math.sqrt(G_S/(8*math.pi))  # gravitino normalisation m3/2 = C_K W0 M_P / Vol
M_VOL_COEFF = 0.348               # m_vol = 0.348 m3/2 / sqrt(Vol) (D2577; normalisation flagged)
T_RH = 5e8                        # inflaton reheating, GeV (v6 row I12 band 3.7e8-8.9e8)
DNEFF_NEG_SPACE = 0.134           # negative-space engine (D2576 fixed point)
YB_TARGET = 8.7e-11
WINDOWS_DNEFF = (0.0092, 0.286)   # visible-engine pass window in Delta N_eff (D2589)
def gstar(T):
    return 106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75)))
