"""D2562 (PREREG_D2562_REVERSE)."""
import json, math
import numpy as np
MP = 2.435e18; X = 0.722; GEV2CM = 1.1676e-17
def gstar(T, mw, m32):
    g = 10.75 if T < 0.1 else (75.0 if T < 200 else 106.75)
    if T >= 200:
        if mw < T: g += 28
        if m32 < T: g += 94
    return g
def TR(G, T0=1e3):
    T = T0
    for _ in range(30): T = (90/(math.pi**2*gstar(T, mw_g[0], m32_g[0])))**0.25*math.sqrt(G*MP)
    return T
mw_g, m32_g = [0], [0]
def Yann(T, mw):
    sv = 3e-24/GEV2CM*(2700/mw)**2; g = gstar(T, mw, 1e99); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; return H/(sv*s)
rows = []; ok = []
for mT in np.logspace(5, 13, 33):
    for m32 in np.logspace(4, 9, 26):
        mw = m32/360; mw_g[0], m32_g[0] = mw, m32
        gaug = mT > 2*mw; grav = mT > 2*m32
        unit = mT**3/(128*math.pi*MP**2)
        Gvis = unit*(12*4/3*X*X*(2 if gaug else 1) + 2*4/3) ; Gax = mT**3/(16*math.pi*3*MP**2); Ggr = 0.01*(Gvis + Gax) if grav else 0.0
        G = Gvis + Gax + Ggr; T = TR(G)
        ratio = (12*X*X*(2 if gaug else 1) + 2)/1.0
        dN = (43/7)*(10.75/gstar(T, mw, m32))**(1/3)/ratio
        Om_th = 0.12*(mw/2700)**2
        if T > mw/25: Om = Om_th
        else: Om = 2.74e8*mw*min(Yann(T, mw), 0.75*T/mT*(Gvis/G) if gaug else 1e-30)
        if grav:
            Gg = 193/(384*math.pi)*m32**3/MP**2; Td = (90/(math.pi**2*10.75))**0.25*math.sqrt(Gg*MP)
            Y32 = 2*0.01*0.75*T/mT
            if Td < mw/25: Om = max(Om, 2.74e8*mw*min(Yann(Td, mw), Y32))
        e1, e2, e3 = Om <= 0.12, T > 5e-3, 0.04 <= dN <= 0.29
        r = dict(m_T=mT, m32=m32, m_wino=mw, T_R=T, dNeff=dN, Omega_wino=Om, E1=e1, E2=e2, E3=e3)
        rows.append(r)
        if e1 and e2 and e3: ok.append(r)
fails = {k: sum(1 for r in rows if not r[k]) for k in ('E1', 'E2', 'E3')}
out = dict(n=len(rows), n_ok=len(ok), fails=fails, region=ok, verdict='REGION-FOUND' if ok else 'NONE')
if ok:
    out['region_summary'] = dict(m_T=(min(r['m_T'] for r in ok), max(r['m_T'] for r in ok)), m32=(min(r['m32'] for r in ok), max(r['m32'] for r in ok)),
                                 m_wino_TeV=(min(r['m_wino'] for r in ok)/1e3, max(r['m_wino'] for r in ok)/1e3), dNeff=(min(r['dNeff'] for r in ok), max(r['dNeff'] for r in ok)),
                                 contains_record_wino=any(0.5e3 < r['m_wino'] < 0.9e3 for r in ok))
json.dump(out, open('field_tests/results/d2562_reverse.json', 'w'), indent=1, default=float)
print(out['verdict'], 'ok', len(ok), 'of', len(rows), 'fails', fails); print(out.get('region_summary'))
for r in ok[:12]: print({k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in r.items() if k[0] != 'E'})
