"""C188 the field through each sense (lock PREREG_C188): SIGHT (colour of the axion glow), HEARING (pitch, bend, and the ringing of the dark flip),
TASTE (every container as an ingredient: how much can it be turned before the dish spoils)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def gw(T, beta_H, alpha, vw=1.0, g=100.0):
    kappa = alpha/(0.73 + 0.083*math.sqrt(alpha) + alpha)
    f = 1.9e-5/vw*beta_H*(T/100)*(g/100)**(1/6); Om = 2.65e-6/beta_H*(kappa*alpha/(1 + alpha))**2*(100/g)**(1/3)*vw
    return dict(f_Hz=f, Omega_h2=Om)
def control():
    f = gw(100, 100, 0.1)['f_Hz']; return dict(f=f, ok=abs(f/1.9e-3 - 1) < 1e-9)
DET = [('PTA (pulsar timing)', 1e-9, 1e-7, 1e-9), ('LISA', 1e-4, 1e-1, 1e-12), ('DECIGO/BBO', 1e-2, 10, 1e-16), ('LIGO/ET', 10, 1e3, 1e-10)]
def hearing(cand):
    import breaks as BK, field as FD, sound as S
    g, d, der, *_ = FD.wire(cand); B = BK.breaks(d, der); T = B.get('dark_QCD')
    out = dict(pitch={k: float(v) for k, v in S.u50(d['w0_thread'], d['wa_thread']).items()})
    if T:
        F = 0.0067*1.0; a = 0.3*F; r = gw(T, 1e4, a, g=106.75); r.update(T_GeV=T, alpha=a)
        r['heard_by'] = [n for n, lo, hi, s in DET if lo <= r['f_Hz'] <= hi and r['Omega_h2'] >= s] or 'nobody (too quiet or out of band)'
        r['band'] = [n for n, lo, hi, s in DET if lo <= r['f_Hz'] <= hi]; out['dark_flip_ringing'] = r
    return out
def taste(cand):
    C = json.load(open(os.path.join(HERE, 'cloud_runs', f'CONTAINERS_{cand}.json'))); rows = []; edges = []
    for k, v in C.items():
        w = v.get('window'); st = v.get('status')
        if st == 'empty': edges.append((k, 'EMPTY - no value works')); continue
        if not w: continue
        lo, hi = w
        if hi == lo: edges.append((k, f'pinned at {lo:.4g}')); tol = 0.0
        elif lo > 0 and hi/lo > 20: tol = math.log10(hi/lo)   # decades
        else: tol = (hi - lo)/max(abs(hi + lo)/2, 1e-12)
        rows.append((tol, k, st, lo, hi))
    rows.sort()
    return dict(ranked=[dict(ingredient=k, tolerance=round(t, 4), status=s, window=[lo, hi]) for t, k, s, lo, hi in rows], knife_edges=edges)
if __name__ == '__main__':
    import moduli_dr as M, field as FD
    print('controls: gw', control(), ' colour', M.colour_control())
    res = {}
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']:
        g, d, der, *_ = FD.wire(c); r = M.calc(d['m32'], d['Vol'], d['T_rh']); Es = M.E_star(r['m_taub'], r['T_d'])
        sight = dict(E_star_eV=Es, shares=M.colour_shares(Es)); hear = hearing(c); tst = taste(c)
        res[c] = dict(sight=sight, hearing=hear, taste=tst)
        print(f'\n== {c}\nSIGHT  glow peak {Es:.2f} eV:', ' '.join(f'{k} {100*v:.0f}%' for k, v in sight['shares'].items()))
        print('HEARING pitch:', {k: round(v, 3) for k, v in hear['pitch'].items() if 'light' in k or 'h_' in k})
        if 'dark_flip_ringing' in hear: x = hear['dark_flip_ringing']; print(f"        dark flip at {x['T_GeV']:.3g} GeV rings at {x['f_Hz']:.3g} Hz, Omega h2 {x['Omega_h2']:.2g} (alpha {x['alpha']:.2g}); band {x['band']}; heard by {x['heard_by']}")
        print('TASTE  most critical:', [(x['ingredient'], x['tolerance']) for x in tst['ranked'][:6]])
        print('       most forgiving:', [(x['ingredient'], x['tolerance']) for x in tst['ranked'][-5:]])
        print('       knife edges:', tst['knife_edges'])
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', 'C188_senses.json'), 'w'), indent=1, default=float)
