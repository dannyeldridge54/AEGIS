"""THE SIEVE - UFESystem (SIEVE_MASTER_PLAN section 4): the UFE seen through the System interface, dissectable layer by layer.
layers: field -> ring (R1 Big Bang ... R6 today) -> sector (S0-S15) -> unit (wheel) -> quantity (output / light) -> the equation inside -> terms
The bits inside a unit come from its own source: each output's expression (return dict keywords, dict keys, out['k'] = ...), names followed into
their local assignments, evaluated with the unit's own local values captured at the fit (one profiled call, nothing else re-spun)."""
import os, sys, ast, json, re, textwrap, inspect
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
from sieve import core as CO, exprtree as XT
import wheel as WH, sectors as SEC, lungs as LG

def rings():
    R = sorted(WH.CFG['epoch_rings'], key=lambda x: -x[0]); return [(f'R{i + 1}', T, name) for i, (T, name) in enumerate(R)]
def ring_of(unit):
    T = WH.CFG['epoch_T_GeV'].get(unit)
    if T is None: return None
    for rid, Tmin, _ in rings():
        if T >= Tmin: return rid
    return rings()[-1][0]

class UFESystem:
    def __init__(self, cand, core=None, state=None):
        self.cand = cand; self.C = core or CO.Core()
        self.state = state if state is not None else (json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json'))).get('state') or {})
        self.ev = self.C.evaluate(cand, self.state); self.vals = self.ev['values']
        self.bs = CO._board_sources(); self._locals = {}; self._src = {}
        self.units = {}
        for n in self.C.B.order:
            if self.C.B.wheels[n] is None: continue
            u = n.split()[0]; ins, outs = self.C.B._io(n); self.units[u] = dict(name=n, inputs=ins, outputs=outs)
    # ---------------- layers
    def nodes(self):
        N = {'field': dict(id='field', label=f'UFE field ({self.cand})', layer='field', parent=None, value=self.ev['score'])}
        for rid, T, name in rings(): N[rid] = dict(id=rid, label=f'{rid} {name}', layer='ring', parent='field', T_GeV=T)
        for u, x in self.units.items():
            r = ring_of(u) or 'unplaced'
            secs = sorted({SEC.sector_of(f'{u}:{o[6:]}') for o in x['outputs'] if o.startswith('light_')} - {None}) or ['(no light)']
            for s in secs:
                sid = f'{r}/{s}'
                N.setdefault(sid, dict(id=sid, label=f"{s} {SEC.SECTORS.get(s, '')}", layer='sector', parent=r))
                N[f'{sid}/{u}'] = dict(id=f'{sid}/{u}', label=x['name'], layer='unit', parent=sid, unit=u)
                for o in x['outputs']:
                    if o.startswith('light_') and SEC.sector_of(f'{u}:{o[6:]}') != s: continue
                    v = self.vals.get(o) if not o.startswith('light_') else self.ev['lights'].get(f'{u}:{o[6:]}')
                    N[f'{sid}/{u}/{o}'] = dict(id=f'{sid}/{u}/{o}', label=o, layer='quantity', parent=f'{sid}/{u}', unit=u, value=v)
        return N
    # ---------------- the bits inside
    def source(self, u):
        if u in self._src: return self._src[u]
        n = self.units[u]['name']; fn = getattr(self.C.B.wheels[n], 'fn', None)
        if getattr(fn, '__name__', '') == 'run' and fn.__defaults__: fn = fn.__defaults__[2]
        src = self.bs.get(fn.__name__) if fn.__code__.co_filename == '<string>' else None
        if src is None:
            try: src = inspect.getsource(sys.modules[fn.__module__].__dict__.get(fn.__name__, fn))
            except Exception:
                try: import importlib; M = importlib.import_module(fn.__module__); t = open(M.__file__).read(); m = re.search(r'\ndef ' + fn.__name__ + r'\(', t); j = t.find('\ndef ', m.end()); src = t[m.start() + 1:j]
                except Exception: src = None
        self._src[u] = (textwrap.dedent(src) if src else None, fn); return self._src[u]
    def capture(self, u):
        """the unit's own local variables at return, from one profiled call at the fit (instrumented copy: same names)"""
        if u in self._locals: return self._locals[u]
        n = self.units[u]['name']; f = self.C.fns.get(n); ins = self.units[u]['inputs']; got = {}
        if f is None or not all(i in self.vals for i in ins): self._locals[u] = ({}, {}); return self._locals[u]
        code = f.__code__
        def prof(frame, event, arg):
            if event == 'return' and frame.f_code is code: got.update(frame.f_locals)
        cwd = os.getcwd(); os.chdir(CO.REPO); sys.setprofile(prof)
        try: f(**{i: self.vals[i] for i in ins})
        except Exception: pass
        finally: sys.setprofile(None); os.chdir(cwd)
        self._locals[u] = (got, f.__globals__); return self._locals[u]
    def expressions(self, u):
        """output key -> expression AST, and local defs name -> AST, read from the unit's source"""
        src, fn = self.source(u)
        if not src: return {}, {}
        tree = ast.parse(src); fd = next((n for n in tree.body if isinstance(n, ast.FunctionDef)), None)
        if fd is None: return {}, {}
        outs, defs = {}, {}
        for st in ast.walk(fd):
            if isinstance(st, ast.Assign) and len(st.targets) == 1:
                t = st.targets[0]
                if isinstance(t, ast.Name): defs[t.id] = st.value
                elif isinstance(t, ast.Tuple) and isinstance(st.value, ast.Tuple) and len(t.elts) == len(st.value.elts):
                    for a, b in zip(t.elts, st.value.elts):
                        if isinstance(a, ast.Name): defs[a.id] = b
                elif isinstance(t, ast.Subscript) and isinstance(t.slice, ast.Constant) and isinstance(t.slice.value, str): outs[t.slice.value] = st.value
            if isinstance(st, ast.Return) and st.value is not None:
                v = st.value
                if isinstance(v, ast.Call) and getattr(v.func, 'id', '') == 'dict':
                    for k in v.keywords:
                        if k.arg: outs[k.arg] = k.value
                elif isinstance(v, ast.Dict):
                    for k, x in zip(v.keys, v.values):
                        if isinstance(k, ast.Constant) and isinstance(k.value, str): outs[k.value] = x
        return outs, defs
    def expression(self, u, out, depth=6):
        outs, defs = self.expressions(u)
        if out not in outs: return None
        env, glb = self.capture(u)
        known = {k: v for k, v in self.bs.items()}
        return XT.from_python(outs[out], dict(env), defs, glb, depth=depth, known=known)
