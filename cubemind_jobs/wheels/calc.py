"""The wheel as a calculator (C140). Ask for any quantity the field computes - a geometry fact, a string, a dial, any unit's output - at any setting.
  python calc.py <candidate> <quantity|all|search:text> [dial=value ...]
  e.g. calc.py quiver_mirror T_rh r=1e-5        calc.py quiver_mirror search:mass        calc.py quiver_mirror Omega_monopole r=1e-3
Overrides go through the strings when they are master choices (so everything downstream moves), otherwise straight onto the dial."""
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH, scanner as S
def evaluate(cand, over):
    master = {k: v for k, v in over.items() if k in WH.CFG['candidates'][cand]['field']['master'] or k in S.MASTER_STRINGS}
    force = {k: v for k, v in over.items() if k not in master}
    g, d, der, src, where, F = FD.wire(cand, over=master or None); d.update(force)
    L, o = WH._lights(g, d); na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', [])); L = {k: v for k, v in L.items() if k not in na}; table = {}
    for k, v in src.items(): table[k] = ('geometry', v)
    for k, v in d.items(): table.setdefault(k, (where.get(k, 'dial'), v))
    for k, v in der.items(): table[k] = ('string', v)
    for u, out in o.items():
        for k, v in out.items(): table[f'{u.split()[0]}.{k}'] = (u, v)
    return table, L
def fmt(v):
    if isinstance(v, float): return 'IN' if False else (f'{v:.6g}')
    return str(v)
if __name__ == '__main__':
    cand, q = sys.argv[1], sys.argv[2]; over = {}
    for a in sys.argv[3:]:
        k, v = a.split('='); over[k] = float(v)
    T, L = evaluate(cand, over)
    if q == 'all': hits = sorted(T)
    elif q.startswith('search:'): hits = sorted(k for k in T if q[7:].lower() in k.lower())
    else: hits = [k for k in T if k == q or k.endswith('.' + q)] or sorted(k for k in T if q.lower() in k.lower())
    print(f'{cand} {over or ""}  ({WH._count(L)})')
    for k in hits[:200]:
        role, v = T[k]; name = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}.get(v, None) if k.split('.')[-1].startswith('light_') else None
        print(f'  {k:42s} = {name or fmt(v):>14s}   [{role}]')
