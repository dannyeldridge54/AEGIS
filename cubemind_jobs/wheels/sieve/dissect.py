"""THE SIEVE - dissection (SIEVE_MASTER_PLAN sections 4, 9 T3/T4): the whole field taken apart on as many layers as needed, with every
connection, every pattern, and every piece explained in plain words.
  tree        : field -> ring (Big Bang ... today) -> sector -> unit -> quantity -> the equation inside -> terms (shares)
  connections : unit -> unit (shared names), dial -> light (the fit's J), ring -> later ring (what one era hands the next)
  patterns    : P1 visible <-> dark pairs, P2 repeated equation shapes, P3 lights that move together, P4 knots (one quantity, many sectors),
                P5 time chains, P6 cross-match (a pasted equation's shape vs every UFE shape)
  timeline    : rings R1-R6 with the visible and dark side by side, and how matter, dark matter, radiation and dark energy spread through time
  explain     : any node -> its chain of numbers"""
import os, sys, json, math, time, re
from collections import defaultdict
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from sieve import ufe_system as US, exprtree as XT
import sectors as SEC, wheel as WH

PAIRS = [   # visible <-> dark (the mirror across the flip); values read from the field, 'not computed' when the field has none
    ('proton mass [GeV]', lambda v, R: R['m_p_GeV'][0], lambda v, R: v.get('dD_p', 0)*R['m_p_GeV'][0]),
    ('electron mass [GeV]', lambda v, R: R['m_e_MeV'][0]*1e-3, lambda v, R: v.get('dD_e', 0)*R['m_e_MeV'][0]*1e-3),
    ('fine-structure constant', lambda v, R: 1/R['alpha_inv'][0], lambda v, R: v.get('dD_a', 0)/R['alpha_inv'][0]),
    ('temperature ratio T_dark/T', lambda v, R: 1.0, lambda v, R: v.get('xi_D')),
    ('matter density omega (h^2)', lambda v, R: R['omega_b'][0], lambda v, R: R['omega_c'][0]),
    ('recombination temperature [GeV]', lambda v, R: 0.26e-9, lambda v, R: v.get('dark_rec_T_GeV')),   # visible: T_rec ~ 0.26 eV (z ~ 1100)
    ('radiation (extra N_eff)', lambda v, R: 3.044, lambda v, R: v.get('dN_dark', v.get('dN_total'))),
    ('Higgs mass [GeV]', lambda v, R: 125.2, lambda v, R: (v.get('dD_h') or v.get('dD_p', 0))*125.2),
]

def _fit(cand):
    fn = os.path.join(HERE, 'cloud_runs', f'SIEVE_FIT_{cand}.json')
    return json.load(open(fn)) if os.path.exists(fn) else None

def dissect_ufe(cand, core=None, depth=6, with_terms=True):
    t0 = time.time(); S = US.UFESystem(cand, core); N = S.nodes(); R = __import__('regcache').load(); fit = _fit(cand)
    # ---- the bits inside every quantity
    trees, sigs = {}, {}
    if with_terms:
        for u, x in S.units.items():
            for o in x['outputs']:
                try: T = S.expression(u, o, depth)
                except Exception as e: T = None
                if T is not None: trees[f'{u}:{o}'] = T; sigs[f'{u}:{o}'] = XT.signature(T)
    # ---- connections
    prod = {}
    for u, x in S.units.items():
        for o in x['outputs']: prod.setdefault(o, u)
    unit_edges = sorted({(prod[i], u, i) for u, x in S.units.items() for i in x['inputs'] if i in prod and prod[i] != u})
    J = defaultdict(dict)
    for e in (fit or {}).get('J', []): J[e['light']][e['dial']] = e['weight']
    dial_moves = defaultdict(dict)
    for l, d in J.items():
        for k, w in d.items(): dial_moves[k][l] = w
    ring_of = {u: US.ring_of(u) for u in S.units}
    ring_flow = defaultdict(lambda: defaultdict(set))
    for a, b, via in unit_edges:
        ra, rb = ring_of.get(a), ring_of.get(b)
        if ra and rb and ra != rb: ring_flow[ra][rb].add(via)
    # ---- patterns
    P1 = []
    for name, fv, fd in PAIRS:
        try: a = fv(S.vals, R)
        except Exception: a = None
        try: b = fd(S.vals, R)
        except Exception: b = None
        P1.append(dict(pair=name, visible=a, dark=b if b not in (None, 0) else 'not computed', ratio=(b/a if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a else None)))
    by_sig = defaultdict(list)
    for k, s in sigs.items():
        if s.count('(') >= 2: by_sig[s].append(k)
    P2 = sorted(([s, ks] for s, ks in by_sig.items() if len({k.split(':')[0] for k in ks}) >= 2), key=lambda x: -len(x[1]))[:25]
    lights = sorted(J); P3 = []
    if lights and fit:
        dials = sorted({d for l in lights for d in J[l]}); M = np.array([[J[l].get(d, 0.0) for d in dials] for l in lights])
        nr = np.linalg.norm(M, axis=1); keep = [i for i in range(len(lights)) if nr[i] > 0]
        par = {i: i for i in keep}
        def f_(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        for a in keep:
            for b in keep:
                if a < b and abs(M[a] @ M[b])/(nr[a]*nr[b]) > 0.9: par[f_(a)] = f_(b)
        groups = defaultdict(list)
        for i in keep: groups[f_(i)].append(lights[i])
        P3 = sorted((g for g in groups.values() if len(g) > 1 and len({SEC.sector_of(x) for x in g}) > 1), key=len, reverse=True)
    reads = defaultdict(set)
    for u, x in S.units.items():
        for i in x['inputs']:
            for o in x['outputs']:
                if o.startswith('light_'): reads[i].add(SEC.sector_of(f'{u}:{o[6:]}'))
    P4 = sorted(((i, sorted(s - {None})) for i, s in reads.items() if len(s - {None}) >= 3), key=lambda x: -len(x[1]))
    P5 = {ra: {rb: sorted(v)[:12] for rb, v in d.items()} for ra, d in ring_flow.items()}
    out = dict(candidate=cand, seconds=None, nodes=N, terms={k: v for k, v in trees.items()}, signatures=sigs, unit_edges=unit_edges,
               dial_moves={k: dict(sorted(v.items(), key=lambda x: -abs(x[1]))[:12]) for k, v in dial_moves.items()},
               light_dials={l: dict(sorted(d.items(), key=lambda x: -abs(x[1]))[:8]) for l, d in J.items()},
               patterns=dict(P1_pairs=P1, P2_shapes=P2, P3_comoving=P3, P4_knots=P4, P5_time_chains=P5),
               timeline=timeline(S, R, N, ring_flow), lights=S.ev['lights'], residuals={k: {kk: vv for kk, vv in v.items() if kk != 'note'} for k, v in S.ev['residuals'].items()})
    out['seconds'] = round(time.time() - t0, 2); out['_S'] = S
    return out

def timeline(S, R, N, ring_flow):
    """rings Big Bang -> today; what each holds; matter, dark matter, radiation, dark energy through time"""
    v = S.vals; rows = []
    for rid, T, name in US.rings():
        us = sorted(u for u in S.units if US.ring_of(u) == rid)
        lit = {k: x for k, x in S.ev['lights'].items() if k.split(':')[0] in us}
        strings = sorted({i for u in us for i in S.units[u]['inputs'] if i in S.vals and not any(i in S.units[w]['outputs'] for w in S.units)})
        rows.append(dict(ring=rid, name=name, T_GeV_from=T, units=us, reads_from_centre=strings[:40], lights_IN=sum(1 for x in lit.values() if x == 'IN'), lights_not_IN=sorted(k for k, x in lit.items() if x != 'IN'),
                         hands_to_later={rb: sorted(vs)[:8] for rb, vs in ring_flow.get(rid, {}).items()}))
    ob, oc, om = R['omega_b'][0], R['omega_c'][0], R['omega_m'][0]; orad = 2.469e-5*(1 + 0.2271*3.044 + 0.2271*(v.get('dN_total', 0) or 0)); OL = R['Omega_L'][0]; h2 = om/(1 - OL)
    hist = []
    for z in (1e9, 1e6, 3400, 1100, 10, 1, 0):
        rb, rc, rr, rl = ob*(1 + z)**3, oc*(1 + z)**3, orad*(1 + z)**4, OL*h2
        tot = rb + rc + rr + rl; hist.append(dict(z=z, T_eV=2.348e-4*(1 + z), baryons=rb/tot, dark_matter=rc/tot, radiation=rr/tot, dark_energy=rl/tot))
    return dict(rings=rows, densities=hist, note='densities from the registry omega values and N_eff with the field dN; dark energy as the thread at its fitted (Lambda-like) point')

def all_sensitivities(D):
    """speed: d(margin or residual)/d(dial) for EVERY light in one pass (2 spins per dial, not 2 per dial per light); fills D['light_dials']"""
    from sieve import fit as FT
    S = D['_S']; P = FT.Problem(S.C, D['candidate'], S.state); P.keys = [k for k in P.keys if S.state.get(k) is not None]; u = P.to_u(S.state)
    def vals(uu):
        e = S.C.evaluate(D['candidate'], P.to_state(uu)); return {k: (r.get('margin') if r.get('margin') is not None else r.get('residual')) for k, r in e['residuals'].items()}
    out = {}
    for j, k in enumerate(P.keys):
        up, dn = u.copy(), u.copy(); up[j] = min(1, u[j] + 1e-3); dn[j] = max(0, u[j] - 1e-3); w = up[j] - dn[j]
        if w <= 0: continue
        a, b = vals(up), vals(dn)
        for l in a:
            if a[l] is not None and b.get(l) is not None and abs(a[l] - b[l]) > 1e-12: out.setdefault(l, {})[k] = (a[l] - b[l])/w
    for l, d in out.items():
        if l not in D['light_dials']: D['light_dials'][l] = dict(sorted(d.items(), key=lambda kv: -abs(kv[1])))
    return out
def sensitivity(D, light, core=None):
    """d(margin or residual of a light)/d(dial) over every free dial at the fit, box units (any light, conditions included)"""
    from sieve import fit as FT
    S = D['_S']; P = FT.Problem(S.C, D['candidate'], S.state); u = P.to_u(S.state); out = {}
    def val(uu):
        e = S.C.evaluate(D['candidate'], P.to_state(uu)); r = e['residuals'].get(light, {})
        return r.get('margin') if r.get('margin') is not None else r.get('residual')
    v0 = val(u)
    if v0 is None: return {}
    for j, k in enumerate(P.keys):
        up, dn = u.copy(), u.copy(); up[j] = min(1, u[j] + 1e-3); dn[j] = max(0, u[j] - 1e-3); w = up[j] - dn[j]
        a, b = val(up), val(dn)
        if a is not None and b is not None and w > 0 and abs(a - b) > 1e-12: out[k] = (a - b)/w
    return dict(sorted(out.items(), key=lambda x: -abs(x[1]))[:10])

def explain(D, node):
    """plain-words chain for a node: a ring, sector, unit, quantity (unit:output) or light (unit:light)"""
    S = D['_S']; L = []
    if node in D['nodes'] and D['nodes'][node]['layer'] in ('ring', 'field'):
        if node == 'field':
            return f"The whole UFE field for {D['candidate']}: score {S.ev['score']}; {len(S.units)} units in {len(US.rings())} time rings; not IN: {sorted(k for k, x in S.ev['scored'].items() if x != 'IN')}."
        r = next(x for x in D['timeline']['rings'] if x['ring'] == node)
        return (f"{node} {r['name']} (from T = {r['T_GeV_from']:.3g} GeV): {len(r['units'])} units ({', '.join(r['units'])}); {r['lights_IN']} lights IN, not IN {r['lights_not_IN'] or 'none'}. "
                + f"It reads from the centre (field strings): {', '.join(r['reads_from_centre'][:15]) or '-'}. "
                + ('It hands on: ' + '; '.join(f"to {rb}: {', '.join(v)}" for rb, v in r['hands_to_later'].items()) if r['hands_to_later'] else 'It hands nothing on through a board string.'))
    u, _, q = node.partition(':')
    if u not in S.units: return f'unknown node {node}'
    x = S.units[u]; key = q if q in x['outputs'] else ('light_' + q if 'light_' + q in x['outputs'] else None)
    if key is None: return f"{x['name']}: inputs {x['inputs']}; outputs {x['outputs']}"
    val = S.vals.get(key) if not key.startswith('light_') else S.ev['lights'].get(f'{u}:{key[6:]}')
    L.append(f"{u}:{key} = {val if not isinstance(val, float) else format(val, '.5g')}  [{x['name']}, ring {US.ring_of(u)}, sector {SEC.sector_of(u + ':' + key[6:]) if key.startswith('light_') else '-'}]")
    T = D['terms'].get(f'{u}:{key}')
    if T: L.append('Built from (largest shares first):'); L += ['  ' + l for l in XT.render(T, max_depth=3)[:14]]
    ins = [i for i in x['inputs']]; L.append('Inputs: ' + ', '.join(f"{i} = {S.vals.get(i):.4g}" if isinstance(S.vals.get(i), float) else f'{i}' for i in ins[:12]))
    up = [a for a, b, via in D['unit_edges'] if b == u]; dn = [b for a, b, via in D['unit_edges'] if a == u]
    if up: L.append('Fed by units: ' + ', '.join(sorted(set(up))))
    if dn: L.append('Feeds units: ' + ', '.join(sorted(set(dn))))
    if key.startswith('light_'):
        r = S.ev['residuals'].get(f'{u}:{key[6:]}', {}); sens = D['light_dials'].get(f'{u}:{key[6:]}') or sensitivity(D, f'{u}:{key[6:]}')
        L.append(f"Tested as a {r.get('kind')} (margin {r.get('margin')}, residual {r.get('residual')}); what moves it (per box width): " + (', '.join(f'{k} {v:+.3g}' for k, v in list(sens.items())[:6]) if sens else 'no free dial moves it at the fit: a physics wall (or untraced)'))
    return '\n'.join(L)

def write(D, md_path=None):
    cand = D['candidate']; J = {k: v for k, v in D.items() if k != '_S'}
    json.dump(J, open(os.path.join(HERE, 'cloud_runs', f'DISSECT_{cand}.json'), 'w'), indent=1, default=str)
    P = D['patterns']; T = D['timeline']; L = [f'# Dissection of the UFE field: {cand}', '', f"{len(D['nodes'])} nodes; {len(D['terms'])} equations taken apart into their terms; {len(D['unit_edges'])} unit-to-unit strings; built in {D['seconds']} s.", '']
    L += ['## Through time: Big Bang to today', '| ring | era | units | lights IN | not IN | hands to later rings |', '|---|---|---|---|---|---|']
    for r in T['rings']: L.append(f"| {r['ring']} | {r['name']} | {len(r['units'])} | {r['lights_IN']} | {', '.join(r['lights_not_IN']) or '-'} | {'; '.join(f'{k}: ' + ', '.join(v) for k, v in r['hands_to_later'].items()) or '-'} |")
    L += ['', '**How the universe is shared out at each time (fractions of the total energy density):**', '| z | T [eV] | baryons | dark matter | radiation | dark energy |', '|---|---|---|---|---|---|']
    for h in T['densities']: L.append(f"| {h['z']:.3g} | {h['T_eV']:.3g} | {h['baryons']:.3g} | {h['dark_matter']:.3g} | {h['radiation']:.3g} | {h['dark_energy']:.3g} |")
    L += ['', '## Visible and dark side by side (P1)', '| pair | visible | dark | dark/visible |', '|---|---|---|---|']
    for p in P['P1_pairs']: L.append(f"| {p['pair']} | {p['visible']:.4g} | {p['dark'] if isinstance(p['dark'], str) else format(p['dark'], '.4g')} | {format(p['ratio'], '.4g') if p['ratio'] else '-'} |" if isinstance(p['visible'], (int, float)) else f"| {p['pair']} | - | - | - |")
    L += ['', '## Patterns', f"**P2: the same equation shape in different units** ({len(P['P2_shapes'])} groups):"] + [f"- {', '.join(ks[:8])}" for s, ks in P['P2_shapes'][:12]]
    L += ['', f"**P3: lights that move together across sectors** ({len(P['P3_comoving'])} groups):"] + [f"- {', '.join(g)}" for g in P['P3_comoving'][:12]]
    L += ['', f"**P4: knots, one quantity read in 3 or more sectors** ({len(P['P4_knots'])}):"] + [f"- {i}: {', '.join(s)}" for i, s in P['P4_knots'][:20]]
    open(md_path or os.path.join(HERE, f'SIEVE_DISSECT_{cand}.md'), 'w').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_onehost_lbu'
    D = dissect_ufe(cand); write(D); print(open(os.path.join(HERE, f'SIEVE_DISSECT_{cand}.md')).read()[:5000])
    for n in ('field', 'R5', 'U72:dark_rec_T_GeV', 'U39:lvs_barrier', 'U66:MW'): print('\n== explain', n); print(explain(D, n))
