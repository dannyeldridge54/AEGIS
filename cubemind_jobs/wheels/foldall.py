"""C439 FOLDALL (PREREG_C439_FOLDALL): grab -> fold -> press -> accept -> fold back, until a round accepts nothing.
Builds the REQUIREMENT STATE (smallest move set the theory would have to deliver). The lead stays the derived board.
Engine: `python wheel.py foldall` (this stage) or `python wheel.py foldall full` (foldloop -> foldconflict -> foldall)."""
import os, sys, json, math, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL
OUT = os.path.join(HERE, 'cloud_runs/C439_foldall.json')
DATA_ROLES = {'registry', 'constant', 'target'}
GEO_NAMES = {'chi', 'h11', 'h21', 'N_O3'}

def role(c, j):
    r = str(c['where'].get(j, 'dial'))
    if j.startswith('knob_') or 'knob' in j or r == 'knob': return 'KNOB'
    return 'DATA' if r in DATA_ROLES else ('GEOMETRY' if (r == 'geometry' or j in GEO_NAMES) else 'DIAL')

def spin_state(state):
    """full board under overrides; returns (lights restricted to the lead's keys, values)"""
    import wheel as WH
    c = FL.ctx(*FL.LEAD); B = c['B']; d = dict(c['d']); saved = {}
    for inp, val in state.items():
        p = c['prod'].get(inp)
        if p:
            n = c['units'][p]; w = B.wheels[n]; saved.setdefault(n, w.fn)
            w.fn = (lambda f, inp, val: (lambda **kw: dict(f(**kw), **{inp: val})))(w.fn, inp, val)
        else: d[inp] = val
    try:
        try:
            L, _ = FL.lights(c, d); V = dict(B.spin()['values'])
        except Exception as e: return None, None
    finally:
        for n, f in saved.items(): B.wheels[n].fn = f
    return {k: v for k, v in L.items() if k in c['L']}, V

def bad(L): return {k for k, v in L.items() if v in ('OUT', 'EDGE')}

def candidates(state, L, V):
    c0 = FL.ctx(*FL.LEAD); c = dict(c0, V=V); out = {}
    for f in sorted(bad(L)):
        for j in FL.inputs(c, f):
            v0 = V.get(j)
            if not FL.isnum(v0): continue
            rl = role(c0, j)
            if rl in ('DATA', 'KNOB'): continue
            w = FL.window(c, f, j, float(v0))
            if not w: continue
            if w.get('discrete'): val = w['needed']
            else:
                lo, hi = sorted((abs(w['lo']), abs(w['hi']))); s = 1 if v0 > 0 else -1
                if abs(v0) < lo: val = s*min(lo*1.1, hi)
                elif abs(v0) > hi: val = s*max(hi/1.1, lo)
                else: continue
            key = (j, round(float(val), 12))
            out.setdefault(key, dict(input=j, value=float(val), v0=float(v0), role=rl, discrete=bool(w.get('discrete')), for_lights=[]))['for_lights'].append(f)
    return list(out.values())

def press(state, L0):
    B0 = bad(L0); IN0 = {k for k, v in FL.ctx(*FL.LEAD)['L'].items() if v == 'IN'}; _, V = spin_state(state)
    cands = candidates(state, L0, V); res = []
    for m in cands:
        L, _ = spin_state(dict(state, **{m['input']: m['value']}))
        if L is None: continue
        b = bad(L); m.update(net=len(b) - len(B0), fixed=sorted(B0 - b), broke=sorted(b - B0), broke_IN=sorted(IN0 & (b - B0)),
                            lnf=abs(math.log(abs(m['value']/m['v0']))) if m['v0'] and m['value'] and m['value']/m['v0'] > 0 else 9.0)
        res.append(m)
    res.sort(key=lambda m: (m['net'], len(m['broke']), m['lnf']))
    accepted = []; cur = dict(state); Lc = L0
    for m in res:
        if m['net'] >= 0 or m['broke_IN']: continue   # broke_IN = lead-IN lights broken
        trial = dict(cur, **{m['input']: m['value']}); Lt, _ = spin_state(trial)
        if Lt is None: continue
        if len(bad(Lt)) < len(bad(Lc)) and not (IN0 & (bad(Lt) - bad(Lc))):
            traded = sorted(bad(Lt) - bad(Lc)); cur = trial; Lc = Lt; accepted.append(dict(m, joint_bad_after=len(bad(Lt)), traded=traded))
    return cur, Lc, accepted, res

def foldall(state=None, rounds=8):
    state = dict(state or {}); L, _ = spin_state(state); hist = []
    for r in range(rounds):
        new, Ln, acc, tried = press(state, L)
        hist.append(dict(round=r, start_bad=len(bad(L)), accepted=[{k: v for k, v in a.items() if k != 'broke_IN'} for a in acc], n_tried=len(tried),
                         best_rejected=[dict(input=m['input'], value=m['value'], net=m['net'], broke=m['broke'][:6], fixed=m['fixed'][:6]) for m in tried if m not in acc][:8]))
        if not acc: break
        state, L = new, Ln
    return state, L, hist

def teeth():
    c = FL.ctx(*FL.LEAD); T = {}
    L, _ = spin_state({}); T['T1'] = L == {k: v for k, v in c['L'].items()}
    if FL.DOMAIN is not None: T['T2'] = True; T['T2_detail'] = 'UFE-only planted test; packs use domainrun.pack_teeth'; return T
    sp = c['V']['seq_power']; st0 = {'seq_power': sp/(2*math.pi)}; L0, _ = spin_state(st0)
    T['T2_planted_breaks'] = L0.get('U12h:higgs_tanb')
    st, Lf, h = foldall(st0, rounds=3)
    T['T2'] = L0.get('U12h:higgs_tanb') != 'IN' and Lf.get('U12h:higgs_tanb') == 'IN'
    T['T2_detail'] = dict(final_state=st, rounds=len(h))
    return T

def run():
    t0 = time.time(); c = FL.ctx(*FL.LEAD); T = teeth(); R = dict(teeth=T)
    if not (T['T1'] and T['T2']): R['stopped'] = 'teeth failed'; json.dump(R, open(OUT, 'w'), indent=1, default=str); return R
    state, L, hist = foldall({})
    T['T3'] = all(role(c, k) not in ('KNOB', 'DATA') for k in state)
    lens = {}
    for k, v in state.items():
        v0 = c['V'].get(k)
        if FL.isnum(v0) and v0 and v/v0 > 0 and not float(v0).is_integer():
            f = v/v0; cands = FL.lens(dict(discrete=False, flo=f/1.05, fhi=f*1.05), FL.LEAD[0], c['V'].get('Vol', 1.0), maxc=3)
            lens[k] = [(cd['form'], round(cd['p_LE'], 2)) for cd in cands]
    residue = sorted(bad(L)); base_bad = sorted(bad(c['L']))
    R.update(state=state, roles={k: role(c, k) for k in state}, lead_values={k: c['V'].get(k) for k in state}, lens=lens, history=hist,
             lead_bad=len(base_bad), final_bad=len(residue), fixed=sorted(set(base_bad) - set(residue)), residue=residue,
             final_lights={k: L[k] for k in residue}, seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='FOLD_ALL.md'):
    R = R or json.load(open(OUT))
    L = ["# Fold all (C439): the requirement state\n", f"Teeth {R['teeth']}", f"Lead OUT+EDGE {R.get('lead_bad')} -> requirement state {R.get('final_bad')} after {len(R.get('history', []))} rounds ({R.get('seconds')} s).",
         "Every move is something the theory must deliver (a requirement), never a derivation. The lead board is unchanged.\n",
         "| move | role | lead value | required | factor | lights it serves | lens proposals (not evidence) |", "|---|---|---|---|---|---|---|"]
    acc = [a for h in R.get('history', []) for a in h['accepted']]
    for a in acc:
        f = a['value']/a['v0'] if a['v0'] else float('nan')
        L.append(f"| {a['input']} | {R['roles'].get(a['input'])} | {a['v0']:.4g} | {a['value']:.4g} | {f:.3g} | {', '.join(a['fixed'][:6])} | {R['lens'].get(a['input'], '-')} |")
    L.append(f"\n**Fixed by the state ({len(R.get('fixed', []))}):** {', '.join(R.get('fixed', []))}")
    L.append(f"\n**Residue ({len(R.get('residue', []))}) - irreducible under single-move presses:** {', '.join(R.get('residue', []))}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['full']:
        import subprocess
        for m in ('foldloop.py', 'conflictfold.py'): subprocess.run([sys.executable, os.path.join(HERE, m)])
        R = run(); print(report(R))
        subprocess.run([sys.executable, os.path.join(HERE, 'pairpress.py')])
        subprocess.run([sys.executable, '-c', "import eft_stage as E; E.run(out='cloud_runs/C441_eft.json'); E.report(fn='cloud_runs/C441_eft.json', md='EFT_STAGE_C441.md')"], cwd=HERE)
        for m in ('simplifold.py', 'cubefold.py', 'nodeslot.py', 'nodeweb.py'): subprocess.run([sys.executable, os.path.join(HERE, m)])
        sys.exit(0)
    if a == ['report']: print(report())
    else: R = run(); print(R['teeth']); print(report(R) if 'stopped' not in R else R)
