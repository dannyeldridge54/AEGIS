"""THE SIEVE - ExprTree (SIEVE_MASTER_PLAN section 4): one node format for the bits inside any expression (Python AST or sympy).
Every node carries its own value; shares say how much of the parent it carries:
  add  : term value / total
  mul  : log|factor| / sum log|factor|   (signs kept apart)
  pow  : base and exponent by d ln y (b ln a and ln(a) b)
Names follow their local assignment (one layer per step); calls into known Python functions recurse into that function's return expression
with the arguments bound; a sub-expression that takes > 0.5 s to evaluate is marked slow and not expanded."""
import ast, math, time, inspect, textwrap

MAX_NODES = 2000

class Node(dict):
    """label, src, value, op, share, children, note"""

def _num(v):
    try:
        if isinstance(v, bool): return float(v)
        if isinstance(v, (int, float)): return float(v)
        if hasattr(v, '__float__'): return float(v)
    except Exception: pass
    return None

def _shares(node):
    ch = node['children']; vals = [_num(c['value']) for c in ch]
    if node['op'] == 'add' and all(v is not None for v in vals):
        tot = sum(abs(v) for v in vals) or 1.0
        for c, v in zip(ch, vals): c['share'] = v/tot if node.get('signed') else abs(v)/tot
    elif node['op'] == 'mul' and all(v not in (None, 0.0) for v in vals):
        ls = [abs(math.log(abs(v))) for v in vals]; tot = sum(ls) or 1.0
        for c, l in zip(ch, ls): c['share'] = l/tot
    elif node['op'] == 'pow' and len(ch) == 2 and all(v not in (None,) for v in vals) and vals[0] and vals[0] > 0:
        a, b = vals; la = abs(b*math.log(a)) if a != 1 else 0.0; lb = abs(math.log(a)*b) if a != 1 else 0.0
        ch[0]['share'] = 0.5 if la == lb else la/(la + lb or 1); ch[1]['share'] = 1 - ch[0]['share']

class PyTree:
    """build a tree from a Python expression AST, evaluated in env (globals + captured locals); defs = local assignments name -> expr AST"""
    def __init__(self, env, defs, glb, depth=6, known=None):
        self.env, self.defs, self.glb, self.depth = env, defs, glb, depth; self.n = 0; self.known = known or {}
    def ev(self, node):
        t0 = time.perf_counter()
        try: e = ast.Expression(body=node); ast.fix_missing_locations(e); v = eval(compile(e, '<sieve-expr>', 'eval'), self.glb, self.env)
        except Exception as e: v = f'<{type(e).__name__}>'
        return v, time.perf_counter() - t0
    def build(self, node, depth=None, label=None):
        depth = self.depth if depth is None else depth; self.n += 1
        src = ast.unparse(node); v, dt = self.ev(node)
        out = Node(label=label or src[:120], src=src[:400], value=v if _num(v) is not None or isinstance(v, str) else repr(v)[:80], op='atom', share=None, children=[], note=None)
        if dt > 0.5: out['note'] = 'slow (not expanded)'; return out
        if depth <= 0 or self.n > MAX_NODES: return out
        def kids(nodes, op, signed=False):
            out['op'] = op; out['signed'] = signed; out['children'] = [self.build(x, depth - 1) for x in nodes]; _shares(out)
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, (ast.Add, ast.Sub)):
                terms = []
                def flat(n, sign):
                    if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)):
                        flat(n.left, sign); flat(n.right, sign*(-1 if isinstance(n.op, ast.Sub) else 1))
                    else: terms.append(n if sign > 0 else ast.UnaryOp(op=ast.USub(), operand=n))
                flat(node, 1); kids(terms, 'add', signed=True)
            elif isinstance(node.op, (ast.Mult, ast.Div)):
                fs = []
                def flatm(n, inv):
                    if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Mult, ast.Div)):
                        flatm(n.left, inv); flatm(n.right, (not inv) if isinstance(n.op, ast.Div) else inv)
                    else: fs.append((n, inv))
                flatm(node, False); out['op'] = 'mul'; ch = []
                for f_, inv in fs:
                    c = self.build(f_, depth - 1)
                    if inv:
                        cv = _num(c['value']); c = Node(label='1/(' + c['label'][:100] + ')', src='1/(' + c['src'] + ')', value=(1.0/cv if cv else c['value']), op='inv', share=None, children=[c], note=None)
                    ch.append(c)
                out['children'] = ch; _shares(out)
            elif isinstance(node.op, ast.Pow): kids([node.left, node.right], 'pow')
            else: kids([node.left, node.right], type(node.op).__name__.lower())
        elif isinstance(node, ast.UnaryOp): kids([node.operand], 'neg' if isinstance(node.op, ast.USub) else 'unary')
        elif isinstance(node, ast.IfExp):
            tv, _ = self.ev(node.test); br = node.body if tv else node.orelse
            out['op'] = 'branch'; out['note'] = f"test {ast.unparse(node.test)[:80]} -> {bool(tv) if not isinstance(tv, str) else tv}"; out['children'] = [self.build(br, depth - 1)]
        elif isinstance(node, ast.Name) and node.id in self.defs and depth > 0:
            d_ = self.defs.pop(node.id)   # guard against self-reference (x = f(x)) while expanding
            try: ch = self.build(d_, depth - 1, label=node.id)
            finally: self.defs[node.id] = d_
            ch['note'] = (ch.get('note') + '; ' if ch.get('note') else '') + f'{node.id} = {ast.unparse(d_)[:120]}'
            if _num(out['value']) is not None: ch['value'] = out['value']   # the captured local is the value of record
            return ch
        elif isinstance(node, ast.Call):
            fn = ast.unparse(node.func)
            if 'regcache' in fn or 'load()' in fn: out['note'] = 'data (registry)'; return out
            f, _ = self.ev(node.func)
            inner = self._inline(f, node, depth) if callable(f) else None
            if inner is not None: out['op'] = 'call'; out['note'] = f'{fn}(...) expanded'; out['children'] = [inner]
            else: out['op'] = 'call'; out['note'] = fn; out['children'] = [self.build(a, depth - 1) for a in node.args]
        elif isinstance(node, ast.Subscript):
            s = ast.unparse(node)
            if s.startswith(('R[', 'R_[', '_REG[', 'R_.get')): out['note'] = 'data (registry)'
        return out
    def _inline(self, f, call, depth):
        """recurse into a known pure-Python function's return expression with the arguments bound"""
        if getattr(f, '__module__', '') in ('math', 'builtins', 'numpy') or not hasattr(f, '__code__') or depth <= 1: return None
        try: src = textwrap.dedent(inspect.getsource(f))
        except Exception: src = self.known.get(getattr(f, '__name__', ''))
        if not src: return None
        try: fd = next(n for n in ast.walk(ast.parse(src)) if isinstance(n, (ast.FunctionDef, ast.Lambda)))
        except Exception: return None
        if isinstance(fd, ast.Lambda): body = fd.body; params = [a.arg for a in fd.args.args]; defs = {}
        else:
            rets = [n for n in ast.walk(fd) if isinstance(n, ast.Return) and n.value is not None]
            if len(rets) != 1: return None
            body = rets[0].value; params = [a.arg for a in fd.args.args]; defs = {}
            for st in ast.walk(fd):
                if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name): defs[st.targets[0].id] = st.value
                if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Tuple) and isinstance(st.value, ast.Tuple) and len(st.targets[0].elts) == len(st.value.elts):
                    for a, b in zip(st.targets[0].elts, st.value.elts):
                        if isinstance(a, ast.Name): defs[a.id] = b
        args = [self.ev(a)[0] for a in call.args]
        env = dict(zip(params, args)); env.update({k.arg: self.ev(k.value)[0] for k in call.keywords if k.arg})
        if fd.args.defaults and not isinstance(fd, ast.Lambda):
            for a, dflt in zip(params[len(params) - len(fd.args.defaults):], fd.args.defaults): env.setdefault(a, eval(compile(ast.Expression(dflt), '<d>', 'eval'), getattr(f, '__globals__', {})))
        # locals of the inner function are evaluated lazily through defs (statements run in order are approximated by the def map)
        sub = PyTree(env, defs, getattr(f, '__globals__', {}), self.depth, self.known); sub.n = self.n
        self._fill_defs(sub, fd)
        tree = sub.build(body, depth - 1); self.n = sub.n; return tree
    @staticmethod
    def _fill_defs(sub, fd):
        """execute the inner function's simple assignments in order so its locals have values (pure arithmetic only)"""
        for st in (fd.body if hasattr(fd, 'body') and isinstance(fd.body, list) else []):
            for s in ([st] if not isinstance(st, ast.Expr) else []):
                if isinstance(s, ast.Assign):
                    try: exec(compile(ast.Module(body=[s], type_ignores=[]), '<sieve-def>', 'exec'), sub.glb, sub.env)
                    except Exception: pass

def from_python(expr_ast, env, defs, glb, depth=6, known=None):
    t = PyTree(env, defs, glb, depth, known); return t.build(expr_ast)

def from_sympy(expr, subs, depth=6, n=[0]):
    import sympy as sp
    try: v = complex(expr.evalf(subs=subs)); v = v.real if abs(v.imag) < 1e-12*max(1, abs(v.real)) else v
    except Exception: v = None
    node = Node(label=str(expr)[:120], src=str(expr)[:400], value=v if not isinstance(v, complex) else str(v), op='atom', share=None, children=[], note=None)
    if depth <= 0 or not expr.args: return node
    if expr.is_Add: node['op'] = 'add'; node['signed'] = True
    elif expr.is_Mul: node['op'] = 'mul'
    elif expr.is_Pow: node['op'] = 'pow'
    else: node['op'] = 'call'; node['note'] = type(expr).__name__
    node['children'] = [from_sympy(a, subs, depth - 1) for a in expr.args]; _shares(node); return node

def signature(tree, depth=4):
    """the shape of an expression with names and numbers abstracted - equal signatures are the same pattern"""
    if depth <= 0 or not tree['children']: return 'c' if _num(tree['value']) is not None and tree['op'] == 'atom' and tree['src'].replace('.', '').replace('e', '').replace('-', '').isdigit() else 'x'
    return tree['op'] + '(' + ','.join(sorted(signature(c, depth - 1) for c in tree['children'])) + ')'

def flatten(tree, path='0', out=None):
    out = [] if out is None else out; out.append((path, tree))
    for i, c in enumerate(tree['children']): flatten(c, f'{path}.{i}', out)
    return out

def render(tree, indent=0, max_depth=6, out=None):
    out = [] if out is None else out
    v = tree['value']; vs = f'{v:.4g}' if isinstance(v, float) else str(v)
    sh = f"  [{tree['share']:.0%}]" if isinstance(tree.get('share'), float) else ''
    out.append('  '*indent + f"{tree['label'][:90]} = {vs}{sh}" + (f"  ({tree['note']})" if tree.get('note') else ''))
    if indent < max_depth:
        for c in tree['children']: render(c, indent + 1, max_depth, out)
    return out
