"""Chemistry demo pack (C447): Arrhenius kinetics + van 't Hoff equilibrium. Textbook formulas; data ILLUSTRATIVE (generated from a stated truth), not measurements.
Planted failure: activation energy Ea set 20% too high (60 vs truth 50 kJ/mol) -> the rate light fails; the fold engine should ask Ea down by ~x0.83."""
import math
R = 8.314; A_TRUE = 1.0e10; EA_TRUE = 50.0; DH, DS = -40.0e3, -80.0
def k_true(T): return A_TRUE*math.exp(-EA_TRUE*1e3/(R*T))
def gl(z, a, b): return 0.0 if abs(z) <= a else (1.0 if abs(z) <= b else 2.0)
def rate(A, Ea, T, k_obs):
    k = A*math.exp(-Ea*1e3/(R*T)); z = math.log(k/k_obs)
    return dict(k=k, ln_k_ratio=z, light_rate=gl(z, 0.1, 0.2))
def equilibrium(dH, dS, T, K_obs):
    K = math.exp(-(dH - T*dS)/(R*T)); z = math.log(K/K_obs)
    return dict(K=K, light_equilibrium=gl(z, 0.1, 0.2))
def halflife(k, t_half_lo, t_half_hi):
    th = math.log(2)/k; ok = 0.0 if t_half_lo <= th <= t_half_hi else (1.0 if t_half_lo/1.2 <= th <= t_half_hi*1.2 else 2.0)
    return dict(t_half=th, light_halflife=ok)
UNITS = [('R1', ['A', 'Ea', 'T', 'k_obs'], ['k', 'ln_k_ratio', 'light_rate'], rate),
         ('R2', ['dH', 'dS', 'T', 'K_obs'], ['K', 'light_equilibrium'], equilibrium),
         ('R3', ['k', 't_half_lo', 't_half_hi'], ['t_half', 'light_halflife'], halflife)]
def DIALS(key):
    T, Ea = key; kt = k_true(T); th = math.log(2)/kt
    return dict(A=A_TRUE, Ea=Ea, T=T, k_obs=kt, dH=DH, dS=DS, K_obs=math.exp(-(DH - T*DS)/(R*T)), t_half_lo=th/1.3, t_half_hi=th*1.3)
ROLES = {'T': 'DATA', 'k_obs': 'DATA', 'K_obs': 'DATA', 't_half_lo': 'DATA', 't_half_hi': 'DATA', 'A': 'DIAL', 'Ea': 'DIAL', 'dH': 'DIAL', 'dS': 'DIAL'}
EPOCHS = {'R1': 1.0, 'R2': 1.0, 'R3': 1.0}
SECTORS = {'R1': 'VISIBLE', 'R2': 'VACUUM', 'R3': 'VISIBLE'}
LEAD = (300.0, 60.0)
VACUA = [(280.0, 60.0), (290.0, 60.0), (310.0, 60.0), (320.0, 60.0)]
