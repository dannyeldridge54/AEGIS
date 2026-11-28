"""Batch E (PREREG_D2319): racetracks from exceptional seven-brane stacks at constant coupling."""
import json, math, os, itertools
AEGIS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); H = 5.7e12 / 2.435e18
def mass(N1, N2, A, B):
    a, b = 2 * math.pi / N1, 2 * math.pi / N2; x = a * A / (b * B)
    if x <= 0: return None
    sc = math.log(x) / (a - b)
    if sc <= 0: return None
    W0 = -(A * math.exp(-a * sc) - B * math.exp(-b * sc))
    def V(s):
        W = W0 + A * math.exp(-a * s) - B * math.exp(-b * s); Wp = -a * A * math.exp(-a * s) + b * B * math.exp(-b * s); D = Wp - 3 * W / (2 * s)
        return (1 / (2 * s) ** 3) * ((2 * s) ** 2 / 3 * D * D - 3 * W * W)
    h = 1e-4 * sc; Vpp = (V(sc + h) - 2 * V(sc) + V(sc - h)) / h ** 2
    if Vpp <= 0: return None
    return dict(sigma_c=sc, W0=W0, m=math.sqrt(2 * sc * sc / 3 * Vpp), ctrl=bool(a * sc >= 1 and b * sc >= 1))
def run():
    out = {}
    for name, (N1, N2) in dict(Z6_rho_SO8_E6=(6, 12), Z6_rho_SO8_E8=(6, 30), Z6_rho_E6_E8=(12, 30), Z4_i_SO8_E7=(6, 18)).items():
        P = [mass(N1, N2, A, B) for A, B in itertools.product((0.1, 0.3, 1, 3, 10), repeat=2)]; P = [p for p in P if p and p['ctrl']]
        heavy = [p for p in P if p['m'] >= H]
        part1 = dict(n=len(P), n_heavy=len(heavy), sigma_range=[min(p['sigma_c'] for p in P), max(p['sigma_c'] for p in P)] if P else None,
                     m_GeV_range=[min(p['m'] for p in P) * 2.435e18, max(p['m'] for p in P) * 2.435e18] if P else None)
        a, b = 2 * math.pi / N1, 2 * math.pi / N2; ratio = math.exp((a - b) * 20.15) * b / a; q = mass(N1, N2, ratio, 1.0)
        lab = 'NATURAL' if 0.01 <= ratio <= 100 else ('MILD' if 0.001 <= ratio <= 1000 else 'TUNED')
        part2 = dict(A_over_B=ratio, label=lab, sigma_c=q['sigma_c'], m_GeV=q['m'] * 2.435e18, heavy=bool(q['m'] >= H), absW0=abs(q['W0']), a_sigma=a * 20.15, b_sigma=b * 20.15)
        out[name] = dict(part1=part1, part2=part2)
    rho = [v['part2'] for k, v in out.items() if 'rho' in k]
    found = any(p['heavy'] and p['label'] in ('NATURAL', 'MILD') for p in rho)
    partial = any(v['part1']['n_heavy'] for k, v in out.items() if 'rho' in k)
    out['verdict'] = 'FOUND' if found else ('PARTIAL' if partial else 'NOT FOUND')
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2319_batch_e.json'), 'w'), indent=1, default=float)
    for k, v in out.items(): print(k, json.dumps(v, default=float))
if __name__ == '__main__': run()
