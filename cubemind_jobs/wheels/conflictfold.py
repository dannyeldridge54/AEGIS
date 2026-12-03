"""C438 CONFLICTFOLD (PREREG_C438_CONFLICTFOLD): the C437 fold loop applied to every conflict point.
A conflict = a value that turns light T IN but breaks set B. Compile S = {T} u B, fold each broken light at the fix point, lens/fit/perturb/board the repair, fold back.
Engine: `python wheel.py foldconflict`. Labels: nothing DERIVED; repairs are requirements."""
import os, sys, json, math, time, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL
OUT = os.path.join(HERE, 'cloud_runs/C438_conflictfold.json')

def board(overs):
    """full spin with several overrides (dials or producer outputs); returns net / broke / fixed against the lead"""
    import wheel as WH
    c = FL.ctx(*FL.LEAD); B = c['B']; base = {k for k, v in c['L'].items() if v in ('OUT', 'EDGE')}
    d = dict(c['d']); saved = {}
    for inp, val in overs.items():
        p = c['prod'].get(inp)
        if p:
            n = c['units'][p]; w = B.wheels[n]; saved.setdefault(n, w.fn)
            w.fn = (lambda f, inp, val: (lambda **kw: dict(f(**kw), **{inp: val})))(w.fn, inp, val)
        else: d[inp] = val
    try:
        try: L, _ = WH._lights(c['g'], d)
        except Exception as e: return dict(net=None, broke=[], fixed=[], crash=repr(e)[:120])
    finally:
        for n, f in saved.items(): B.wheels[n].fn = f
    now = {k for k, v in L.items() if k in c['L'] and v in ('OUT', 'EDGE')}
    return dict(net=len(now) - len(base), broke=sorted(now - base), fixed=sorted(base - now))

def fix_points(v0, lo, hi):
    a, b = sorted((abs(lo), abs(hi))); s = 1 if v0 > 0 else -1; edge = 1e3*abs(v0); low = 1e-3*abs(v0)
    if b >= 0.99*edge: return [s*a*1.1, s*a*3, s*a*10]            # one-sided upward: bounded at a
    if a <= 1.01*low: return [s*b/1.1, s*b/3, s*b/10]             # one-sided downward: bounded at b
    return [s*a, s*math.sqrt(a*b), s*b]

DATA_ROLES = {'registry', 'constant', 'target'}
GEO_NAMES = {'chi', 'h11', 'h21', 'N_O3'}
def role(c, j):
    r = str(c['where'].get(j, 'dial'))
    return 'DATA' if r in DATA_ROLES else ('GEOMETRY' if (r == 'geometry' or j in GEO_NAMES) else 'DIAL')

def repair_light(b, fix, S, depth=0):
    """fold one broken light b with the conflict's fix applied; returns repairs with lens/fit/perturb/board"""
    c = FL.ctx(*FL.LEAD); out = dict(light=b, repairs=[], mechanism=[])
    ins = [i for i in FL.inputs(c, b) if FL.isnum(c['V'].get(i)) and i not in fix]
    if FL.call(c, b, fix) == 'IN': out['already_IN_node_local'] = True
    for j in ins:
        w = FL.window(c, b, j, float(c['V'][j]), fix)
        if not w: continue
        if w.get('discrete'): out['mechanism'].append(dict(input=j, v0=w['v0'], needed=w['needed'])); continue
        cands = FL.lens(w, FL.LEAD[0], c['V'].get('Vol', 1.0))
        for cd in cands:
            F = FL.fit(b, j, cd, fix); P = FL.perturb(b, j, cd, fix)
            val = c['V'][j]*cd['value']; Bd = board(dict(fix, **{j: val}))
            ok_S = Bd['net'] is not None and all(x in Bd['fixed'] for x in S if x in {k for k, v in c['L'].items() if v in ('OUT', 'EDGE')})
            rec = dict(role=role(c, j), input=j, v0=w['v0'], factor=[w['flo'], w['fhi']], form=cd['form'], value=cd['value'], p_LE=cd['p_LE'], fit=F, perturb=P, board=Bd,
                       all_S_fixed=ok_S, new_broken=[x for x in Bd['broke'] if x not in S])
            out['repairs'].append(rec)
            T = S[0]; clean = F['ok'] and P['robust'] and Bd['net'] is not None and b not in Bd['broke'] and T in Bd['fixed'] and not rec['new_broken']
            if clean and rec['role'] == 'DIAL': out['joint_fix'] = rec; return out
            if clean and rec['role'] == 'GEOMETRY': out.setdefault('geometry_change', rec)
            if clean and rec['role'] == 'DATA': out.setdefault('data_would_move', rec)
        if out['repairs'] and not out.get('first_window'): out['first_window'] = dict(input=j, factor=[w['flo'], w['fhi']])
    if not out['repairs'] and not out['mechanism'] and depth < 2:   # fold upstream: inputs produced by another unit
        for j in ins:
            p = c['prod'].get(j)
            if p and p != b.split(':')[0]:
                out.setdefault('upstream', []).append(dict(input=j, producer=p))
    return out

def fold_conflict(T, i, v0, lo, hi, B, rounds=3):
    S = [T] + list(B); hist = []
    for rnd in range(rounds):
        res = []
        for fv in fix_points(v0, lo, hi):
            fix = {i: fv}; base = board(fix); rr = dict(fix_value=fv, factor=fv/v0, board=base, lights={})
            for b in [x for x in S if x != T and x in base['broke']]:
                rr['lights'][b] = repair_light(b, fix, S)
            res.append(rr)
        hist.append(dict(round=rnd, S=list(S), points=res))
        joint = [(r, b) for r in res for b, x in r['lights'].items() if x.get('joint_fix')]
        new = sorted({nb for r in res for x in r['lights'].values() for rep in x['repairs'] for nb in rep['new_broken'] if rep['fit']['ok'] and rep['perturb']['robust']} - set(S))
        if joint or not new: break
        S += new[:4]   # fold back: the newly broken lights join the compiled set
    last = hist[-1]['points']
    blockers = sorted({b for r in last for b, x in r['lights'].items() if not x['repairs'] and not x['mechanism']})
    repaired = sorted({b for r in last for b, x in r['lights'].items() if x.get('joint_fix')})
    mech = sorted({b for r in last for b, x in r['lights'].items() if x['mechanism'] and not x.get('joint_fix')})
    geo = sorted({b for r in last for b, x in r['lights'].items() if x.get('geometry_change') and not x.get('joint_fix')})
    broken_all = sorted({b for r in last for b in r['lights']})
    if broken_all and set(repaired) >= set(broken_all): st = 'JOINT-FIX'
    elif blockers: st = 'PROVEN-CONFLICT'
    elif repaired: st = 'PARTIAL'
    elif mech: st = 'MECHANISM'
    elif geo: st = 'GEOMETRY-CHANGE'
    else: st = 'NO-JOINT-FORM'
    return dict(target=T, input=i, v0=v0, window=[lo, hi], status=st, blockers=blockers, repaired=repaired, mechanism=mech, geometry=geo, history=hist)

def teeth(conf):
    c = FL.ctx(*FL.LEAD); T = {}
    idn = board({i: c['V'][i] for i in ('gs_m', 'm32', 'w0_thread')})
    T['T1'] = idn['net'] == 0 and not idn['fixed'] and not idn['broke']
    rep = []
    for k, x in conf: rep.append(sorted(board({x['input']: c['V'][x['input']]*x['value']})['broke']) == sorted(x['board']['broke']))
    T['T2'] = all(rep) and bool(rep); T['T2_detail'] = rep
    return T

def conflicts():
    R = json.load(open(FL.OUT))['lights']; out = []
    for k, r in R.items():
        if r['status'] != 'CONFLICT': continue
        x = next(x for x in r['log'] if x.get('status') == 'CONFLICT')
        w = next(y for y in r['log'] if y.get('step') == 'FOLD' and y.get('input') == x['input'] and y.get('window'))
        out.append((k, dict(x, window=w['window'], v0=w['v0'])))
    return out

def run():
    t0 = time.time(); conf = conflicts(); T = teeth(conf); R = dict(teeth=T, conflicts={})
    if not (T['T1'] and T['T2']): R['stopped'] = 'teeth failed'; json.dump(R, open(OUT, 'w'), indent=1, default=str); return R
    for k, x in conf:
        R['conflicts'][k] = fold_conflict(k, x['input'], x['v0'], x['window'][0], x['window'][1], x['board']['broke'])
    R['seconds'] = round(time.time() - t0, 1); json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='CONFLICT_FOLD.md'):
    R = R or json.load(open(OUT)); L = ["# Conflict fold (C438): every conflict compiled and folded\n", f"Teeth {R['teeth']}; {R.get('seconds')} s. Repairs are requirements, never derivations.\n"]
    for k, r in R.get('conflicts', {}).items():
        L.append(f"## {k}: {r['input']} (lead {r['v0']:.3g}) window [{r['window'][0]:.3g}, {r['window'][1]:.3g}] -> **{r['status']}**")
        L.append(f"- blockers: {r['blockers'] or '-'}; repaired: {r['repaired'] or '-'}; mechanism-only: {r['mechanism'] or '-'}; geometry-change: {r.get('geometry') or '-'}; rounds {len(r['history'])}; compiled set {r['history'][-1]['S']}")
        for p in r['history'][-1]['points']:
            L.append(f"  - fix {r['input']} = {p['fix_value']:.3g} (x{p['factor']:.3g}): board broke {p['board']['broke']}")
            for b, x in p['lights'].items():
                if x.get('joint_fix'):
                    j = x['joint_fix']; L.append(f"    - {b}: JOINT REPAIR {j['input']} x {j['form']} (={j['value']:.3g}, p_LE {j['p_LE']:.2f}), fit {j['fit']['frac']:.2f}, robust {j['perturb']['frac']:.2f}, board net {j['board']['net']:+d}")
                elif x.get('geometry_change'):
                    j = x['geometry_change']; L.append(f"    - {b}: GEOMETRY-CHANGE only: {j['input']} x {j['form']} (= {j['value']:.3g}) - a different construction")
                elif x['repairs']:
                    best = min(x['repairs'], key=lambda z: (len(z['new_broken']), -z['fit']['frac']))
                    dm = f" (data would have to move: {x['data_would_move']['input']} x {x['data_would_move']['form']})" if x.get('data_would_move') else ''
                    L.append(f"    - {b}: windows found, no clean repair{dm}; best {best['input']} [{best['role']}] x [{best['factor'][0]:.3g}, {best['factor'][1]:.3g}] breaks {best['new_broken'] or 'none'} (fit {best['fit']['frac']:.2f})")
                elif x['mechanism']: L.append(f"    - {b}: only switches: {[(m['input'], m['needed']) for m in x['mechanism']]}")
                else: L.append(f"    - {b}: BLOCKER - no input of its own unit repairs it at this fix point{'; upstream ' + str(x.get('upstream')) if x.get('upstream') else ''}")
    from collections import Counter
    L.append('\nStatus counts: ' + str(dict(Counter(r['status'] for r in R.get('conflicts', {}).values()))))
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    if sys.argv[1:] == ['report']: print(report())
    else: R = run(); print(R['teeth']); print(report(R))
