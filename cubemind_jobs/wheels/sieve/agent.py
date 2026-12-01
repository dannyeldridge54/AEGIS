"""THE SIEVE - agent interface (SIEVE_MASTER_PLAN section 5). One JSON request in, one JSON answer out, for a person or an AI agent.
  python -m sieve.agent '{"verb": "examine", "text": "n_s = 1 - 5/(4(N+0.625))"}'
  python -m sieve.agent --text "zeta(s) = 0"            (quick paste = examine)
  python -m sieve.agent --serve                          (JSON lines on stdin; keeps everything warm: answers in ms)
Answer: {"ok": true, "result": ...} or {"ok": false, "error": "plain words"}. Verbs: pattern cipher examine fit compare dissect explain explore ufe query timeline solve status run."""
import os, sys, json, time, traceback
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
os.environ.setdefault('WHEEL_NORECORD', '1')
_W = {}
def _core():
    if 'core' not in _W:
        from sieve import core as CO; _W['core'] = CO.Core()
    return _W['core']
def _dissect(cand):
    if cand not in _W.setdefault('dis', {}):
        from sieve import dissect as DS; _W['dis'][cand] = DS.dissect_ufe(cand, _core())
    return _W['dis'][cand]
def _jsonable(x):
    import numpy as np
    if isinstance(x, dict): return {str(k): _jsonable(v) for k, v in x.items() if k != '_S'}
    if isinstance(x, (list, tuple)): return [_jsonable(v) for v in x]
    if isinstance(x, (np.floating, np.integer)): return x.item()
    if isinstance(x, (str, int, float, bool)) or x is None: return x
    return str(x)

def examine(req):
    from sieve import equation_system as EQ, lenses as LS, exprtree as XT
    eqs = EQ.parse(req['text']); ufe_names = set(_core().evaluate('quiver_onehost_lbu', None)['values']) if req.get('ufe', True) else None
    out = []
    for e in eqs:
        d = dict(text=e['text'], lhs=str(e['lhs']), relation=e['rel'], rhs=None if e['rhs'] is None else str(e['rhs']), symbols=EQ.symbols(e), functions=EQ.functions(e),
                 classes=EQ.classify(e), solved=EQ.solve(e, req.get('solve_for')), ufe_symbols=EQ.ufe_match(e, ufe_names), lenses=LS.match(e['text'] + ' ' + ' '.join(EQ.functions(e))))
        d['structure'] = XT.render(EQ.dissect(e, req.get('values')), max_depth=req.get('depth', 4))
        if req.get('generic', True): d['generic_probes'] = LS.generic(e)
        d['ufe_shape_matches'] = _cross_match(e) if req.get('cross', True) else []
        out.append(d)
    return out

def _cross_match(e):
    """P6: compare the pasted equation's shape with every UFE expression shape (lead candidate)"""
    from sieve import equation_system as EQ, exprtree as XT
    D = _dissect('quiver_onehost_lbu'); side = e['rhs'] if e['rhs'] is not None else e['lhs']
    sig = XT.signature(XT.from_sympy(side, {}, 6))
    if sig.count('(') < 2: return []   # a bare call or a single operation matches everything: not a pattern
    hits = [k for k, s in D['signatures'].items() if s == sig]
    return hits[:12]

def fit(req):
    from sieve import datafit as DF; return DF.fit(req['text'], req['data'], req.get('params0'), req.get('sigma'), req.get('target'))
def compare(req):
    from sieve import datafit as DF; return DF.compare(req['texts'], req['data'], req.get('sigma'), req.get('params0'))
def dissect(req):
    from sieve import exprtree as XT
    cand = req.get('cand', 'quiver_onehost_lbu')
    if req.get('text'):
        from sieve import equation_system as EQ
        return [XT.render(EQ.dissect(e, req.get('values'), req.get('depth', 8))) for e in EQ.parse(req['text'])]
    D = _dissect(cand); node = req.get('node')
    if node and node in D['terms']: return dict(node=node, tree=XT.render(D['terms'][node], max_depth=req.get('depth', 8)))
    if node: return dict(node=node, children=[k for k, v in D['nodes'].items() if v.get('parent') == node])
    return dict(layers={k: sum(1 for v in D['nodes'].values() if v['layer'] == k) for k in ('field', 'ring', 'sector', 'unit', 'quantity')}, patterns=D['patterns'], seconds=D['seconds'])
def explain(req):
    from sieve import dissect as DS; return DS.explain(_dissect(req.get('cand', 'quiver_onehost_lbu')), req['node'])
def explore(req):
    from sieve import lenses as LS
    if req.get('lens'): return LS.PRIZE[req['lens']](**req.get('options', {}))
    from sieve import equation_system as EQ
    out = []
    for e in EQ.parse(req['text']):
        out += LS.generic(e)
        for k in LS.match(e['text'] + ' ' + ' '.join(EQ.functions(e))): out += LS.PRIZE[k](**req.get('options', {}).get(k, {}))
    return out
def ufe(req):
    from sieve import intake as IN; return IN.examine(req['spec'], _core())
def query(req):
    D = _dissect(req.get('cand', 'quiver_onehost_lbu')); w, n = req['what'], req['name']
    if w == 'holds': return D['light_dials'].get(n) or __import__('sieve.dissect', fromlist=['x']).sensitivity(D, n)
    if w == 'moves': return D['dial_moves'].get(n, {})
    if w == 'rail':
        import wheel as WH; from sieve import rails as RL; return RL.describe(WH.CFG['candidates'][req.get('cand', 'quiver_onehost_lbu')]['field']['master'])
    raise ValueError("query 'what' must be holds, moves or rail")
def timeline(req): return _dissect(req.get('cand', 'quiver_onehost_lbu'))['timeline']
def solve(req):
    from sieve import pack as PK; return PK.solve(req['pack'], **req.get('options', {}))
def status(req):
    st = dict(time=time.strftime('%Y-%m-%d %H:%M'))
    lg = os.path.join(HERE, 'cloud_runs', 'SIEVE_LOG.md')
    if os.path.exists(lg): st['last_cycle'] = open(lg).read().strip().split('\n## ')[-1][:1500]
    p = os.path.join(HERE, 'cloud_runs', 'SIEVE_PARITY.json')
    if os.path.exists(p): P = json.load(open(p)); st['parity'] = dict(PASS=P.get('PASS'), SIGN=P.get('SIGN_PASS'))
    t = os.path.join(HERE, 'cloud_runs', 'SIEVE_TESTS.json')
    if os.path.exists(t): st['tests'] = json.load(open(t)).get('summary')
    return st
def pattern(req):
    from sieve import patterns as PT
    if 'terms' in req: return PT.sequence(req['terms'], req.get('next', 5))
    if 'value' in req: return PT.constant(req['value'], req.get('digits', 15))
    raise ValueError("pattern needs 'terms' (a list of integers) or 'value' (a number as text)")
def cipher(req):
    from sieve import patterns as PT; return PT.cipher(req['text'])
def lens(req):
    from sieve import lens as LN
    o = LN.run(req.get('cand', 'quiver_onehost_lbu'), write=False)
    if req.get('name'): o['cells'] = [c for c in o['cells'] if req['name'] in c['lens']]
    return o
def run(req):
    res = []
    for step in req['steps']:
        a = handle(step); res.append(a)
        if not a['ok'] and not req.get('continue'): break
    return res

VERBS = dict(lens=lens, pattern=pattern, cipher=cipher, examine=examine, fit=fit, compare=compare, dissect=dissect, explain=explain, explore=explore, ufe=ufe, query=query, timeline=timeline, solve=solve, status=status, run=run)
def handle(req):
    try:
        if isinstance(req, str): req = json.loads(req)
        v = req.get('verb')
        if v not in VERBS: return dict(ok=False, error=f"unknown verb {v!r}; verbs: {', '.join(VERBS)}")
        return dict(ok=True, result=_jsonable(VERBS[v](req)))
    except json.JSONDecodeError as e: return dict(ok=False, error=f'the request is not valid JSON: {e}')
    except KeyError as e: return dict(ok=False, error=f'missing field {e} for this verb')
    except ValueError as e: return dict(ok=False, error=str(e))
    except Exception as e: return dict(ok=False, error=f'{type(e).__name__}: {e}', where=traceback.format_exc().splitlines()[-3:])

if __name__ == '__main__':
    if '--serve' in sys.argv:
        for line in sys.stdin:
            if line.strip(): print(json.dumps(handle(line), default=str), flush=True)
    elif '--text' in sys.argv: print(json.dumps(handle(dict(verb='examine', text=sys.argv[sys.argv.index('--text') + 1])), indent=1, default=str))
    else: print(json.dumps(handle(sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()), indent=1, default=str))
