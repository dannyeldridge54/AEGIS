"""C430 VORTEX lens (PREREG_C430_VORTEX): spiral-from-centre test on the landscape, with a shuffle null."""
import os, sys, json, math, collections
import numpy as np
os.environ.setdefault('WHEEL_NORECORD', '1'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ufe_landscape as LS
rows = LS.d_LANDSCAPE({}, tier='DERIVED', return_rows=True)
best = collections.defaultdict(lambda: 1e9); vol = {}
for x in rows:
    best[x['vk']] = min(best[x['vk']], len(x['outs'])); vol[x['vk']] = x['Vol']
ks = list(best); W0 = np.array([k[0] for k in ks]); gs = np.array([k[1] for k in ks]); V = np.array([vol[k] for k in ks]); O = np.array([best[k] for k in ks], float)
i0 = int(np.argmin(np.abs(gs - 0.1065) + np.abs(W0 - 3.789)))
x = np.log10(V/V[i0]); y = gs - gs[i0]; x /= x.std(); y /= y.std(); r = np.hypot(x, y); th = np.arctan2(y, x); m = r > 0
O, r, th = O[m], r[m], th[m]
def ssr(X): b, *_ = np.linalg.lstsq(X, O, rcond=None); return float(((O - X @ b)**2).sum())
X0 = np.c_[np.ones_like(r), r]; s0 = ssr(X0); K = np.arange(-6, 6.01, 0.25)
def bestgain(t): return max((s0 - ssr(np.c_[X0, np.cos(t - k*np.log(r)), np.sin(t - k*np.log(r))]), k) for k in K)
g, kb = bestgain(th); rng = np.random.default_rng(430)
null = np.array([bestgain(rng.permutation(th))[0] for _ in range(2000)]); p = float((null >= g).mean())
verdict = 'LENS-SPIRAL' if p < 0.01 else ('LENS-HINT' if p < 0.05 else 'LENS-NULL')
print(f'vacua {len(O)} (centre excluded); radial SSR {s0:.1f}; best spiral gain {g:.1f} at k {kb}; shuffle p {p:.3f} -> {verdict}')
b = np.linalg.lstsq(X0, O, rcond=None)[0]; print(f'radial trend: OUT = {b[0]:.1f} + {b[1]:.2f} r  (r in standardised units)')
lad = {2: [('m32', 8.9e12)], 3: [('m_Phi', 3.4e10), ('H_CKLQ', 1.7e10)], 4: [('m32/Vol', 1.32e8)]}
n = np.array([k for k, v in lad.items() for _ in v], float); ls = np.array([math.log(s) for v in lad.values() for _, s in v])
st = np.polyfit(n, ls, 1); print(f'scale ladder: ln(scale) step per rung {st[0]:.3f} vs ln sqrt(Vol) {-0.5*math.log(67393.6):.3f} (structural LVS power law)')
json.dump(dict(n=len(O), gain=g, k=kb, p=p, verdict=verdict, radial=list(map(float, b)), ladder_step=float(st[0])), open('cloud_runs/C429/VORTEX.json', 'w'), indent=1)
