import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'sets5_8_d2596.py')).read().split("res['S8'] = {")[0]
G = {'__name__': 'm', '__file__': os.path.join(HERE, 'sets5_8_d2596.py')}; exec(src, G)
F = G['F']; layers, H = F['make_layers'](); MP, VOL, m3nu, vEW, YB0 = G['MP'], G['VOL'], G['m3nu'], G['vEW'], G['YB0']
def baryo(q):
    mv, T, M1 = q['m_vol'], q['T_R'], q['M1']
    if not (mv > 2*M1 and M1 > T): return T >= M1 >= 1e9 and 0.96e-2*3*M1*m3nu/(16*math.pi*vEW**2)*0.01 >= 6.1e-10
    Gv, Ga = G['widths'](mv, q['Z']); GN = mv*M1**2*(1 - 4*M1**2/mv**2)**1.5/(16*math.pi*MP**2); Br = GN/(Gv + Ga + GN)
    return (28/79)*3*M1*m3nu/(16*math.pi*vEW**2)*(3*T/(4*mv))*2*Br >= YB0
layers = [(nm, baryo) if nm.startswith('L7') else (nm, fn) for nm, fn in layers]
def at(u):
    a, z, b = u; m32 = 10**a; mv = 0.348*m32/math.sqrt(VOL); phi0 = 1.0 if mv < H else min(1.0, (H/mv)**2)
    return dict(F['model'](m32, z, phi0), m32=m32, M1=10**b, phi0=phi0, Z=z)
def passes(u): q = at(u); return all(fn(q) for _, fn in layers)
start = [15.5, 1.8, 12.25]; assert passes(start)
lo, hi = [9, 0, 8], [16, 3, 16]; edges = {}; failing = {}
for i, nm in enumerate(['log_m32', 'Z', 'log_M1']):
    for side, end in (('low', lo[i]), ('high', hi[i])):
        u = list(start); u[i] = end
        if passes(u): edges[f'{nm}_{side}'] = dict(edge=end, at_range_end=True); continue
        a, b = start[i], end
        while abs(b - a) > 1e-6:
            m = (a + b)/2; um = list(start); um[i] = m
            if passes(um): a = m
            else: b = m
        e = (a + b)/2; d = 1e-4*(1 if end > e else -1); ui = list(start); ui[i] = e - d; uo = list(start); uo[i] = e + d
        q = at(uo); which = [n for n, fn in layers if not fn(q)]
        edges[f'{nm}_{side}'] = dict(edge=e, confirmed=passes(ui) and not passes(uo), set_by=which)
json.dump(edges, open(os.path.join(HERE, '../../field_tests/results/d2596_edges.json'), 'w'), indent=1, default=float)
for k, v in edges.items(): print(k, v)
