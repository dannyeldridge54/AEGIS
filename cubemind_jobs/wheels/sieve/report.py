"""THE SIEVE - report (SIEVE_DESIGN module 6): scoreboard, ledger (derived vs fitted), the three balancing directions read off one Jacobian,
forecast bands with kill values, and a plain-words summary. No model calls; everything comes from the sieve's own numbers.
  top-down    : what the string centre is pinned by (Schur sigmas; the sector carrying each master dial's weight in J)
  bottom-up   : for every wall and near-wall, the dials that move it most (its row of J)
  side-to-side: the stiff eigen-directions and the sectors that share each one
Forecast bands: the predicted value +- 2 sigma from (F + I)^-1 (a one-box-width prior on every free dial) pushed through d(value)/d(dial)."""
import os, sys, json, math, time
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from sieve import core as CO, fit as FT
import sectors as SEC

FORECAST = [   # observable (board value name), experiment, expected sigma (design goals, from knowledge - to be verified against the collaboration documents before any kill is locked)
    ('r', 'LiteBIRD (~2032)', 1e-3, 'design goal delta r < 1e-3 (to verify)'),
    ('n_s', 'CMB-S4 / Simons Observatory', 2e-3, 'design goal sigma(n_s) ~ 2e-3 (to verify)'),
    ('sum_mnu_eV', 'DESI DR3 + CMB / KATRIN-final', 0.02, 'cosmology sigma(sum m_nu) ~ 0.02 eV (to verify)'),
    ('dN_total', 'CMB-S4', 0.03, 'design goal sigma(N_eff) ~ 0.03 (to verify)'),
    ('m_a_eV', 'haloscopes / ABRACADABRA-class', None, 'mass reach only (no sigma)'),
]

def values_jacobian(core, cand, P, u, names, h=1e-3):
    base = core.evaluate(cand, P.to_state(u))['values']; G = np.zeros((len(names), len(u)))
    for j in range(len(u)):
        up, dn = u.copy(), u.copy(); up[j] = min(1, u[j] + h); dn[j] = max(0, u[j] - h); w = up[j] - dn[j]
        if w <= 0: continue
        a = core.evaluate(cand, P.to_state(up))['values']; b = core.evaluate(cand, P.to_state(dn))['values']
        for i, n in enumerate(names):
            try: G[i, j] = (float(a[n]) - float(b[n]))/w
            except (KeyError, TypeError, ValueError): G[i, j] = 0.0
    return base, G

def candidate(core, cand, fit):
    P = FT.Problem(core, cand, fit['state']); u = P.to_u(fit['state']); ev = P.eval(u); J = FT.jacobian(P, u, ev)
    sec = [SEC.sector_of(n) or 'SV' for n in ev['names']]; F = J.T @ J
    # top-down: each master dial's weight by sector
    td = {}
    for j, k in enumerate(P.keys):
        if k.startswith('knob_'): continue
        w = {}
        for i, s in enumerate(sec): w[s] = w.get(s, 0.0) + J[i, j]**2
        tot = sum(w.values()) or 1.0; td[k] = sorted(((round(v/tot, 3), s) for s, v in w.items() if v > 0), reverse=True)[:3]
    # bottom-up: walls and near-walls (|residual| >= 1.5 or not IN) and what moves them
    bu = {}
    for i, n in enumerate(ev['names']):
        if abs(ev['r'][i]) >= 1.5 or ev['lights'].get(n) not in ('IN', None):
            row = sorted(((abs(J[i, j]), P.keys[j]) for j in range(len(P.keys)) if abs(J[i, j]) > 1e-9), reverse=True)[:4]
            bu[n] = dict(residual=round(float(ev['r'][i]), 3), light=ev['lights'].get(n), kind=ev['kinds'].get(n), moved_by=[(k, round(float(a), 4)) for a, k in row] or ('not traced (discrete residual): what moves it cannot be read off J' if ev['kinds'].get(n) == 'discrete' else 'nothing (no free dial moves it: a physics wall)'))
    # side to side: stiff directions and the sectors sharing them
    lam, V = np.linalg.eigh(F); ss = []
    for i in np.argsort(lam)[::-1]:
        if lam[i] < 1: break
        proj = J @ V[:, i]; w = {}
        for r, s in enumerate(sec): w[s] = w.get(s, 0.0) + proj[r]**2
        tot = sum(w.values()) or 1.0
        ss.append(dict(lam=float(lam[i]), dials=[(P.keys[j], round(float(V[j, i]), 3)) for j in np.argsort(-np.abs(V[:, i]))[:3]],
                       sectors=sorted(((round(v/tot, 3), s) for s, v in w.items() if v/tot > 0.05), reverse=True)))
    # forecasts: bands from (F + I)^-1
    names = [n for n, *_ in FORECAST]; base, G = values_jacobian(core, cand, P, u, names); C = np.linalg.inv(F + np.eye(len(u)))
    fc = []
    for i, (n, exp, s_exp, note) in enumerate(FORECAST):
        v = base.get(n)
        if v is None: fc.append(dict(observable=n, value=None, note='not computed on this candidate')); continue
        sd = float(math.sqrt(max(G[i] @ C @ G[i], 0))); band = (float(v) - 2*sd, float(v) + 2*sd)
        lo_k = band[0] - 3*s_exp if s_exp else None
        if s_exp and n in ('r', 'sum_mnu_eV', 'm_a_eV'): lo_k = max(0.0, lo_k); band = (max(0.0, band[0]), band[1])
        kill = None if s_exp is None else (f'a detection above {band[1] + 3*s_exp:.3g}' if lo_k == 0.0 else f'a measurement outside [{lo_k:.3g}, {band[1] + 3*s_exp:.3g}]')
        fc.append(dict(observable=n, value=float(v), sigma_model=sd, band_2sigma=band, experiment=exp, sigma_exp=s_exp, kill=kill, note=note,
                       decisive=None if s_exp is None else bool(2*sd < s_exp)))
    n_free = len(P.keys); dead = fit['fisher']['dead']; n_pulls = fit['fisher']['n_pulls']
    no_knob = [n for i, n in enumerate(ev['names']) if all(abs(J[i, j]) <= 1e-9 for j, k in enumerate(P.keys) if k.startswith('knob_'))]
    return dict(score=ev['score'], phi=FT.phi(ev), not_in={k: v for k, v in ev['lights'].items() if v != 'IN'}, fisher={k: fit['fisher'][k] for k in ('n_eff', 'chi2_dof', 'p_value', 'n_pulls', 'edge_expected', 'centre_only_sigma')},
                ledger=dict(free_dials=n_free, dead=len(dead), live_dials=n_free - len(dead), stiff=fit['fisher']['n_eff'], residuals=len(ev['names']), pulls=n_pulls,
                            residuals_no_knob=len(no_knob), residuals_knob_held=len(ev['names']) - len(no_knob)),
                top_down=td, bottom_up=bu, side_to_side=ss, forecasts=fc)

def plain(rep):
    L = [f"# Sieve report ({rep['generated']})", '']
    for c, x in rep['candidates'].items():
        f, l = x['fisher'], x['ledger']
        L.append(f"## {c}: score {x['score']}, not IN {list(x['not_in']) or 'none'}")
        L.append(f"- Fit: χ²/dof {f['chi2_dof']:.2f} over {f['n_pulls']} data pulls (p {f['p_value']:.2g}); {f['edge_expected']:.1f} EDGE expected by chance.")
        L.append(f"- Ledger: {l['free_dials']} free dials, {l['dead']} do nothing at the fit, {l['stiff']} directions the data actually fixes. "
                 f"{l['residuals_no_knob']} of {l['residuals']} residuals are untouched by any knob (they test the theory); {l['residuals_knob_held']} are held by knobs.")
        L.append('- What pins the centre: ' + '; '.join(f"{k} by {v[0][1] if v else '-'} ({v[0][0] if v else 0:.0%})" for k, v in x['top_down'].items()))
        walls = {k: v for k, v in x['bottom_up'].items() if v['light'] != 'IN'}
        if walls: L.append('- Walls and what moves them: ' + '; '.join(f"{k} ({v['light']}, r {v['residual']}) <- {v['moved_by'] if isinstance(v['moved_by'], str) else ', '.join(a for a, _ in v['moved_by'])}" for k, v in walls.items()))
        L.append('- Directions shared across sectors: ' + '; '.join(f"λ {d['lam']:.3g}: {', '.join(s for _, s in d['sectors'])}" for d in x['side_to_side'][:5]))
        for q in x['forecasts']:
            if q.get('value') is None: continue
            L.append(f"- Forecast {q['observable']}: {q['value']:.4g} (2σ band {q['band_2sigma'][0]:.4g} to {q['band_2sigma'][1]:.4g}); {q['experiment']}" + (f"; kill if {q['kill']}" if q['kill'] else '') + f" [{q['note']}]")
        L.append('')
    return '\n'.join(L)

def run(cands=('quiver_onehost_lbu', 'quiver_onehost', 'quiver_onehost_bu', 'quiver_mirror'), core=None, fits=None):
    core = core or CO.Core(); fits = fits or {c: json.load(open(os.path.join(HERE, 'cloud_runs', f'SIEVE_FIT_{c}.json'))) for c in cands}
    rep = dict(generated=time.strftime('%Y-%m-%d %H:%M'), candidates={c: candidate(core, c, fits[c]) for c in cands})
    json.dump(rep, open(os.path.join(HERE, 'cloud_runs', 'SIEVE_REPORT.json'), 'w'), indent=1, default=float)
    open(os.path.join(HERE, 'SIEVE_REPORT.md'), 'w').write(plain(rep)); return rep

if __name__ == '__main__':
    r = run(); print(plain(r))
