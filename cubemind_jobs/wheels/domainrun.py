"""C447 DOMAINS: run any fold stage on any domain pack. `python wheel.py domain <pack> [foldloop|foldall|pairpress|simplifold|cubefold|all|teeth]`.
Outputs go to cloud_runs/C447_<pack>_<stage>.json (the UFE outputs are never touched)."""
import os, sys, json, math, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import packbase as PB, foldloop as FL, foldall as FA, pairpress as PP, simplifold as SF, cubefold as CF

KNOWN = {'chem_arrhenius': ('R1:rate', 'Ea', 50.0/60.0), 'med_pk': ('P2:trough', 'CL', 2.0/8.0), 'cs_queue': ('Q2:latency', 'mu', 95.0/85.0)}

def redirect(pack):
    tag = lambda s: os.path.join(HERE, f'cloud_runs/C447_{pack}_{s}.json')
    FL.OUT = tag('foldloop'); FA.OUT = tag('foldall'); PP.OUT = tag('pairpress'); SF.OUT = tag('simplifold'); SF.PP = PP.OUT; CF.OUT = tag('cubefold')

def pack_teeth(pack):
    key, inp, f_true = KNOWN[pack]; c = FL.ctx(*FL.LEAD)
    w = FL.window(c, key, inp, float(c['V'][inp]))
    t1 = bool(w) and min(w['flo'], w['fhi']) <= f_true <= max(w['flo'], w['fhi'])
    st, L, h = FA.foldall({}, rounds=4); IN0 = {k for k, v in c['L'].items() if v == 'IN'}
    t2 = L.get(key) == 'IN' and not (IN0 & FA.bad(L))
    return dict(T_window_contains_truth=t1, window=[w and w.get('flo'), w and w.get('fhi')], truth=f_true, T_foldall_fixes=t2, state=st)

def run(pack, stage='all'):
    p = PB.load(pack); FL.use(p); redirect(pack); out = {}
    try:
        if stage in ('teeth', 'all'): out['teeth'] = pack_teeth(pack)
        if stage in ('foldloop', 'all'):
            R = FL.run(); out['foldloop'] = {k: v['status'] for k, v in R.get('lights', {}).items()}
        if stage in ('foldall', 'all'):
            R = FA.run(); out['foldall'] = dict(state=R.get('state'), residue=R.get('residue'), teeth=R.get('teeth'))
        if stage in ('pairpress', 'all'):
            st, L, h = PP.cycle(json.load(open(FA.OUT)).get('state', {}) if os.path.exists(FA.OUT) else {}, cycles=3)
            R = dict(state=st, residue=sorted(FA.bad(L)), final_bad=len(FA.bad(L)), lead_bad=len(FA.bad(FL.ctx(*FL.LEAD)['L'])),
                     roles={k: FA.role(FL.ctx(*FL.LEAD), k) for k in st}, lead_values={k: FL.ctx(*FL.LEAD)['V'].get(k) for k in st}, history=[], teeth={}, eft_class={}, residue_units=[], seconds=0)
            json.dump(R, open(PP.OUT, 'w'), indent=1, default=str); out['pairpress'] = dict(state=st, residue=R['residue'])
        if stage in ('cubefold', 'all'):
            R = CF.run(); out['cubefold'] = dict(before=R['cube_before'], after=R['cube_after'], residue=R['residue'], conflicts=R['cross_cell_conflicts'])
    finally: FL.use(None)
    json.dump(out, open(os.path.join(HERE, f'cloud_runs/C447_{pack}_{stage}.json'), 'w'), indent=1, default=str)
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    packs = list(KNOWN) if not a or a[0] == 'demo' else [a[0]]; stage = a[1] if len(a) > 1 else 'all'
    L = ['# Domains (C447): the fold engine on non-UFE packs (illustrative data; not measurements, not medical advice)\n']
    for p in packs:
        o = run(p, stage); L.append(f'## {p}'); L += [f'- {k}: {json.dumps(v, default=str)[:600]}' for k, v in o.items()]
    open(os.path.join(HERE, 'DOMAINS.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
