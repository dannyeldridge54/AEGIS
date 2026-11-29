"""D2517: v6 point on the engine (PREREG_D2517)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layered_d2516.py')}; exec(src, ns)
d3 = 1/0.11446 - 1/0.1175; E = ns['ev'](d3, 0.12); p = ns['pulls'](E); u = ns['unmet'](p)
out = dict(Delta3=d3, alpha_s=0.1175, DeltaNeff=0.12, pulls=p, unmet=u, target=E['target'], verdict='PASS' if not u else 'FAIL')
json.dump(out, open(os.path.join(ns['H'].AEGIS, 'field_tests/results/d2517_v6_point.json'), 'w'), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
