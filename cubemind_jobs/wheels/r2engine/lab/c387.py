import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lgorb as L
import sympy as sp
x = sp.symbols('x1:6'); W = x[0]**4*x[1]+x[1]**15+x[2]**2*x[3]+x[3]**5+x[4]**10; w = (7,2,12,6,3); d = 30
s = [1, 1, -1, 1, 1]          # board sigma: y3 -> -y3 (weights index 2)
sO = 1
for v in s: sO *= v
h11n, h21n, H11, H21 = L.hodge(W, list(x), w, d)
def lg_par(st, rule):
    p = 1
    for i, e in zip(st['F'], st['mono']): p *= s[i] ** e
    if rule == 'A':
        for i in range(5):
            if i not in st['F']: p *= s[i]
    return p
out = {}
for rule in 'AB':
    for cname, c in (('c=+1', 1), ('c=sOmega', sO)):
        g11 = [lg_par(t, rule) * c for t in H11]; g21 = [lg_par(t, rule) * sO for t in H21]
        unt = [g for t, g in zip(H21, g21) if t['k'] == 0]; tw = [(t['k'], g) for t, g in zip(H21, g21) if t['k'] != 0]
        out[f'{rule},{cname}'] = dict(h11_minus=g11.count(-1), h11_plus=g11.count(1), h21_minus=g21.count(-1), h21_plus=g21.count(1),
                                      untwisted_minus=unt.count(-1), untwisted_plus=unt.count(1), twisted=[(k, g) for k, g in tw])
for k, v in out.items(): print(k, {a: b for a, b in v.items() if a != 'twisted'}, 'twisted (sector, parity):', v['twisted'])
print('twisted h21 sectors:', sorted({t['k'] for t in H21 if t['k']}), ' h11 sectors:', sorted({t['k'] for t in H11}))
json.dump(out, open('lab/C387_out.json', 'w'), indent=1)
