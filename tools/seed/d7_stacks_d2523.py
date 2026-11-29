"""D2523 (target |I_ab| = 4): magnetised D7 stack search (PREREG_D2522)."""
import itertools, json
from fractions import Fraction as F
M = [m for m in range(-2, 3) if m]; FL = range(-9, 10)
def susy_t(m1, m2, f1, f2):
    if f1 == 0 and f2 == 0: return 'any'
    if f1 == 0 or f2 == 0: return None
    t = -F(f2, m2)/F(f1, m1)            # (f1/m1)/t1 = -(f2/m2)/t2  ->  t = t2/t1 = -(f2/m2)/(f1/m1)
    return t if t > 0 else None
cands = []
for m1, m2, f1, f2 in itertools.product(M, M, FL, FL):
    t = susy_t(m1, m2, f1, f2)
    if t is None: continue
    cands.append(dict(m=(m1, m2), f=(f1, f2), t=t, S=-f1*f2))
A = [c for c in cands if c['S'] == 9]; H = [c for c in cands if c['S'] == 1]
def I(a, b): return (a['f'][0]*b['m'][0] - b['f'][0]*a['m'][0])*(a['f'][1]*b['m'][1] - b['f'][1]*a['m'][1])
sols = []
for a in A:
    for h in H:
        if a['t'] != 'any' and h['t'] != 'any' and a['t'] != h['t']: continue
        t = a['t'] if a['t'] != 'any' else h['t']
        for b in cands:
            if b['t'] != 'any' and t != 'any' and b['t'] != t: continue
            if abs(I(a, b)) != 4: continue
            bp = dict(b, m=(-b['m'][0], -b['m'][1]))
            tad = 3*a['m'][0]*a['m'][1] + 2*b['m'][0]*b['m'][1] + 4*h['m'][0]*h['m'][1]
            if tad < -16: continue
            d3 = 32 - 2*(3*a['f'][0]*a['f'][1] + 2*b['f'][0]*b['f'][1] + 4*h['f'][0]*h['f'][1])
            if d3 < 0: continue
            sols.append(dict(a=a, b=b, h=h, t=str(t), I_ab=I(a, b), I_abmirror=I(a, bp), tadpole_sum=tad, filler_needed=-16 - tad, D3_budget=d3))
sols.sort(key=lambda s: (s['D3_budget'], s['filler_needed']))
out = dict(n_solutions=len(sols), smallest_D3_budget=(sols[0]['D3_budget'] if sols else None), smallest_filler=(min(x['filler_needed'] for x in sols) if sols else None), I_abmirror_values=sorted({abs(x['I_abmirror']) for x in sols}), examples=sols[:5], verdict='EXISTS' if sols else 'NONE')
json.dump(out, open('field_tests/results/d2523_d7_stacks_4.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str)[:3000])
