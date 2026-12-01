"""C195 (lock PREREG_C195): trace the field's scale chain as a spiral - gold, silver, vortex cycle - against random chains."""
import math, json, os, sys, random
import field as FD
HERE = os.path.dirname(os.path.abspath(__file__)); MP = 2.435e18; PHI = (1 + 5**0.5)/2; DS = 1 + 2**0.5
def chain(cand):
    g, d, der, *_ = FD.wire(cand, quiet=True); Ms = der.get('M_s_in', d.get('M_s_in', __import__('scales').MS(d['Vol'], d.get('gs_m', 0.38)))); soft = d['m32']*d['Vol']**(-d['seq_power'])
    return [('M_P', MP), ('M_s', Ms), ('m32', d['m32']), ('M_soft', soft), ('T_rh', d['T_rh']), ('v', 246.22), ('Lambda_QCD', 0.332), ('m_e', 0.511e-3), ('T_rec', 2.6e-10), ('T0', 2.348e-13)], d['Vol']
def score(Ls, base, tol=0.1):
    ns = [L/math.log(base) for L in Ls]; hit = [abs(n - round(n)) <= tol for n in ns]; return sum(hit)/len(Ls), ns, hit
def rand_chains(n_steps, N=20000, rng=random.Random(7)):
    lo, hi = math.log(2.348e-13), math.log(MP); out = []
    for _ in range(N):
        cuts = sorted(rng.uniform(lo, hi) for _ in range(n_steps - 1)); pts = [hi] + cuts[::-1] + [lo]; out.append([a - b for a, b in zip(pts, pts[1:])])
    return out
def run(cand):
    ch, Vol = chain(cand); Ls = [math.log(a[1]/b[1]) for a, b in zip(ch, ch[1:])]; R = rand_chains(len(Ls)); res = {}
    for name, base in (('gold', PHI), ('silver', DS)):
        f, ns, hit = score(Ls, base); sims = sorted(score(x, base)[0] for x in R); p95 = sims[int(0.95*len(sims))]
        vort = [int(round(n)) % 9 or 9 for n, h in zip(ns, hit) if h]
        res[name] = dict(frac=f, p95=p95, pattern=f > p95, n=[round(n, 3) for n in ns], steps=[f'{a[0]}->{b[0]}' for a, b in zip(ch, ch[1:])],
                         vortex_cycle=sum(v in (1, 2, 4, 8, 7, 5) for v in vort), axis_369=sum(v in (3, 6, 9) for v in vort))
    res['pitch'] = dict(sqrt_Vol=Vol**0.5, log_phi=math.log(Vol**0.5)/math.log(PHI), log_silver=math.log(Vol**0.5)/math.log(DS))
    return res
def control():
    Ls = [7*math.log(PHI), 11*math.log(PHI)]*4 + [7*math.log(PHI)]; f, _, _ = score(Ls, PHI); sims = sorted(score(x, PHI)[0] for x in rand_chains(len(Ls), N=4000)); return dict(f=f, ok=f == 1.0 and f > sims[int(0.95*len(sims))])
if __name__ == '__main__':
    print('control', control()); out = {}
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']:
        r = run(c); out[c] = r; print('\n' + c, 'pitch sqrt(Vol) %.4g = phi^%.3f = silver^%.3f' % (r['pitch']['sqrt_Vol'], r['pitch']['log_phi'], r['pitch']['log_silver']))
        for nm in ('gold', 'silver'):
            x = r[nm]; print(f"  {nm}: on-integer {x['frac']:.2f} vs random p95 {x['p95']:.2f} -> {'PATTERN' if x['pattern'] else 'no pattern'}; vortex-cycle {x['vortex_cycle']}, 3-6-9 {x['axis_369']}")
            print('    ', ' '.join(f"{s}:{n}" for s, n in zip(x['steps'], x['n'])))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C195_spiral.json'), 'w'), indent=1, default=float)
