"""C443 PATCHFOLD (PREREG_C443_PATCHFOLD): fold a candidate (derived) term into a unit and score it on the whole board.
Patch module: PATCH = {unit: wrap}, LABEL, SOURCE, KNOBS (list), SELFCHECK() -> bool. Engine: `python wheel.py foldpatch <patch.py> [...]`.
Scoring only: nothing enters live_board.py without its own lock."""
import os, sys, json, math, time, importlib.util, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL

def load(path):
    spec = importlib.util.spec_from_file_location(os.path.splitext(os.path.basename(path))[0], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def apply(c, patch):
    saved = {}
    for u, wrap in patch.items():
        n = c['units'][u]; w = c['B'].wheels[n]; saved[n] = w.fn; w.fn = wrap(w.fn)
    return saved

def restore(c, saved):
    for n, f in saved.items(): c['B'].wheels[n].fn = f

def board_with(gs, W0, patch):
    import wheel as WH
    c = FL.ctx(gs, W0); saved = apply(c, patch)
    try:
        try: L, _ = WH._lights(c['g'], c['d'])
        except Exception as e: return None, repr(e)[:150]
    finally: restore(c, saved)
    return {k: v for k, v in L.items() if k in c['L']}, None

def score(patch, units):
    c = FL.ctx(*FL.LEAD); L0 = c['L']; bad0 = {k for k, v in L0.items() if v in ('OUT', 'EDGE')}
    L, err = board_with(*FL.LEAD, patch)
    if L is None: return dict(error=err)
    bad = {k for k, v in L.items() if v in ('OUT', 'EDGE')}
    fixed, broke = sorted(bad0 - bad), sorted(bad - bad0)
    mine = sorted(k for k in L if k.split(':')[0] in units)
    vac = []
    for gs, W0 in FL.vacua():
        Lv, _ = board_with(gs, W0, patch)
        if Lv: vac.append(all(Lv.get(k) == 'IN' for k in fixed) if fixed else None)
    vf = [x for x in vac if x is not None]; F3 = sum(vf)/len(vf) if vf else None
    per = []
    for gs, W0 in ((FL.LEAD[0]*1.05, FL.LEAD[1]), (FL.LEAD[0]*0.95, FL.LEAD[1]), (FL.LEAD[0], FL.LEAD[1]*1.05), (FL.LEAD[0], FL.LEAD[1]*0.95)):
        Lp, _ = board_with(round(gs, 6), round(W0, 6), patch)
        if Lp and fixed: per.append(all(Lp.get(k) == 'IN' for k in fixed))
    F4 = sum(per)/len(per) if per else None
    return dict(fixed=fixed, broke=broke, net=len(bad) - len(bad0), unit_lights={k: L[k] for k in mine}, F3=F3, F4=F4)

def verdict(S, label, knobs):
    if 'error' in S: return 'REJECT (crash)'
    if S['fixed'] and not S['broke'] and (S['F3'] or 0) >= 0.9 and (S['F4'] or 0) >= 0.8: return f"ACCEPT-{label}" + ('-WITH-KNOB' if knobs else '')
    if S['fixed'] and S['net'] < 0: return 'PARTIAL'
    return 'REJECT'

def run(path):
    m = load(path); name = os.path.splitext(os.path.basename(path))[0]
    R = dict(patch=name, path=path, label=getattr(m, 'LABEL', '?'), source=getattr(m, 'SOURCE', '?'), knobs=list(getattr(m, 'KNOBS', [])))
    try: ok = bool(m.SELFCHECK())
    except Exception as e: ok = False; R['selfcheck_error'] = repr(e)[:150]
    R['selfcheck'] = ok
    if not ok: R['verdict'] = 'REFUSED (selfcheck failed)'
    else:
        S = score(m.PATCH, set(m.PATCH)); R.update(S); R['verdict'] = verdict(S, R['label'], R['knobs'])
    json.dump(R, open(os.path.join(HERE, f'cloud_runs/C443_patchfold_{name}.json'), 'w'), indent=1, default=str)
    line = f"- {name} [{R['label']}] {R['source']}: {R['verdict']}; fixed {R.get('fixed')}; broke {R.get('broke')}; vacua {R.get('F3')}; perturb {R.get('F4')}; knobs {R['knobs'] or 'none'}"
    open(os.path.join(HERE, 'PATCH_FOLD.md'), 'a').write(line + '\n'); return R

def teeth():
    T = {}; c = FL.ctx(*FL.LEAD)
    S = score({'U87': lambda f: f}, {'U87'}); T['T1'] = S.get('net') == 0 and not S.get('fixed') and not S.get('broke')
    tgt = next(k for k, v in sorted(c['L'].items()) if v == 'IN' and k.split(':')[0] not in ('U4',))
    u, lt = tgt.split(':', 1)
    S2 = score({u: (lambda f: (lambda **kw: dict(f(**kw), **{'light_' + lt: 2.0})))}, {u}); T['T2'] = tgt in S2.get('broke', []) and verdict(S2, 'X', []) == 'REJECT'
    class M: pass
    open('/tmp/_c443_bad.py', 'w').write("PATCH={'U87': lambda f: f}\nLABEL='X'\nSOURCE='t'\nKNOBS=[]\ndef SELFCHECK(): return False\n")
    T['T3'] = run('/tmp/_c443_bad.py')['verdict'].startswith('REFUSED')
    return T

if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['teeth']: print(teeth())
    else:
        for p in a: R = run(p); print(R['patch'], R['verdict'], R.get('fixed'), R.get('broke'))
