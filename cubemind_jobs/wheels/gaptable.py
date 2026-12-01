"""C189 the full gap table (Danny: make sure you have a full list of everything, put it on the table). Written every turn from the engine's own outputs.
Rows: every wall (lens not IN) with the knob containers that hold it (contained) or none (UNCONTAINED), every container (open/pinned/empty), every assumption
dial and target, every goalpost still open, every registry datum no unit reads, every datum older than the refresh line.
python gaptable.py [cand ...] -> cloud_runs/GAPS_<cand>.json + .md  (C189; named gaptable so it never shadows the C134 gap register gaps.py)"""
import json, os, sys, glob, re, collections
HERE = os.path.dirname(os.path.abspath(__file__)); STALE = '2025-06'   # entries with a 5th field 'checked <date>' count as refreshed
def J(p):
    p = os.path.join(HERE, p); return json.load(open(p)) if os.path.exists(p) else {}
KIND = [   # C189: what kind of work closes a wall that no knob container holds directly (first match wins)
    ('U42:', 'derivation - flavour from the fermion model (G48/G49); the knob versions on U55 hold the windows', ['knob_eps_up', 'knob_q_up', 'knob_ckm12', 'knob_pmns12']),
    ('U36:W0_explicit', 'tool - an explicit flux vacuum for W0 (G26)', ['knob_W0flux']), ('U36:O3_poles', 'tool - O3-plane geometry on the host', []),
    ('U36:birefringence', 'mechanism - a rolling axion for the CMB twist', []), ('U29:', 'theory - PS breaking during inflation rests on the assumption dial c_H', []),
    ('U38:', 'derivation - the sign of the soft terms for radiative EWSB (G44)', ['knob_EWSB']), ('U41:', 'mechanism - leptogenesis; knob_M1 is EMPTY (G24)', ['knob_M1', 'knob_cpAD']),
    ('U53:', 'derivation - tau_Y on the host (G33)', ['knob_tauY']), ('U56:alpha', 'derivation - tau_Y on the host (G33)', ['knob_tauY']),
    ('U57:plasma', 'mechanism - a dark photon mass screens the dark plasma (G65)', ['knob_mgD']), ('U57:cores', 'structural - dark plasma ions F 169-433 over the halo bound; alpha_D x9 or a different SIDM carrier needed; a sub-component explains no cores; DAO clear (C201/C213/C220, G65)', ['dark_mismatch', 'knob_mgD']),
    ('U61:IGMF', 'mechanism - magnetogenesis at a flip (G64)', ['knob_B']), ('U58:', 'dial - extra radiation or evolving dark energy (C183/C184)', ['knob_zGM', 'knob_w0']),
    ('U60:', 'derivation - Giudice-Masiero z and the dark coupling (G63/G27)', ['knob_zGM', 'knob_zD']), ('U48:extra', 'derivation - z (G63)', ['knob_zGM', 'knob_branch']),
    ('U48:lensing_S8', 'mechanism - extra small-scale suppression (G22)', ['knob_S8']), ('U44:dark_energy', 'derivation - the vacuum energy Omega_L (G45)', ['knob_OmegaL']),
    ('U44:BBN_elements_Li7', 'mechanism - lithium-7 destruction (G58)', ['knob_Li7']), ('U43:neutron_lifetime', 'experiment/mechanism - beam-bottle gap; dark leak closed (C176), knob G57', ['knob_n_dark']),
    ('U50:sound', 'dial - extra radiation z (C184/C186) or evolving dark energy', ['knob_zGM', 'knob_w0']), ('U40:', 'derivation - the heavy neutrino partners (G49)', ['knob_MN3', 'knob_MN2']),
    ('U63:scalar_dark', 'dial - rolling dark energy as an axion (C194)', ['knob_w0', 'knob_wa']), ('U63:scalar_axion', 'mechanism - axion dark energy, c ~ 18 gives the CMB twist', ['knob_w0', 'knob_wa']),
    ('U22:hidden_EFT', 'derivation - the hidden sector scale (G61)', ['knob_hid']),
    ('U62:', 'dial - evolving dark energy or the axion radiation z (C183/C186)', ['knob_w0', 'knob_zGM']), ('U36:matter_asymmetry', 'derivation - AD diluted by the last modulus decay; L.Hu, thermal and modulus->NN routes fail; udd (n=6) / PS udd nu_H (n=8) overproduce: phase tuning (C213-C217, G24)', ['knob_cpAD']),
    ('U36:asymmetry_tuning', 'derivation - AD phase must land within x2 of delta_needed (C217, G24)', []),
    ('U53:hypercharge_D7', 'derivation - a cycle of size 84 exists on a723, but >=5 Kahler moduli are unfixed: loop stabilisation needed (C210/C219, G33)', ['knob_tauY']),
    ('U39:r_prediction', 'derivation - inflation tensor ratio from the string inflaton; blow-up branch gives r ~1e-12 (LiteBIRD-invisible) (C206/C227)', []),
    ('U39:lvs_barrier', 'derivation - inflation scale vs the LVS barrier; G49/G50 are one wall (m32 ~60x too high for a modulus inflaton); exit: blow-up branch at g_s ~0.084 on the one-host (n_s -3 sigma, T_rh to derive) (C206-C227)', []),
    ('U64:portal_kinetic', 'derivation - photon-lace thermalization after the last reheating (C205)', []),
    ('U64:portal_higgs', 'derivation - Higgs-lace thermalization after the last reheating (C205)', []),
    ('U55:knob_down', 'derivation - down-type flavour: the knob windows clash jointly (G48)', ['knob_eps_down', 'knob_q_down', 'knob_btau']), ('U55:knob_up', 'derivation - up-type flavour (G48)', ['knob_eps_up', 'knob_q_up'])]
def kind_of(lens):
    for p, k, knobs in KIND:
        if lens.startswith(p): return k, knobs
    return 'unclassified', []
def run(cand):
    sys.path.insert(0, HERE); import field as FD
    G = J(f'gates_{cand}.json'); C = J(f'cloud_runs/CONTAINERS_{cand}.json'); Lg = J(f'cloud_runs/C166_lungs_{cand}.json'); R = J('data_registry.json'); GP = J('goalposts.json').get('goalposts', [])
    cont = {k: v for L_ in Lg.get('layers', {}).values() for k, v in L_['containers'].items()}
    holds = collections.defaultdict(set)
    for k, v in cont.items():
        for s in ('lo', 'hi'):
            for w in v.get('walls', {}).get(s, []): holds[w].add(k)
    walls = []
    for k, v in sorted(G.items()):
        if v['light'] == 'IN': continue
        by = sorted(holds.get(k, set()))
        kd, kn = kind_of(k); via = [x for x in kn if x in C or x in cont]
        walls.append(dict(lens=k, light=v['light'], contained_by=by, via_knob=via, kind=kd, status='contained' if by else ('held by a knob' if via else 'UNCONTAINED')))
    _, d, der, src, where, F = FD.wire(cand, quiet=True)
    dials = dict(assumption=sorted(k for k, w in where.items() if w == 'assumption'), target=sorted(k for k, w in where.items() if w == 'target'), unwired=sorted(k for k, w in where.items() if w == 'UNWIRED'))
    code = ''.join(open(f).read() for f in glob.glob(os.path.join(HERE, '*.py')) if '_pre_' not in f)
    import wheel as WH_; retired = set(WH_.CFG.get('registry_retired', [])) | set(WH_.CFG.get('context_registry', {}))
    unread = sorted(k for k in R if k not in retired and not re.search(r"['\"]" + re.escape(k) + r"['\"]", code))
    stale = sorted((k, v[3]) for k, v in R.items() if isinstance(v, list) and len(v) > 3 and isinstance(v[3], str) and v[3][:4].isdigit() and v[3] < STALE and not (len(v) > 4 and 'checked' in str(v[4])))
    lights = {k: v['light'] for k, v in G.items()}
    gopen = [dict(id=g['id'], name=g['name'], not_in=[l for l in g.get('lights', []) if lights.get(l, 'missing') != 'IN']) for g in GP]
    gopen = [g for g in gopen if g['not_in']]
    out = dict(candidate=cand, walls=walls, containers={k: dict(status=v['status'], window=v.get('window'), goalpost=v.get('goalpost')) for k, v in C.items()},
               dials=dials, goalposts_open=gopen, registry_unread=unread, registry_stale=stale,
               counts=dict(walls=len(walls), uncontained=sum(w['status'] == 'UNCONTAINED' for w in walls), containers=dict(collections.Counter(v['status'] for v in C.values())),
                           assumptions=len(dials['assumption']), targets=len(dials['target']), goalposts_open=len(gopen), registry_unread=len(unread), registry_stale=len(stale)))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'GAPS_{cand}.json'), 'w'), indent=1, default=str)
    md = [f'# Full gap table — `{cand}`', '', f"Counts: {out['counts']}", '', '## Walls (lenses not IN)', '| lens | light | held by | kind of work |', '|---|---|---|---|']
    md += [f"| {w['lens']} | {w['light']} | {', '.join(w['contained_by'] or w['via_knob']) or '**UNCONTAINED**'} | {w['kind']} |" for w in walls]
    md += ['', '## Containers', '| knob | status | window | goalpost |', '|---|---|---|---|'] + [f"| {k} | {v['status']} | {v['window']} | {v['goalpost']} |" for k, v in out['containers'].items()]
    md += ['', f"## Assumption dials: {dials['assumption']}", f"## Targets: {dials['target']}", f"## Unwired: {dials['unwired'] or 'none'}", '', '## Goalposts still open']
    md += [f"- {g['id']} {g['name']}: {g['not_in']}" for g in gopen]
    md += ['', f"## Registry data no unit reads ({len(unread)}): {unread}", f"## Registry data older than {STALE} ({len(stale)}): {stale}"]
    open(os.path.join(HERE, 'cloud_runs', f'GAPS_{cand}.md'), 'w').write('\n'.join(md)); return out
if __name__ == '__main__':
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']: o = run(c); print(c, o['counts']); print('  UNCONTAINED:', [w['lens'] for w in o['walls'] if w['status'] == 'UNCONTAINED']); print('  unread:', o['registry_unread'])
