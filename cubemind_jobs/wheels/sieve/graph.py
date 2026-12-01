"""THE SIEVE - graph and SYSTEM_MAP.json (SIEVE_DESIGN module 1; schema SYSTEM_MAP_SCHEMA.json, C281, extended to v2 with graph + rails).
Nodes: dials (kind, value, box, frozen, solid), data, units (inputs, outputs, code hash, lock, control, epoch, sector), lights (state, residual kind
and value, datum, wall kind, the knobs that hold it, sector). Edges: unit -> unit through shared names, dial -> light weights from the fit's J.
Every component reads this one file; the previous one is rotated to SYSTEM_MAP_prev.json."""
import os, sys, json, time, math
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import inventory as INV, lungs as LG, wheel as WH, gates as GT, gaptable as GTB, sectors as SEC
from sieve import rails as RL

KNOB_KIND = {   # SIEVE pass 2.6 knob taxonomy (first match by prefix); what each knob stands in for
    'knob_tauY': 'geometry_standin', 'knob_W0flux': 'geometry_standin', 'knob_branch': 'geometry_standin', 'knob_hid': 'geometry_standin',
    'knob_eps_': 'geometry_standin', 'knob_q_': 'geometry_standin', 'knob_btau': 'geometry_standin', 'knob_ckm': 'geometry_standin', 'knob_pmns': 'geometry_standin',
    'knob_MN': 'geometry_standin', 'knob_M1': 'geometry_standin', 'knob_nuCP': 'theory_nuisance', 'knob_cpAD': 'theory_nuisance', 'knob_zGM': 'theory_nuisance', 'knob_zD': 'theory_nuisance',
    'knob_Li7': 'phenomenological', 'knob_OmegaL': 'phenomenological', 'knob_S8': 'phenomenological', 'knob_w0': 'phenomenological', 'knob_wa': 'phenomenological',
    'knob_B': 'phenomenological', 'knob_beta': 'phenomenological', 'knob_n_dark': 'phenomenological', 'knob_mgD': 'phenomenological', 'knob_dark_sign': 'phenomenological', 'knob_EWSB': 'phenomenological'}
def knob_kind(k, dead):
    if k in dead: return 'dead'
    if not k.startswith('knob_'): return 'chord'
    for p, v in KNOB_KIND.items():
        if k.startswith(p): return v
    return 'phenomenological'

def build(cand, core, fit=None):
    inv = INV.build(cand); ev_state = (fit or {}).get('state') or json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json'))).get('state') or {}
    e = core.evaluate(cand, ev_state); F = WH.CFG['candidates'][cand]['field']; B = LG.boxes(cand); fz = LG.frozen(cand)
    dead = set((fit or {}).get('fisher', {}).get('dead', []))
    P = json.load(open(os.path.join(HERE, 'cloud_runs', 'PINCH_STATE.json'))) if os.path.exists(os.path.join(HERE, 'cloud_runs', 'PINCH_STATE.json')) else {}
    solid = set(P.get('solid', {}).get(cand, {})) if P.get('solid_sig') == LG._solid_sig() else set()
    v = e['values']
    out = dict(inputs=dict(host=F['source'].get('host', F['source'].get('type')), chord={k: F['master'].get(k) for k in ('W0', 'g_s', 'p')},
                           discrete={k: F['master'].get(k) for k in RL.MASTER}),
               scales={k: v.get(k) for k in ('Vol', 'M_s_in', 'M_S', 'm32', 'H_INF', 'T_rh')},
               dials={k: dict(kind=knob_kind(k, dead), value=ev_state.get(k, inv['dials'].get(k, {}).get('value')), box=B.get(k), frozen=k in fz, solid=k in solid,
                              role=inv['dials'].get(k, {}).get('role')) for k in sorted(set(ev_state) | {k for k in inv['dials'] if k.startswith('knob_')})},
               lights={}, edges=[], rails=RL.describe(F['master']), score=e['score'])
    for k, st in e['lights'].items():
        r = e['residuals'].get(k, {}); kind, held = GTB.kind_of(k)
        out['lights'][k] = dict(kind=r.get('kind'), unit=k.split(':')[0], state=st, residual=r.get('residual'), margin=r.get('margin'), pull=r.get('pull'),
                                scored=k in e['scored'], na=k in e['na'], sector=SEC.sector_of(k), wall_kind=kind, held_by=held)
    if fit:
        out['fisher'] = {k: fit['fisher'][k] for k in ('eig', 'stiff', 'solid', 'n_eff', 'chi2_dof', 'p_value', 'edge_expected', 'dead', 'nonsmooth', 'centre_only_sigma', 'chi2_pulls', 'n_pulls', 'dof')}
        out['fit'] = dict(start=fit['start'], end=fit['end'], kept=fit['kept'], seconds=fit['seconds'], evals=fit['evals'])
        if 'J' in fit: out['edges'] = fit['J']
    out['ledger'] = dict(lights_total=len(e['lights']), lights_scored=len(e['scored']), not_in=sorted(k for k, s in e['scored'].items() if s != 'IN'),
                         knobs_by_kind={kk: sorted(k for k, x in out['dials'].items() if x['kind'] == kk) for kk in ('geometry_standin', 'theory_nuisance', 'phenomenological', 'dead', 'chord')},
                         residual_kinds={kk: sum(1 for x in out['lights'].values() if x['kind'] == kk) for kk in ('pull', 'bound', 'condition', 'discrete')})
    out['graph'] = dict(units={u: dict(inputs=x['inputs'], outputs=x['outputs'], lock=x['lock'], control=x['control'], epoch=x['epoch'], code_hash=x['code_hash']) for u, x in inv['units'].items()},
                        unit_edges=[list(x) for x in inv['edges']])
    return out, inv

def write(cands, core, fits=None):
    fn = os.path.join(HERE, 'cloud_runs', 'SYSTEM_MAP.json')
    if os.path.exists(fn): os.replace(fn, os.path.join(HERE, 'cloud_runs', 'SYSTEM_MAP_prev.json'))
    M = dict(version='2', generated=time.strftime('%Y-%m-%d %H:%M'), code_sig=LG._solid_sig(), candidates={}, gaps={}, needs_physics=[], needs_geometry=[])
    inv = None
    for c in cands:
        M['candidates'][c], inv = build(c, core, (fits or {}).get(c))
    lead = M['candidates'].get(cands[0], {}).get('lights', {}); dl = M['candidates'].get(cands[0], {}).get('dials', {})
    live = lambda k: k in dl and dl[k].get('value') is not None and not dl[k].get('frozen')   # retired (C289) knobs hold nothing
    for gid, g in inv['goalposts'].items():   # M1 (plan 16.2): status read off the lead candidate's board, not hand-copied
        ls = [lead.get(l) for l in g['lights']]; written = str(g['next']).lower().startswith(('done', 'superseded'))
        ls = [l if (l is None or l.get('scored', True)) else None for l in ls]   # only lights the lead scores count as evidence
        if written: st = 'done'
        elif not [l for l in ls if l]: st = 'open'   # no scored light on the lead's board: stays open until one exists
        elif all(l['state'] == 'IN' for l in ls if l): st = 'held by knobs' if any(live(k) for l in ls if l for k in l.get('held_by', [])) else 'done (board)'
        else: st = 'open'
        M['gaps'][gid] = dict(what=g['name'], lights=g['lights'], status=st, action=g['next'], closed_by=g.get('closed_by'), light_states={l: (x or {}).get('state') for l, x in zip(g['lights'], ls)},
                              held_by=sorted({k for x in ls if x for k in x.get('held_by', []) if live(k)}))
    for c, x in M['candidates'].items():
        for k in x['ledger']['not_in']:
            l = x['lights'].get(k, {}); (M['needs_geometry'] if (l.get('wall_kind') or '').startswith('tool') else M['needs_physics']).append(f'{c}:{k} - {l.get("wall_kind")}')
    M['sectors'] = SEC.SECTORS
    json.dump(M, open(fn, 'w'), indent=1, default=str); return M
