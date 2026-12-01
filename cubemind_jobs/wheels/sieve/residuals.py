"""THE SIEVE - residuals (SIEVE_DESIGN module 2; definitions locked in PREREG C281).
Every unit function is re-compiled with recording comparisons: each single-op Compare reports (a, op, b), each ternary test reports its
role (IN / EDGE / OUT-if-true) and its boolean structure, and each light value is evaluated under its own tag. From the records:
  pull      : the IN test is abs(x) <= 2 (or the gl/lt helpers) -> residual = signed x
  bound     : any other IN test -> violation margin m (log ratio when both sides > 0, else (a - b)/max(|a|, |b|, 1e-30)); residual softplus(m/0.1)
  condition : units in gates.INTERNAL -> hard constraint (feasible iff m <= 0), not in chi2
  discrete  : no IN test was reached under the light's tag -> 0 / 2.5 / 3.5 from the light itself (listed in the coverage report)
Short-circuit semantics are kept: an and/or that stops early gives the margin of the part that decided it (the IN/not-IN sign is exact)."""
import ast, inspect, math, operator, textwrap, threading

OPS = {'Lt': operator.lt, 'LtE': operator.le, 'Gt': operator.gt, 'GtE': operator.ge, 'Eq': operator.eq, 'NotEq': operator.ne}
_ST = threading.local()

def _tags():
    if not hasattr(_ST, 'tags'): _ST.tags = []; _ST.rec = {}
    return _ST.tags

def _cmp(cid, a, op, b):
    r = OPS[op](a, b); t = _tags()
    if t:
        try: _ST.rec.setdefault(t[-1], {}).setdefault('cmp', {})[cid] = (float(a), op, float(b), bool(r))
        except (TypeError, ValueError): _ST.rec.setdefault(t[-1], {}).setdefault('cmp', {})[cid] = (None, op, None, None)   # arrays / non-numbers: recorded as opaque
    return r

def _abs(aid, x):
    t = _tags()
    if t:
        try: _ST.rec.setdefault(t[-1], {}).setdefault('abs', {})[aid] = float(x)
        except (TypeError, ValueError): pass
    return abs(x)

def _ifx(iid, test):
    t = _tags()
    if t: _ST.rec.setdefault(t[-1], {}).setdefault('ifx', []).append(iid)
    return test

def _with(tag, f):
    t = _tags(); rec = _ST.rec
    if tag in rec:
        n_ = rec[tag].get('n', 1) + 1; rec[tag] = {'n': n_}
    else: rec[tag] = {'n': 1}
    t.append(tag)
    try: return f()
    finally:
        t.pop()
        if t: _ST.rec.setdefault(t[-1], {}).setdefault('sub', []).append(tag)   # a tag evaluated inside another links to it

def _withk(key, f):   # dynamic key: the tag is the key itself (light_...) or '@[key]'
    k = key if isinstance(key, str) else repr(key)
    return _with(k if k.startswith('light_') else '@[' + k + ']', f)

def start(): _tags(); _ST.rec = {}; _ST.tags = []
def records(): return getattr(_ST, 'rec', {})

_CACHE_DEC = ('lru_cache', 'cache', '_pure', 'cached')
class _T(ast.NodeTransformer):
    """compares -> _cmp, abs(x) -> _abs, ternary tests -> _ifx (with a role and a structure), light values and local assignments -> _with"""
    def __init__(self, prefix, table):
        self.p = prefix; self.t = table; self.n = 0
    def _id(self): self.n += 1; return f'{self.p}#{self.n}'
    def visit_FunctionDef(self, node):   # decorators are kept (code elsewhere reads __wrapped__); a helper-cache hit records nothing -> that light falls back to discrete
        self.generic_visit(node); return node
    def _role(self, body):
        s = ast.unparse(body).replace(' ', '')
        if s in ("L['IN']", '0.0', '0', 'L["IN"]'): return 'IN'
        if s in ("L['EDGE']", '1.0', 'L["EDGE"]'): return 'EDGE'
        if s in ("L['OUT']", '2.0', 'L["OUT"]'): return 'OUT'
        return None
    def _struct(self, node):
        if isinstance(node, ast.BoolOp): return ('and' if isinstance(node.op, ast.And) else 'or', [self._struct(v) for v in node.values])
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not): return ('not', self._struct(node.operand))
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and type(node.ops[0]).__name__ in OPS: return ('cmp', getattr(node, '_cid', None))
        return ('opaque', None)
    def visit_Compare(self, node):
        if len(node.ops) > 1 and all(type(o).__name__ in OPS for o in node.ops):
            parts = []; left = node.left
            for op, right in zip(node.ops, node.comparators):
                parts.append(ast.copy_location(ast.Compare(left=left, ops=[op], comparators=[right]), node)); left = right
            return self.visit(ast.copy_location(ast.BoolOp(op=ast.And(), values=parts), node))
        if len(node.ops) == 1 and type(node.ops[0]).__name__ in OPS:
            cid = self._id(); node._cid = cid
            L_ = node.left
            if isinstance(L_, ast.Call) and isinstance(L_.func, ast.Name) and L_.func.id == 'abs' and len(L_.args) == 1:
                aid = cid + 'a'; self.t['abs_of'][cid] = aid
                L_ = ast.Call(ast.Name('_SV_abs', ast.Load()), [ast.Constant(aid), self.visit(L_.args[0])], [])
            else: L_ = self.visit(L_)
            new = ast.Call(ast.Name('_SV_cmp', ast.Load()), [ast.Constant(cid), L_, ast.Constant(type(node.ops[0]).__name__), self.visit(node.comparators[0])], [])
            new._cid = cid; return ast.copy_location(new, node)
        return self.generic_visit(node)
    def visit_If(self, node):
        lits = {}
        for st in node.body:
            if isinstance(st, ast.Return) and isinstance(st.value, ast.Call) and getattr(st.value.func, 'id', '') == 'dict':
                for k in st.value.keywords:
                    if k.arg and k.arg.startswith('light_'):
                        r = self._role(k.value)
                        if r in ('IN', 'OUT', 'EDGE'): lits[k.arg] = r
        test = self.visit(node.test)
        if lits:
            iid = self._id(); role = 'OUT' if 'OUT' in lits.values() or 'EDGE' in lits.values() else 'IN'
            self.t['ifx'][iid] = dict(role=role, struct=self._struct_of(test))
            for lk in lits:   # the test is recorded under '@if:<light>' (the light's own tag is reset when the returned dict sets it)
                test = ast.Call(ast.Name('_SV_with', ast.Load()), [ast.Constant('@if:' + lk), ast.Lambda(ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]),
                                ast.Call(ast.Name('_SV_ifx', ast.Load()), [ast.Constant(iid), test], []))], [])
                break
        node.test = test; node.body = [self.visit(s) for s in node.body]; node.orelse = [self.visit(s) for s in node.orelse]; return node
    def visit_IfExp(self, node):
        role = self._role(node.body); test = self.visit(node.test)
        iid = self._id(); self.t['ifx'][iid] = dict(role=role, struct=self._struct_of(test))
        node.test = ast.Call(ast.Name('_SV_ifx', ast.Load()), [ast.Constant(iid), test], [])
        node.body = self.visit(node.body); node.orelse = self.visit(node.orelse); return node
    def _struct_of(self, n):
        if isinstance(n, ast.BoolOp): return ('and' if isinstance(n.op, ast.And) else 'or', [self._struct_of(v) for v in n.values])
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): return ('not', self._struct_of(n.operand))
        if getattr(n, '_cid', None): return ('cmp', n._cid)
        return ('opaque', None)
    @staticmethod
    def _wrap(tag, value):
        lam = ast.Lambda(ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]), value)
        return ast.Call(ast.Name('_SV_with', ast.Load()), [ast.Constant(tag), lam], [])
    def visit_Assign(self, node):
        node.value = self.visit(node.value)
        tg = node.targets[0] if len(node.targets) == 1 else None
        if isinstance(tg, ast.Subscript) and not isinstance(node.value, ast.Lambda):   # L['name'] = ... / out['light_x'] = ... / out['light_' + k] = ...
            sl = tg.slice
            if isinstance(sl, ast.Constant) and isinstance(sl.value, str):
                key = sl.value if sl.value.startswith('light_') else '@[' + sl.value + ']'
                if sl.value.startswith('light_'): self._link(sl.value, node.value)
                node.value = self._wrap(key, node.value); return node
            if not isinstance(sl, (ast.Slice, ast.Tuple)):
                lam = ast.Lambda(ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]), node.value)
                node.value = ast.Call(ast.Name('_SV_withk', ast.Load()), [sl, lam], []); return node
        if len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and not isinstance(node.value, ast.Lambda) and any(isinstance(x, (ast.IfExp, ast.Compare, ast.Call)) for x in ast.walk(node.value)):
            node.value = self._wrap('@' + node.targets[0].id, node.value)
        return node
    def _link(self, tag, value):
        self.t.setdefault('links', {}).setdefault(self.p + '|' + tag, sorted({'@' + x.id for x in ast.walk(value) if isinstance(x, ast.Name)}))
    def visit_keyword(self, node):
        if node.arg and node.arg.startswith('light_'): self._link(node.arg, node.value)
        node.value = self.visit(node.value)
        if node.arg and node.arg.startswith('light_'): node.value = self._wrap(node.arg, node.value)
        return node
    def visit_Dict(self, node):
        node.keys = [self.visit(k) if k is not None else None for k in node.keys]; node.values = [self.visit(v) for v in node.values]
        for i, k in enumerate(node.keys):
            if isinstance(k, ast.Constant) and isinstance(k.value, str) and k.value.startswith('light_'): self._link(k.value, node.values[i]); node.values[i] = self._wrap(k.value, node.values[i])
        return node

def instrument_source(src, name, glb, table):
    """compile the function `name` from its source with recording comparisons into the namespace glb; returns the new function"""
    tree = ast.parse(textwrap.dedent(src)); T = _T(name, table); tree = T.visit(tree); ast.fix_missing_locations(tree)
    # names a light reads, per function: for linking '@local' tags to lights statically
    for fn in [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.Lambda))][:1]:
        pass
    ns = dict(glb); ns.update(_SV_cmp=_cmp, _SV_abs=_abs, _SV_ifx=_ifx, _SV_with=_with)
    glb.update(_SV_cmp=_cmp, _SV_abs=_abs, _SV_ifx=_ifx, _SV_with=_with)
    exec(compile(tree, f'<sieve:{name}>', 'exec'), glb)
    return glb[name]

def instrument_function(fn, glb=None, src=None):
    table = dict(ifx={}, abs_of={})
    src = src or inspect.getsource(fn)
    return instrument_source(src, fn.__name__, glb if glb is not None else fn.__globals__, table), table

# ---------------- margins and residuals (PREREG C281)
def margin(a, op, b):
    """violation margin of the requirement `a op b` (positive = violated); log ratio when both sides > 0"""
    if a is None or b is None: return None
    if op in ('Eq', 'NotEq'): ok = (a == b) if op == 'Eq' else (a != b); return -1.0 if ok else 1.0
    if op in ('Lt', 'LtE'): x, y = a, b          # want a <= b: violated by how much a exceeds b
    else: x, y = b, a
    if x == y: return 1e-12 if op in ('Lt', 'Gt') else 0.0   # a strict test fails at equality
    if x > 0 and y > 0: return math.log(x/y)
    return (x - y)/max(abs(x), abs(y), 1e-30)

def struct_margin(st, cmp):
    k, v = st
    if k == 'cmp':
        r = cmp.get(v)
        return None if r is None else margin(r[0], r[1], r[2])
    if k == 'not':
        m = struct_margin(v, cmp); return None if m is None else -m
    if k in ('and', 'or'):
        ms = [m for m in (struct_margin(x, cmp) for x in v) if m is not None]
        if not ms: return None
        return max(ms) if k == 'and' else min(ms)
    return None

def softplus(x): return x + math.log1p(math.exp(-x)) if x > 0 else math.log1p(math.exp(x))

def light_residual(tag, rec, tables, light_value, condition=False):
    """one light -> dict(kind, residual, margin, pull, band_ok). rec = records of this unit call; tables = merged ifx/abs tables"""
    seen, todo, ifx, cmp, absv = set(), [tag, '@[' + tag[6:] + ']', '@if:' + tag], [], {}, {}
    links = tables.get('links', {}); lk = {}
    for key, v in links.items():
        if key.split('|', 1)[1] == tag: lk.setdefault(tag, []).extend(v)
    todo.reverse()   # breadth-first: the light's own tag first, then '@[name]', then what it links to
    while todo:
        t = todo.pop()
        if t in seen: continue
        seen.add(t); todo[:0] = [x for x in lk.get(t, []) if x in rec][::-1]
        if t not in rec: continue
        r = rec[t]
        if t.startswith('@[') and r.get('n', 1) > 1: continue   # the same dict key was filled more than once in this call: ambiguous, not used
        ifx += [(x, t) for x in r.get('ifx', [])]; todo[:0] = r.get('sub', [])[::-1]
    hit = next(((i, tg) for i, tg in ifx if tables['ifx'].get(i, {}).get('role') in ('IN', 'OUT')), None)   # the compares are read from the tag where that test ran (helper ids repeat across calls)
    first = hit[0] if hit else None
    if hit: cmp = rec[hit[1]].get('cmp', {}); absv = rec[hit[1]].get('abs', {})
    if first is None:
        return dict(kind='discrete', residual={0.0: 0.0, 1.0: 2.5, 2.0: 3.5}.get(light_value, 3.5), margin=None, pull=None)
    info = tables['ifx'][first]; m = struct_margin(info['struct'], cmp)
    if m is None: return dict(kind='discrete', residual={0.0: 0.0, 1.0: 2.5, 2.0: 3.5}.get(light_value, 3.5), margin=None, pull=None)
    if info['role'] == 'OUT': m = -m   # 'OUT if test' : the test is the violation
    st = info['struct']
    if st[0] == 'cmp' and st[1] in tables['abs_of']:
        a, op, b, _ = cmp[st[1]]
        if b in (2, 2.0) and op in ('Lt', 'LtE'):
            p = absv.get(tables['abs_of'][st[1]])
            if p is not None: return dict(kind='condition' if condition else 'pull', residual=p, margin=m, pull=p)
    return dict(kind='condition' if condition else 'bound', residual=softplus(m/0.1), margin=m, pull=None)

def companion(name, outputs, light_value, condition=False):
    """a unit may emit pull_<light> (signed pull) or margin_<light> (violation margin, > 0 = violated) beside light_<light>"""
    p, m = outputs.get('pull_' + name), outputs.get('margin_' + name)
    try:
        if p is not None and math.isfinite(float(p)): p = float(p); return dict(kind='condition' if condition else 'pull', residual=p, margin=margin(abs(p), 'LtE', 2.0), pull=p, note='companion')
        if m is not None and math.isfinite(float(m)): m = float(m); return dict(kind='condition' if condition else 'bound', residual=softplus(m/0.1), margin=m, pull=None, note='companion')
    except (TypeError, ValueError): pass
    return None

def checked(res, light_value):
    """attribution guard: a residual whose IN/not-IN sign disagrees with the light it explains was read from the wrong test -> discrete (counted)"""
    if res['kind'] == 'pull':
        b = band_of(res)
        if b != light_value: return dict(kind='discrete', residual={0.0: 0.0, 1.0: 2.5, 2.0: 3.5}.get(light_value, 3.5), margin=None, pull=None, note='attribution')
    elif res['kind'] in ('bound', 'condition') and res['margin'] is not None and ((res['margin'] <= 0) != (light_value == 0.0)):
        return dict(kind='discrete', residual={0.0: 0.0, 1.0: 2.5, 2.0: 3.5}.get(light_value, 3.5), margin=None, pull=None, note='attribution')
    return res

def band_of(res):
    """the light the residual implies (for the sign control): pulls on the 2/3 ladder; bounds and conditions IN iff margin <= 0"""
    if res['kind'] == 'pull': z = abs(res['pull']); return 0.0 if z <= 2 else (1.0 if z <= 3 else 2.0)
    if res['kind'] == 'discrete': return None
    return 0.0 if res['margin'] <= 0 else None   # not-IN: EDGE vs OUT is not implied by the IN margin alone
