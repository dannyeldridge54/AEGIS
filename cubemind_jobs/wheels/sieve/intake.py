"""THE SIEVE - intake: the front door (SIEVE_DESIGN module 5). An instruction or an equation becomes a JSON spec; the sieve examines it,
locks it, controls it, attaches it as a rail (off), and filters it cheapest-first:
  F0 spec       : parse (sympy or a callable), resolve every symbol against the field's own names, unknowns stop it here
  LOCK          : the spec + its predictions are written as PREREG_C<n>_SIEVE_<name>.md (+ .sha256) and committed BEFORE any scoring
                  (or an existing lock is named and its sha verified)
  F1 control    : the spec's reference evaluation(s) and limits must hold; a two-way check against the node it re-roots is reported
  F2 one point  : rail off vs on at each candidate's fit of record - flips, score, objective
  F3 refit      : the whole field refit with the rail on (all dials at once; seconds) vs off
  F4 Fisher     : n_eff, chi2/dof, p, Laplace evidence difference
Then the examination report (attach points, overlap, new parameters, sensitivity) and the decision under the spec's locked rule.
Spec kinds: 'string' (re-roots a field string), 'observable' (a new light with a datum or a bound), 'unit' (replaces a unit function),
'data' (switches a data slot), 'master' (switches a master rail)."""
import os, sys, json, time, math, hashlib, re, subprocess, glob
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from sieve import core as CO, fit as FT, rails as RL
import wheel as WH
REPO = os.path.abspath(os.path.join(HERE, '..', 'dannyeldridge54', 'aegis')); RULES = os.path.join(REPO, 'field_tests', 'rules')
LIVE = ('quiver_onehost_lbu', 'quiver_onehost', 'quiver_onehost_bu', 'quiver_mirror')

def _compile(spec):
    """-> (fn, inputs, output) from 'equation' (sympy text 'lhs = rhs') or 'callable' ('module:function' + inputs)"""
    if spec.get('equation'):
        import sympy as sp
        lhs, rhs = [s.strip() for s in spec['equation'].split('=', 1)]
        expr = sp.sympify(rhs, locals={n: sp.Symbol(n) for n in re.findall(r'[A-Za-z_][A-Za-z_0-9]*', rhs)})
        ins = sorted(str(s) for s in expr.free_symbols); f = sp.lambdify([sp.Symbol(s) for s in ins], expr, 'math')
        return (lambda **kw: f(*[kw[i] for i in ins])), ins, lhs, str(expr)
    mod, fn = spec['callable'].split(':'); import importlib; F = getattr(importlib.import_module(mod), fn)
    return F, list(spec['inputs']), spec.get('output', fn), spec['callable']

def _next_c():
    ns = [int(m.group(1)) for f in glob.glob(os.path.join(RULES, 'PREREG_C*.md')) for m in [re.match(r'PREREG_C(\d+)', os.path.basename(f))] if m]
    return f'C{max(ns) + 1}'

def lock(spec):
    """write and commit the prereg before anything is scored; or verify a named existing lock"""
    if spec.get('existing_lock'):
        fs = glob.glob(os.path.join(RULES, f"PREREG_{spec['existing_lock']}_*.md")); fs = [f for f in fs if not f.endswith(('DEVIATIONS.md', 'RESULT.md'))]
        ok = bool(fs) and all(os.path.exists(f + '.sha256') and open(f + '.sha256').read().split()[0] == hashlib.sha256(open(f, 'rb').read()).hexdigest() for f in fs)
        return dict(id=spec['existing_lock'], files=[os.path.basename(f) for f in fs], verified=ok)
    if spec.get('dry'):   # tests: the lock is written to the scratch area, never committed
        d_ = os.path.join(HERE, 'cloud_runs', 'sieve_dry'); os.makedirs(d_, exist_ok=True); fn = os.path.join(d_, f"PREREG_DRY_{re.sub(r'[^A-Za-z0-9]+', '_', spec['name'])}.md")
        open(fn, 'w').write(json.dumps(spec, indent=1, default=str)); return dict(id='DRY', files=[fn], verified=True)
    cid = _next_c(); fn = os.path.join(RULES, f"PREREG_{cid}_SIEVE_{re.sub(r'[^A-Za-z0-9]+', '_', spec['name']).upper()}.md")
    body = [f"# PREREG {cid}: {spec['name']} (sieve intake, locked {time.strftime('%Y-%m-%d %H:%M')} CT, before any scoring)", '',
            f"**What:** {spec.get('what', '')}", '', '**Spec (canonical JSON, the hash covers it):**', '```json', json.dumps({k: v for k, v in spec.items() if k != 'callable_src'}, indent=1, sort_keys=True), '```', '',
            f"**Predictions (written by the author before scoring):** {spec.get('predictions', 'none stated - the sieve reports, it does not claim a prediction')}", '',
            '**Pipeline and thresholds (fixed by the sieve):** F0 symbols resolve; F1 every control within its tolerance; F2 rail off vs on at the fit of record; '
            'F3 refit with the rail on (LM, C281 rules) vs off; F4 Fisher (C281 thresholds). **Decision rule:** ' + spec.get('decide', 'report only; the rail stays off unless Danny switches it on'), '']
    open(fn, 'w').write('\n'.join(body)); sha = hashlib.sha256(open(fn, 'rb').read()).hexdigest(); open(fn + '.sha256', 'w').write(f'{sha}  {os.path.basename(fn)}\n')
    if spec.get('commit', True):
        subprocess.run(['git', 'add', fn, fn + '.sha256'], cwd=REPO, capture_output=True)
        subprocess.run(['git', 'commit', '-qm', f"PREREG {cid}: {spec['name']} (sieve intake, locked before scoring)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_014Gbsth7Kn7cRs6vXUNydr4"], cwd=REPO, capture_output=True)
        subprocess.run(['git', 'push', '-q', 'origin', 'cloud-C58-C60'], cwd=REPO, capture_output=True)
    return dict(id=cid, files=[os.path.basename(fn)], verified=True, sha=sha)

def _score_fn(spec, light):
    """observable: value -> {value, light_<name>, _light, _res} with the C281 residual (pull for a datum, softplus bound otherwise)"""
    from sieve import residuals as RS
    def f(x):
        o = {spec['output']: x, '_light': light}
        if 'datum' in spec:
            p = (x - spec['datum']['value'])/spec['datum']['sigma']; lv = 0.0 if abs(p) <= 2 else (1.0 if abs(p) <= 3 else 2.0)
            o.update({'light_' + light: lv, '_res': dict(kind='pull', residual=p, margin=RS.margin(abs(p), 'LtE', 2.0), pull=p)})
        else:
            b = spec['bound']; m = RS.margin(x, {'<=': 'LtE', '<': 'Lt', '>=': 'GtE', '>': 'Gt'}[b['op']], b['value']); lv = 0.0 if m <= 0 else 2.0
            o.update({'light_' + light: lv, '_res': dict(kind='bound', residual=RS.softplus(m/0.1), margin=m, pull=None)})
        return o
    return f

def examine(spec, core=None, cands=LIVE, log=print):
    core = core or CO.Core(); rep = dict(name=spec['name'], kind=spec['kind'], stages={}, started=time.strftime('%Y-%m-%d %H:%M'))
    # ---- F0: parse and resolve
    names = set()
    st0 = {c: json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{c}.json'))).get('state') or {} for c in cands}
    e0 = {c: core.evaluate(c, st0[c]) for c in cands}
    for c in cands: names |= set(e0[c]['values'])
    q = dict(name=spec['name'], kind=spec['kind'], what=spec.get('what', ''))
    if spec['kind'] in ('string', 'observable', 'unit'):
        try: fn, ins, out, txt = _compile(spec)
        except Exception as ex: rep['stages']['F0'] = dict(PASS=False, why=f'does not parse: {type(ex).__name__} {ex}'); return rep
        unknown = [i for i in ins if i not in names]
        rep['stages']['F0'] = dict(PASS=not unknown, inputs=ins, output=out, expression=txt, unknown=unknown)
        if unknown: rep['stages']['F0']['why'] = f'symbols not in the field: {unknown}'; return rep
        q.update(fn=fn, inputs=ins, target=spec.get('target', out))
        if spec['kind'] == 'observable': spec['output'] = out; q['score'] = _score_fn(spec, spec.get('light', out))
        if spec['kind'] == 'unit': q['node'] = spec['node']
    elif spec['kind'] == 'data':
        import regcache as RC; R = RC.load(); bad = [k for k in spec['options'] if k not in R]
        rep['stages']['F0'] = dict(PASS=not bad, slot=spec['slot'], options=spec['options'], missing_keys=bad)
        if bad: return rep
        RC.SLOTS.setdefault(spec['slot'], dict(active=None, options=spec['options'], what=spec.get('what', ''), src=spec.get('existing_lock', '')))
    elif spec['kind'] == 'master':
        rep['stages']['F0'] = dict(PASS=spec['rail'] in RL.MASTER, rail=spec['rail'], value=spec['value'])
        if spec['rail'] not in RL.MASTER: return rep
    # ---- LOCK before any scoring
    rep['lock'] = lock(spec)
    if not rep['lock']['verified']: rep['stages']['LOCK'] = dict(PASS=False, why='named lock missing or its sha does not match'); return rep
    # ---- F1: controls, limits, two-way
    if spec['kind'] in ('string', 'observable', 'unit'):
        ctl = []
        for t in spec.get('controls', []) + spec.get('limits', []):
            try: got = fn(**t['inputs']); got = got[t['key']] if isinstance(got, dict) else got; ok = abs(got - t['expect']) <= t.get('tol', 1e-9)*max(1, abs(t['expect']))
            except Exception as ex: got, ok = f'{type(ex).__name__} {ex}', False
            ctl.append(dict(inputs=t['inputs'], expect=t['expect'], got=got, ok=ok))
        two = {}
        if spec['kind'] == 'string':
            for c in cands:
                d, _ = core.dials(c, st0[c]); new = float(fn(**{i: d[i] for i in ins})); old = d.get(q['target'])
                two[c] = dict(current=old, new=new, rel_diff=(None if old in (None, 0) else (new - old)/abs(old)))
        rep['stages']['F1'] = dict(PASS=bool(ctl) and all(x['ok'] for x in ctl), controls=ctl, two_way=two, why=None if ctl else 'no control given - every spec needs one')
        if not rep['stages']['F1']['PASS']: return rep
        RL.EQUATIONS[spec['name']] = q; rail = {'equation:' + spec['name']: True}
    elif spec['kind'] == 'data': rail = {'data:' + spec['slot']: spec['on']}; rep['stages']['F1'] = dict(PASS=True, note='data rail: the registry entries are its control (source and date)')
    else: rail = {spec['rail']: spec['value']}; rep['stages']['F1'] = dict(PASS=True, note='master rail: the branch has its own control in controls.py')
    # ---- F2: one point, rail off vs on
    f2 = {}
    for c in cands:
        a, b = e0[c], core.evaluate(c, st0[c], rails=rail)
        flips = {k: (a['scored'].get(k), b['scored'].get(k)) for k in set(a['scored']) | set(b['scored']) if a['scored'].get(k) != b['scored'].get(k)}
        f2[c] = dict(score_off=a['score'], score_on=b['score'], flips=flips)
    rep['stages']['F2'] = dict(PASS=True, points=f2)
    # ---- F3 + F4: refit with the rail on vs off (all dials at once), Fisher, Laplace evidence
    f3 = {}
    for c in cands:
        off = FT.run(c, core, log=lambda *a: None)
        P = FT.Problem(core, c, st0[c]); P.eval_raw = P.eval
        def ev_on(u, P=P):
            key = ('on',) + tuple(np.round(u, 12))
            if key in P.cache: return P.cache[key]
            e = core.evaluate(c, P.to_state(u), rails=rail); P.nevals += 1
            r, names, cond = [], [], {}
            for k in sorted(e['scored']):
                if k.startswith('CRASH'): r.append(1e3); names.append(k); continue
                x = e['residuals'].get(k)
                if x is None: continue
                if x['kind'] == 'condition': cond[k] = x['margin']; continue
                r.append(x['residual']); names.append(k)
            o = dict(r=np.array(r, float), names=names, cond=cond, score=e['score'], lights=e['scored'], kinds={k: e['residuals'][k]['kind'] for k in names if k in e['residuals']})
            P.cache[key] = o; return o
        P.eval = ev_on; u0 = P.to_u(st0[c]); evs = P.eval(u0)
        u, ev, J, hist = FT.lm(P, u0, log=lambda *a: None)
        if not (FT.phi(ev) < FT.phi(evs) and ev['score'] <= evs['score']): u, ev = u0, evs; J = FT.jacobian(P, u, ev)
        FI = FT.fisher(P, u, ev, J)
        def logZ(fi, ph): ld = sum(math.log(max(l, 1e-12)) for l in fi['eig']); return -0.5*ph - 0.5*ld
        f3[c] = dict(off=dict(score=off['end']['score'], phi=off['end']['phi'], n_eff=off['fisher']['n_eff'], chi2_dof=off['fisher']['chi2_dof'], p=off['fisher']['p_value']),
                     on=dict(score=ev['score'], phi=FT.phi(ev), n_eff=FI['n_eff'], chi2_dof=FI['chi2_dof'], p=FI['p_value']),
                     dlogZ=logZ(FI, FT.phi(ev)) - logZ(off['fisher'], off['end']['phi']), not_in_on=sorted(k for k, v in ev['lights'].items() if v != 'IN'))
    rep['stages']['F3_F4'] = dict(PASS=True, refit=f3)
    # ---- F5 (C344, Danny 17:10 - one engine for any equation): with the rail on, every light still not IN is stepped: place -> twist -> connect -> contain
    try:
        from sieve import stepper as SP
        f5 = {}; SP.RAILS = dict(rail); _cand0 = SP.CAND
        for c in cands[:1]:
            SP.CAND = c
            base = SP.evaluate(core, st0[c], cand=c)
            for l in [k for k in base['scored'] if base['lights'].get(k) != 'IN'][:6]:
                pl = SP.place(core, st0[c], base, l)
                if not pl: f5[l] = 'nothing on the board moves it'; continue
                tw, x = SP.twist(core, st0[c], base, l, pl, rounds=3)
                f5[l] = dict(placed=len(pl), closed=tw['closed'], factors=tw['factors'], connect=SP.connect(core, st0[c], base, l, x) if tw['closed'] else None)
        rep['stages']['F5_step'] = dict(PASS=True, lead=cands[0], lights=f5)
    except Exception as ex: rep['stages']['F5_step'] = dict(PASS=False, error=f'{type(ex).__name__}: {ex}')
    finally:
        try: SP.RAILS = {}; SP.CAND = _cand0
        except Exception: pass
    # ---- examination summary and the decision under the locked rule
    better = [c for c in cands if f3[c]['on']['score'] < f3[c]['off']['score'] or (f3[c]['on']['score'] == f3[c]['off']['score'] and f3[c]['on']['phi'] < f3[c]['off']['phi'] - 1e-9)]
    worse = [c for c in cands if f3[c]['on']['score'] > f3[c]['off']['score']]
    rep['examination'] = dict(attach=q.get('target') or spec.get('slot') or spec.get('rail'), inputs=q.get('inputs'), better_on=better, worse_on=worse,
                              flips_at_fit={c: f2[c]['flips'] for c in cands if f2[c]['flips']})
    rep['finished'] = time.strftime('%Y-%m-%d %H:%M')
    fn_ = os.path.join(HERE, 'cloud_runs', 'sieve_dry', 'RESULT_' + spec['name'] + '.md') if spec.get('dry') else os.path.join(RULES, f"PREREG_{rep['lock']['id']}_SIEVE_RESULT_{re.sub(r'[^A-Za-z0-9]+', '_', spec['name']).upper()}.md")
    open(fn_, 'w').write(report_text(rep)); rep['result_file'] = os.path.basename(fn_)
    return rep

def report_text(rep):
    L = [f"# Sieve result: {rep['name']} ({rep['kind']}), lock {rep.get('lock', {}).get('id')}", '']
    for s, x in rep['stages'].items():
        L.append(f"- **{s}**: {'PASS' if x.get('PASS') else 'STOP'} {('- ' + str(x.get('why'))) if x.get('why') else ''}")
    if 'F2' in rep['stages']:
        L += ['', '| candidate | score off | score on (one point) | flips |', '|---|---|---|---|']
        for c, x in rep['stages']['F2']['points'].items(): L.append(f"| {c} | {x['score_off']} | {x['score_on']} | {x['flips'] or '-'} |")
    if 'F3_F4' in rep['stages']:
        L += ['', '| candidate | refit off: score / Φ / n_eff / χ²/dof | refit on: score / Φ / n_eff / χ²/dof | Δ log Z (Laplace) | not IN with the rail on |', '|---|---|---|---|---|']
        for c, x in rep['stages']['F3_F4']['refit'].items():
            a, b = x['off'], x['on']; L.append(f"| {c} | {a['score']} / {a['phi']:.4g} / {a['n_eff']} / {a['chi2_dof']:.3g} | {b['score']} / {b['phi']:.4g} / {b['n_eff']} / {b['chi2_dof']:.3g} | {x['dlogZ']:+.3g} | {x['not_in_on'] or '-'} |")
    if 'examination' in rep: L += ['', f"**Examination:** {json.dumps(rep['examination'], default=str)}"]
    return '\n'.join(L) + '\n'

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); import machine_lock as ML
    with ML.hold('sieve.intake ' + spec['name']): r = examine(spec)
    print(report_text(r)); json.dump(r, open(os.path.join(HERE, 'cloud_runs', f"SIEVE_INTAKE_{re.sub(r'[^A-Za-z0-9]+', '_', spec['name'])}.json"), 'w'), indent=1, default=str)
