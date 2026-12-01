"""C315 (PREREG_C315_ONION_RESONANCE): the unfolding layers' frequencies - even cavity spacing, ratio lens, harmonics - vs chance (Holm)."""
import json, math, numpy as np
F = dict(volume_decay=0.605, dark_snap=0.237, top=4.47e-6, electroweak=2.07e-6, bct=1.07e-7, QCD=3.72e-9, pion_muon=1.94e-9, dark_atoms=1.08e-10, ee=9.4e-12)
phi, sil = (1 + 5**.5)/2, 1 + 2**.5
TARGETS = sorted({b**k for b in (2, 3, phi, sil, math.e, 10) for k in (1, 2, 3, 4)})
def score(f):
    L = np.sort(np.log(np.asarray(f)))[::-1]; g = -np.diff(L)
    # (a) best spacing s in [min gap/3, max gap]: fraction of gaps within 10 % of a multiple
    best = 0
    for s in np.geomspace(max(g.min()/3, 1e-3), g.max(), 400):
        m = np.maximum(np.round(g/s), 1); best = max(best, int(np.sum(np.abs(g - m*s) <= 0.10*s)))
    rat = np.exp(g); b = int(sum(any(abs(x/t - 1) <= 0.05 for t in TARGETS) for x in rat))
    c = int(sum(abs(x - round(x)) <= 0.02*x and 2 <= round(x) <= 12 for x in rat))
    return best, b, c, g, rat
obs = score(list(F.values())); rng = np.random.default_rng(315); lo, hi = math.log(min(F.values())), math.log(max(F.values()))
S = np.array([score(np.exp(rng.uniform(lo, hi, len(F))))[:3] for _ in range(20000)])
p = [float(np.mean(S[:, i] >= obs[i])) for i in range(3)]
order = np.argsort(p); holm = [None]*3; run = 0
for r, i in enumerate(order): run = max(run, min(1.0, (3 - r)*p[i])); holm[i] = run
names = sorted(F, key=lambda k: -F[k])
out = dict(layers=names, gaps_ln=[round(x, 3) for x in obs[3]], ratios=[float('%.4g' % x) for x in obs[4]],
           tests=dict(even_cavity=dict(hits=obs[0], of=8, chance=float(S[:, 0].mean()), p_holm=holm[0]), ratio_lens=dict(hits=obs[1], of=8, chance=float(S[:, 1].mean()), p_holm=holm[1]),
                      harmonic=dict(hits=obs[2], of=8, chance=float(S[:, 2].mean()), p_holm=holm[2])))
out['verdict'] = 'PASS' if min(holm) < 0.01 else 'MISS'
json.dump(out, open('cloud_runs/C315_onion.json', 'w'), indent=1); print(json.dumps(out, indent=1))
