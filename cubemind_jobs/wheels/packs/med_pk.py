"""Medical-science demo pack (C447): one-compartment pharmacokinetics, C(t) = D/V exp(-CL t/V). Textbook model; every number ILLUSTRATIVE - NOT medical advice, no real drug.
Lights: peak C_max = D/V below an illustrative toxic limit; trough C(tau) above an illustrative effective level; exposure AUC = D/CL in a band.
Planted failure: clearance 8 L/h vs truth 2 L/h -> trough fails; raising the dose instead breaks the peak (a built-in conflict)."""
import math
V = 40.0; TAU = 12.0
def gl_hi(x, lim): return 0.0 if x <= lim else (1.0 if x <= 1.1*lim else 2.0)
def gl_lo(x, lim): return 0.0 if x >= lim else (1.0 if x >= lim/1.1 else 2.0)
def peak(D, Vd, C_tox): c = D/Vd; return dict(C_max=c, light_peak=gl_hi(c, C_tox))
def trough(D, Vd, CL, C_eff): c = D/Vd*math.exp(-CL*TAU/Vd); return dict(C_trough=c, light_trough=gl_lo(c, C_eff))
def exposure(D, CL, AUC_lo, AUC_hi):
    a = D/CL; ok = 0.0 if AUC_lo <= a <= AUC_hi else (1.0 if AUC_lo/1.2 <= a <= AUC_hi*1.2 else 2.0)
    return dict(AUC=a, light_exposure=ok)
UNITS = [('P1', ['D', 'Vd', 'C_tox'], ['C_max', 'light_peak'], peak),
         ('P2', ['D', 'Vd', 'CL', 'C_eff'], ['C_trough', 'light_trough'], trough),
         ('P3', ['D', 'CL', 'AUC_lo', 'AUC_hi'], ['AUC', 'light_exposure'], exposure)]
def DIALS(key):
    D, CL = key
    return dict(D=D, CL=CL, Vd=V, C_tox=10.0, C_eff=1.0, AUC_lo=40.0, AUC_hi=400.0)
ROLES = {'C_tox': 'DATA', 'C_eff': 'DATA', 'AUC_lo': 'DATA', 'AUC_hi': 'DATA', 'Vd': 'GEOMETRY', 'D': 'DIAL', 'CL': 'DIAL'}
EPOCHS = {'P1': 1.0, 'P2': 1.0, 'P3': 1.0}
SECTORS = {'P1': 'DARK', 'P2': 'VISIBLE', 'P3': 'VACUUM'}
LEAD = (300.0, 8.0)
VACUA = [(280.0, 8.0), (320.0, 8.0), (300.0, 7.5), (300.0, 8.5)]
