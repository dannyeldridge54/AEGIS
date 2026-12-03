"""C449 NODESLOT (PREREG_C449_NODESLOT): every node can fold a missing term into itself.
A slot = a correction factor f on how ONE unit reads ONE input (that unit sees f*x; every other node still sees x). Engine: `python wheel.py nodeslot` (any domain via FL.use)."""
import os, sys, json, math, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL, foldall as FA, patchfold as PF
OUT = os.path.join(HERE, 'cloud_runs/C449_nodeslot.json')

def slot_patch(unit, inp, f):
    def wrap(fn):
        def g(**kw):
            kw = dict(kw)
            if inp in kw and FL.isnum(kw[inp]): kw[inp] = kw[inp]*f
            return fn(**kw)
        return g
    return {unit: wrap}

def combine(slots):
    by = {}
    for s in slots: by.setdefault(s['unit'], []).append(s)
    def mk(ss):
        def wrap(fn):
            def g(**kw):
                kw = dict(kw)
                for s in ss:
                    if s['input'] in kw and FL.isnum(kw[s['input']]): kw[s['input']] = kw[s['input']]*s['factor']
                return fn(**kw)
            return g
        return wrap
    return {u: mk(ss) for u, ss in by.items()}

def pick(w):
    a, b = sorted((w['flo'], w['fhi']))
    if a <= 1 <= b: return 1.0
    return min(a*1.1, math.sqrt(a*b)) if a > 1 else max(b/1.1, math.sqrt(a*b))   # 10% inside the nearest edge (an edge value is fragile)

def eft_class(f):
    d = abs(math.log(abs(f))) if f and f > 0 else float('inf')
    return d, ('small correction' if d < 0.1 else ('O(1)' if d <= 1 else 'not a correction'))

def slot_for(key):
    c = FL.ctx(*FL.LEAD); u = key.split(':')[0]; tried = []
    for inp in FL.inputs(c, key):
        v0 = c['V'].get(inp)
        if not FL.isnum(v0) or v0 == 0 or FA.role(c, inp) in ('DATA', 'KNOB'): continue
        w = FL.window(c, key, inp, float(v0))
        if not w or w.get('discrete'): continue
        f = pick(w)
        if f == 1.0: continue
        S = PF.score(slot_patch(u, inp, f), {u})
        rec = dict(light=key, unit=u, input=inp, factor=f, window=[w['flo'], w['fhi']], fixed=S.get('fixed'), broke=S.get('broke'), F3=S.get('F3'), F4=S.get('F4'))
        tried.append(rec)
        if key in (S.get('fixed') or []) and not S.get('broke') and (S.get('F3') or 0) >= 0.9 and (S.get('F4') or 0) >= 0.8:
            d, cls = eft_class(f); rec.update(status='NODE-SLOT-FIX', eft_delta=d, eft_class=cls)
            cands = FL.lens(dict(discrete=False, flo=min(w['flo'], w['fhi']), fhi=max(w['flo'], w['fhi'])), FL.LEAD[0], c['V'].get('Vol', 1.0), maxc=3)
            rec['lens'] = [(cd['form'], round(cd['p_LE'], 2)) for cd in cands]
            rec['ticket'] = f"what term in {u}'s formula multiplies its reading of {inp} by a factor in [{min(w['flo'], w['fhi']):.3g}, {max(w['flo'], w['fhi']):.3g}]?"
            return rec, tried
    return dict(light=key, unit=u, status='NODE-SLOT-NONE'), tried

def joint(slots):
    cur = list(slots); log = []
    while cur:
        S = PF.score(combine(cur), {s['unit'] for s in cur})
        if not S.get('broke'): return cur, S, log
        worst = max(cur, key=lambda s: len(PF.score(slot_patch(s['unit'], s['input'], s['factor']), {s['unit']}).get('broke') or []) + (s['unit'] in {b.split(':')[0] for b in S['broke']}))
        log.append(dict(dropped=worst['light'], broke=S['broke'])); cur = [s for s in cur if s is not worst]
    return cur, dict(fixed=[], broke=[], net=0), log

def teeth():
    T = {}; c = FL.ctx(*FL.LEAD)
    if FL.DOMAIN is None:
        S = PF.score(slot_patch('U87', 'gs_m', 1.0), {'U87'}); T['T1'] = S.get('net') == 0 and not S.get('fixed') and not S.get('broke')
        S2 = PF.score(slot_patch('U87', 'gs_m', 0.2), {'U87'})
        T['T2'] = not any(b.split(':')[0] in ('U86', 'U45', 'U82') for b in (S2.get('broke') or [])) and 'U87:gauge_abs' in (S2.get('fixed') or [])
        T['T2_detail'] = S2
    return T

def run(keys=None):
    t0 = time.time(); c = FL.ctx(*FL.LEAD); T = teeth(); R = dict(teeth=T)
    if T and not all(v for k, v in T.items() if not k.endswith('detail')): R['stopped'] = 'teeth failed'; json.dump(R, open(OUT, 'w'), indent=1, default=str); return R
    keys = keys or sorted(FA.bad(c['L'])); res, tried = {}, {}
    for k in keys: res[k], tried[k] = slot_for(k)
    acc = [r for r in res.values() if r['status'] == 'NODE-SLOT-FIX']
    kept, S, log = joint(acc)
    R.update(slots=res, tried=tried, accepted=len(acc), joint_kept=[s['light'] for s in kept], joint_score=S, joint_log=log,
             lead_bad=len(FA.bad(c['L'])), seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='NODE_SLOT.md'):
    R = R or json.load(open(OUT))
    L = ["# Node slots (C449): each node folds its missing term into itself\n", f"Teeth {R['teeth']}; {R['seconds']} s. A slot = a factor on how ONE node reads ONE input; a requirement on that node's formula (KNOB until derived).\n",
         f"Accepted slots {R['accepted']} of {len(R['slots'])} failing lights; jointly kept {len(R['joint_kept'])}; joint score fixed {len(R['joint_score'].get('fixed', []))}, broke {R['joint_score'].get('broke')}.\n",
         "| light | status | input | factor | window | EFT size | lens (not evidence) |", "|---|---|---|---|---|---|---|"]
    for k, r in R['slots'].items():
        if r['status'] == 'NODE-SLOT-FIX':
            L.append(f"| {k} | SLOT | {r['input']} | {r['factor']:.3g} | [{min(r['window']):.3g}, {max(r['window']):.3g}] | {r['eft_delta']:.2f} ({r['eft_class']}) | {r['lens'][:2]} |")
        else: L.append(f"| {k} | NONE (needs a new input or mechanism) | | | | | |")
    L.append(f"\nJoint fold-back log: {R['joint_log'] or 'clean'}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    R = run(); print(R['teeth']); print(report(R) if 'stopped' not in R else R)
