"""C430 BEND lens (PREREG_C430_BEND)."""
import numpy as np, math, json
X = np.array([3.156e-3, 1.996e-2, 5.873e-2, 6.24e-6, 1.005e-3, 2.788e-4, 0.2271, 0.04465, 3.94e-3]); q = 4
def score(g):
    t = np.log(X)/math.log(g)*q; return float(np.mean(np.abs(t - np.round(t)))/0.5)
mk = lambda m: ((3*m + math.sqrt(9*m*m - 4))/2)
G = {'sqrtVol': math.sqrt(67393.6), 'golden phi^2': (1+5**0.5)**2/4, 'silver (1+sqrt2)^2': (1+2**0.5)**2, 'Markov m5': mk(5), 'Markov m13': mk(13), 'three': 3.0, 'ten': 10.0}
rng = np.random.default_rng(4301); R = np.exp(rng.uniform(math.log(2), math.log(500), 20000)); NS = np.array([score(g) for g in R])
out = {}
for k, g in G.items():
    s = score(g); p = float((NS <= s).mean()); out[k] = dict(g=g, score=s, p=p, p_bonf=min(1, 7*p))
    print(f'{k:22s} g={g:8.3f} score {s:.3f} (null median {np.median(NS):.3f})  p {p:.3f}  p x7 {min(1,7*p):.3f}')
best = min(out.values(), key=lambda v: v['p'])
lab = 'LENS-LADDER' if best['p_bonf'] < 0.01 else ('LENS-HINT' if best['p'] < 0.05 else 'LENS-NULL')
print('verdict', lab); json.dump(dict(out=out, verdict=lab), open('cloud_runs/C429/BEND.json', 'w'), indent=1)
