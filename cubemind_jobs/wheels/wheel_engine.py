"""Wheel Engine v1 — equations as tokens on spinning wheels (AEGIS / Potter's Wheel side tool).

Forward:  equation text -> tokens (every symbol, number, operator, exponent, function) -> lenses -> wheels
          -> spin (evaluate) -> spin-up (sweep each dial, measure how the output answers) -> step back (compare to target).
Reverse:  data -> search arrangements of symbols on the wheels -> best equation by description length (MDL),
          always against a random control of the same shape (shuffled data), so a pattern only counts if it beats chance.
Compress: the description length of an equation vs the raw data it reproduces (the Forge direction).
Board:    many equations at once; strings = shared symbols between wheels (pieces of one equation web).
"""
import itertools, math, re, time
from dataclasses import dataclass, field
import numpy as np
import sympy as sp

# ---------------------------------------------------------------- tokenizer (read and categorise everything)
GREEK = {'α': 'alpha', 'β': 'beta', 'γ': 'gamma', 'δ': 'delta', 'ε': 'epsilon', 'ζ': 'zeta', 'η': 'eta', 'θ': 'theta',
         'κ': 'kappa', 'λ': 'lamda', 'μ': 'mu', 'ν': 'nu', 'ξ': 'xi', 'π': 'pi', 'ρ': 'rho', 'σ': 'sigma', 'τ': 'tau',
         'φ': 'phi', 'χ': 'chi', 'ψ': 'psi', 'ω': 'omega', 'Λ': 'Lamda', 'Ω': 'Omega', 'Δ': 'Delta', 'Φ': 'Phi'}
SUPER = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')

def normalise(text):
    """Accept math as people write it: unicode Greek, superscripts, ^, ×, ·, √, ln."""
    t = text
    for g, n in GREEK.items(): t = t.replace(g, n)
    t = re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)', lambda m: '**(' + m.group(1).translate(SUPER) + ')', t)
    t = t.replace('^', '**').replace('×', '*').replace('·', '*').replace('−', '-').replace('√', 'sqrt')
    t = re.sub(r'\bln\(', 'log(', t)
    return t

@dataclass
class Token:
    text: str          # what is on the wheel
    kind: str          # SYMBOL / NUMBER / CONSTANT / OPERATOR / EXPONENT / FUNCTION / RELATION
    depth: int         # ring: 0 = outer (whole equation), deeper = inner
    path: tuple        # where it sits in the tree
    meta: dict = field(default_factory=dict)

CONSTS = {sp.pi: 'pi', sp.E: 'e', sp.EulerGamma: 'gamma_E', sp.I: 'i'}

def tokenize(expr):
    out = []
    def walk(e, depth, path):
        if e in CONSTS: out.append(Token(CONSTS[e], 'CONSTANT', depth, path)); return
        if e.is_Symbol: out.append(Token(str(e), 'SYMBOL', depth, path)); return
        if e.is_Number:
            out.append(Token(str(e), 'NUMBER', depth, path, dict(value=float(e), integer=bool(e.is_Integer)))); return
        if isinstance(e, sp.Equality):
            out.append(Token('=', 'RELATION', depth, path))
        elif e.is_Pow:
            out.append(Token('^', 'OPERATOR', depth, path))
            b, x = e.args; walk(b, depth + 1, path + (0,))
            out.append(Token(str(x), 'EXPONENT', depth + 1, path + (1,), dict(value=float(x) if x.is_Number else None)));
            if not x.is_Number: walk(x, depth + 2, path + (1, 0))
            return
        elif e.is_Add: out.append(Token('+', 'OPERATOR', depth, path))
        elif e.is_Mul: out.append(Token('*', 'OPERATOR', depth, path))
        elif isinstance(e, sp.Function) or e.is_Function: out.append(Token(e.func.__name__, 'FUNCTION', depth, path))
        else: out.append(Token(type(e).__name__, 'OPERATOR', depth, path))
        for i, a in enumerate(e.args): walk(a, depth + 1, path + (i,))
    walk(expr, 0, ())
    return out

from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication, convert_xor
_TR = standard_transformations + (implicit_multiplication, convert_xor)   # '4(2pi)^3' reads as 4*(2*pi)**3; names stay whole
def _px(t, ev=True): return parse_expr(t, transformations=_TR, local_dict={'pi': sp.pi, 'e': sp.E}, evaluate=ev)
def parse(text, as_written=False):
    """Two settings: canonical (simplified, for maths) or as_written (keeps the symbols the way the person wrote them)."""
    t = normalise(text); ev = not as_written
    if '=' in t:
        lhs, rhs = t.split('=', 1); return sp.Eq(_px(lhs.strip(), ev), _px(rhs.strip(), ev), evaluate=False)
    return _px(t, ev)

# ---------------------------------------------------------------- lenses (each reads the equation a different way)
def lens_structure(eq):
    """How the equation is built: size, depth, how many of each token kind."""
    toks = tokenize(eq); kinds = {}
    for t in toks: kinds[t.kind] = kinds.get(t.kind, 0) + 1
    return dict(tokens=len(toks), depth=max(t.depth for t in toks), kinds=kinds)

def lens_scaling(rhs):
    """Power-law fingerprint: d ln f / d ln x for every symbol (exact, symbolic)."""
    out = {}
    for s in sorted(rhs.free_symbols, key=str):
        el = sp.simplify(sp.diff(sp.log(rhs), s) * s)
        out[str(s)] = float(el) if el.is_Number else str(el)
    return out

def lens_units(rhs, dims):
    """Dimension check. dims maps symbol -> {base: power}; returns the dimension of the result, or a clash."""
    def dim(e):
        if e.is_Number or e in CONSTS: return {}
        if e.is_Symbol: return dict(dims.get(str(e), {}))
        if e.is_Mul:
            d = {}
            for a in e.args:
                for k, v in dim(a).items(): d[k] = d.get(k, 0) + v
            return {k: v for k, v in d.items() if v}
        if e.is_Pow and e.args[1].is_Number:
            return {k: v * float(e.args[1]) for k, v in dim(e.args[0]).items()}
        if e.is_Add:
            ds = [dim(a) for a in e.args]
            if any(d != ds[0] for d in ds): raise ValueError(f'unit clash in {e}: {ds}')
            return ds[0]
        if isinstance(e, sp.Function):
            for a in e.args:
                if dim(a): raise ValueError(f'{e.func.__name__} of a dimensionful argument: {a}')
            return {}
        return {}
    try: return dict(ok=True, result=dim(rhs))
    except ValueError as x: return dict(ok=False, error=str(x))

def lens_numbers(eq):
    """Every pure number on the wheels, and whether it sits near a 'famous' constant (flag only, never evidence)."""
    famous = {'pi': math.pi, '2pi': 2*math.pi, '(2pi)^3': (2*math.pi)**3, 'e': math.e, 'phi': (1+5**.5)/2,
              'silver': 1+2**.5, 'sqrt3': 3**.5, 'sqrt2': 2**.5}
    out = []
    for t in tokenize(eq):
        if t.kind != 'NUMBER' or t.meta.get('integer') or not t.meta['value']: continue
        if sp.Rational(t.text).q <= 64 if '/' in t.text else False: continue          # simple fractions: structure, not a pattern
        v = t.meta['value']; best = min(famous, key=lambda k: abs(math.log(abs(v)/famous[k])))
        rel = abs(v/famous[best]-1)
        if rel < 0.02: out.append(dict(value=v, near=best, rel=rel, note='flag only; never evidence (lens 5)'))
    return out

# ---------------------------------------------------------------- wheels
@dataclass
class Wheel:
    name: str
    # lhs (what the wheel produces) is used for directed strings: one wheel's output feeding another's input
    eq: object
    rhs: object
    tokens: list
    rings: dict
    readings: dict = field(default_factory=dict)
    _f: object = None

def build_wheel(name, text, dims=None):
    eq = parse(text); rhs = eq.rhs if isinstance(eq, sp.Equality) else eq
    written = parse(text, as_written=True)
    toks = tokenize(written); rings = {}
    for t in toks: rings.setdefault(t.depth, []).append(f'{t.kind[0]}:{t.text}')
    w = Wheel(name, eq, rhs, toks, rings)
    w.readings['canonical'] = str(eq); w.readings['as_written'] = str(written)
    w.readings['canonical_tokens'] = len(tokenize(eq))
    w.readings['structure'] = lens_structure(written)
    w.readings['scaling'] = lens_scaling(rhs)
    w.readings['numbers'] = lens_numbers(written)
    if dims is not None: w.readings['units'] = lens_units(rhs, dims)
    syms = sorted(rhs.free_symbols, key=str)
    w._f = (syms, sp.lambdify(syms, rhs, 'numpy'))   # compiled once, reused on every spin (speed)
    return w

def spin(w, values):
    syms, f = w._f
    return f(*[np.asarray(values[str(s)], dtype=float) for s in syms])

def spin_up(w, values, span=0.5, n=41):
    """Sweep every dial +-span (log) around its value; read how the output answers (local + global slope)."""
    out = {}
    for s in w._f[0]:
        k = str(s); grid = values[k] * np.exp(np.linspace(-span, span, n))
        v = dict(values); v[k] = grid; y = spin(w, v) * np.ones(n)
        slope = np.polyfit(np.log(grid), np.log(np.abs(y)), 1)[0]
        out[k] = dict(elasticity=float(slope), y_lo=float(y[0]), y_hi=float(y[-1]))
    return out

def step_back(w, values, target, tol):
    y = float(spin(w, values)); return dict(value=y, target=target, rel=abs(y/target-1), pass_=abs(y/target-1) <= tol)

# ---------------------------------------------------------------- board + strings
def strings(wheels):
    """Shared symbols between wheels = strings. Weight = how hard each wheel leans on that symbol (elasticity)."""
    out = []
    for a, b in itertools.combinations(wheels, 2):
        for s in sorted(set(a.readings['scaling']) & set(b.readings['scaling'])):
            ea, eb = a.readings['scaling'][s], b.readings['scaling'][s]
            out.append(dict(a=a.name, b=b.name, symbol=s, pull_a=ea, pull_b=eb))
    return out

def hubs(wheels):
    count = {}
    for w in wheels:
        for s in w.readings['scaling']: count.setdefault(s, []).append(w.name)
    return sorted(((s, ws) for s, ws in count.items() if len(ws) > 1), key=lambda x: -len(x[1]))

def tilt(wheels, values, rel=0.01):
    """Tilt the axis: the board's response matrix J[i,j] = d ln wheel_i / d ln dial_j. Its singular vectors are the
    directions the board pins hard (stiff) and the ones it barely feels (sloppy)."""
    dials = sorted({s for w in wheels for s in w.readings['scaling']})
    J = np.zeros((len(wheels), len(dials)))
    for i, w in enumerate(wheels):
        for j, d in enumerate(dials):
            if d not in w.readings['scaling']: continue
            v1 = dict(values); v2 = dict(values); v1[d] *= (1-rel); v2[d] *= (1+rel)
            J[i, j] = (math.log(abs(float(spin(w, v2)))) - math.log(abs(float(spin(w, v1))))) / (math.log(1+rel) - math.log(1-rel))
    U, S, Vt = np.linalg.svd(J, full_matrices=False)
    return dict(dials=dials, singular=S.tolist(),
                directions=[{d: round(float(x), 3) for d, x in zip(dials, row) if abs(x) > 0.05} for row in Vt])

# ---------------------------------------------------------------- reverse spin (data -> equation) + random control
EXPS = [-3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3]

def bits_for(exps):
    """Description length of an arrangement: each non-zero exponent costs its slot; halves cost one extra bit."""
    return sum((math.log2(len(EXPS)) + (1 if e % 1 else 0)) for e in exps if e != 0) + 32  # + the fitted constant

def reverse(X, y, names, sigma_rel=0.01, max_terms=None, rng=None):
    """Search every power-law arrangement c * prod x_i^p_i (p from EXPS). Score = MDL: model bits + data misfit bits.
    Vectorised: all arrangements are solved at once in log space (one matrix product)."""
    L = np.log(np.abs(X)); ly = np.log(np.abs(y)); n = len(y)
    combos = np.array(list(itertools.product(EXPS, repeat=X.shape[1])))
    if max_terms is not None: combos = combos[(combos != 0).sum(1) <= max_terms]
    pred = L @ combos.T                          # (n, M)
    lnc = (ly[:, None] - pred).mean(0)           # best constant for each arrangement
    res = ly[:, None] - pred - lnc
    chi2 = (res**2).sum(0) / sigma_rel**2
    model_bits = np.array([bits_for(c) for c in combos])
    score = model_bits + chi2 / (2*math.log(2))
    k = int(np.argmin(score)); c = combos[k]
    eq = f'{math.exp(lnc[k]):.6g}' + ''.join(f' * {nm}^{e:g}' for nm, e in zip(names, c) if e != 0)
    return dict(equation=eq, exps=dict(zip(names, c.tolist())), const=float(math.exp(lnc[k])),
                score_bits=float(score[k]), chi2=float(chi2[k]), arrangements=len(combos))

def reverse_with_control(X, y, names, n_controls=50, seed=0, **kw):
    rng = np.random.default_rng(seed); best = reverse(X, y, names, **kw)
    ctrl = [reverse(X, rng.permutation(y), names, **kw)['score_bits'] for _ in range(n_controls)]
    p = (1 + sum(c <= best['score_bits'] for c in ctrl)) / (1 + n_controls)
    best.update(control_best_bits=float(min(ctrl)), control_median_bits=float(np.median(ctrl)), look_elsewhere_p=p,
                verdict='REAL PATTERN' if p < 0.05 else 'NOT BEYOND CHANCE')
    return best

def reverse_naive(X, y, names, sigma_rel=0.01):
    """The slow way, kept only to measure the speed-up: one arrangement at a time in a Python loop."""
    best = None
    for c in itertools.product(EXPS, repeat=X.shape[1]):
        pred = np.ones(len(y))
        for j, e in enumerate(c): pred = pred * np.abs(X[:, j])**e
        lnc = np.mean(np.log(np.abs(y)) - np.log(pred)); r = np.log(np.abs(y)) - np.log(pred) - lnc
        s = bits_for(c) + (r**2).sum()/sigma_rel**2/(2*math.log(2))
        if best is None or s < best[0]: best = (s, c, lnc)
    return best

# ---------------------------------------------------------------- compression lens (the Forge direction)
def compression(w, n_points, bits_per_number=64):
    toks = len(w.tokens); alphabet = max(len({t.text for t in w.tokens}), 2)
    eq_bits = toks * math.log2(alphabet) + 64 * len([t for t in w.tokens if t.kind == 'NUMBER'])
    raw = n_points * bits_per_number
    return dict(equation_bits=round(eq_bits, 1), raw_bits=raw, ratio=round(raw/eq_bits, 1))

# ======================================================================== v2 additions (improvement round 1)
# ---------- directed strings: one wheel's output is another wheel's input (the chain, not just shared dials)
def output_of(w):
    return str(w.eq.lhs) if isinstance(w.eq, sp.Equality) else None

def chains(wheels):
    prod = {output_of(w): w.name for w in wheels if output_of(w)}
    return [dict(source=prod[s], target=w.name, through=s) for w in wheels for s in w.readings['scaling'] if s in prod]

# ---------- tokenizer as a vocabulary (the way a language model tokenizes, but for wheels)
class Vocab:
    """Every symbol, number, operator, constant gets one id and one category; equations become id sequences
    (prefix order) and decode back exactly. Shared across the whole board, so the same symbol is the same token everywhere."""
    def __init__(self): self.id = {}; self.tok = []; self.kind = []
    def add(self, text, kind):
        k = (kind, text)
        if k not in self.id: self.id[k] = len(self.tok); self.tok.append(text); self.kind.append(kind)
        return self.id[k]
    def encode(self, expr):
        seq = []
        def walk(e):
            if e in CONSTS: seq.append(self.add(CONSTS[e], 'CONSTANT')); return
            if e.is_Symbol: seq.append(self.add(str(e), 'SYMBOL')); return
            if e.is_Number: seq.append(self.add(repr(float(e)) if e.is_Float else str(e), 'NUMBER')); return
            head = 'Eq' if isinstance(e, sp.Equality) else e.func.__name__
            seq.append(self.add(f'{head}/{len(e.args)}', 'OPERATOR'))
            for a in e.args: walk(a)
        walk(expr); return seq
    def decode(self, seq):
        it = iter(seq)
        def build():
            i = next(it); kind, text = self.kind[i], self.tok[i]
            if kind == 'CONSTANT': return {v: k for k, v in CONSTS.items()}[text]
            if kind == 'SYMBOL': return sp.Symbol(text)
            if kind == 'NUMBER': return sp.Float(text) if any(ch in text for ch in '.e') else sp.Rational(text)
            head, n = text.rsplit('/', 1); args = [build() for _ in range(int(n))]
            if head == 'Eq': return sp.Eq(*args, evaluate=False)
            return getattr(sp, head)(*args, evaluate=False) if head in ('Add', 'Mul', 'Pow') else getattr(sp, head)(*args)
        return build()
    def table(self):
        return [dict(id=i, token=t, kind=k) for i, (t, k) in enumerate(zip(self.tok, self.kind))]

# ---------- constant recogniser (zoom in on a fitted number): small integers x pi^k x 2^j, scored by MDL
def recognise_constant(c, rel_err=0.01, max_int=12):
    best = None
    for a in range(1, max_int + 1):
        for b in range(1, max_int + 1):
            if math.gcd(a, b) != 1: continue
            for k in range(-4, 5):
                for j in range(-6, 7):
                    v = a / b * math.pi**k * 2**j
                    err = abs(math.log(c / v))
                    bits = math.log2(a + 1) + math.log2(b + 1) + 2*abs(k) + abs(j) + err**2 / rel_err**2 / (2*math.log(2))
                    if best is None or bits < best[0]: best = (bits, a, b, k, j, v, err)
    bits, a, b, k, j, v, err = best
    form = f'{a}/{b}' + (f' * pi^{k}' if k else '') + (f' * 2^{j}' if j else '')
    return dict(form=form, value=v, rel=abs(c/v-1), bits=round(bits, 1))

def constant_control(c, n=200, seed=1, **kw):
    """Random control: how often does a random number of the same size get an equally short 'nice' form?"""
    rng = np.random.default_rng(seed); me = recognise_constant(c, **kw)['bits']
    ctrl = [recognise_constant(c * math.exp(rng.uniform(-1, 1)), **kw)['bits'] for _ in range(n)]
    return dict(bits=me, p=(1 + sum(x <= me for x in ctrl)) / (1 + n))

# ---------- fast reverse: design cached once, every control solved in one matrix product
_DESIGN = {}
def _design(nvar, max_terms=None):
    key = (nvar, max_terms)
    if key not in _DESIGN:
        combos = np.array(list(itertools.product(EXPS, repeat=nvar)), dtype=float)
        if max_terms is not None: combos = combos[(combos != 0).sum(1) <= max_terms]
        _DESIGN[key] = (combos, np.array([bits_for(c) for c in combos]))
    return _DESIGN[key]

def reverse_fast(X, y, names, n_controls=50, seed=0, sigma_rel=0.01, max_terms=None):
    combos, model_bits = _design(X.shape[1], max_terms)
    L = np.log(np.abs(X)); P = L @ combos.T; Pc = P - P.mean(0)                    # centred predictions (n, M)
    ly = np.log(np.abs(y)); rng = np.random.default_rng(seed)
    Y = np.column_stack([ly] + [rng.permutation(ly) for _ in range(n_controls)]); Yc = Y - Y.mean(0)   # (n, 1+K)
    # ||Yc - Pc||^2 for every (arrangement, data column) at once
    chi2 = ((Yc**2).sum(0)[:, None] - 2 * (Yc.T @ Pc) + (Pc**2).sum(0)[None, :]) / sigma_rel**2   # (1+K, M)
    score = model_bits[None, :] + chi2 / (2*math.log(2))
    best = score.argmin(1); k = int(best[0]); c = combos[k]
    lnc = float(ly.mean() - P[:, k].mean())
    ctrl = score[np.arange(1, 1 + n_controls), best[1:]]
    p = (1 + int((ctrl <= score[0, k]).sum())) / (1 + n_controls)
    eq = f'{math.exp(lnc):.6g}' + ''.join(f' * {nm}^{e:g}' for nm, e in zip(names, c) if e != 0)
    return dict(equation=eq, exps=dict(zip(names, c.tolist())), const=math.exp(lnc), score_bits=float(score[0, k]),
                control_best_bits=float(ctrl.min()), look_elsewhere_p=p, arrangements=len(combos),
                verdict='REAL PATTERN' if p < 0.05 else 'NOT BEYOND CHANCE')

# ======================================================================== v3: the control panel (round 2)
LENSES = {'structure': True, 'scaling': True, 'units': True, 'numbers': True}   # global default switches

@dataclass
class EngineWheel:
    """A wheel with no closed-form equation: it wraps a computation (e.g. the repo's n_s evaluator).
    It has inputs (dials) and named outputs, so it wires to equation wheels like any other wheel."""
    name: str
    inputs: list
    outputs: list
    fn: object
    readings: dict = field(default_factory=dict)

class Board:
    """The whole set of wheels plus every switch.
    - add / remove / swap wheels at any time (remove = shadow test: shows what breaks)
    - switches: lenses on/off, as-written vs canonical, strings auto vs declared-only
    - wiring: automatic (an output name matches an input name) and manual (wire a -> b, rename on the way)
    - dials: set, freeze (spin-up and tilt leave them alone), sweep
    - status: each wheel carries its goalpost mark; empty wheels (no equation yet) still sit on the board
    - save / load the whole board as JSON"""
    def __init__(self, dims=None):
        self.wheels = {}; self.status = {}; self.notes = {}; self.order = []
        self.dims = dims or {}; self.values = {}; self.frozen = set()
        self.wires = []                       # manual: dict(src, out, dst, inp)
        self.switches = dict(LENSES, auto_strings=True, as_written=True)

    # ---- wheels
    def add(self, name, text=None, status='OPEN', note='', engine=None, index=None):
        if engine is not None: w = engine
        elif text: w = build_wheel(name, text, self.dims if self.switches['units'] else None)
        else: w = None                          # empty wheel: a goalpost with no equation yet
        self.wheels[name] = w; self.status[name] = status; self.notes[name] = note
        if name in self.order: self.order.remove(name)
        self.order.insert(len(self.order) if index is None else index, name)
        return w
    def remove(self, name):
        before = self.report(); idx = self.order.index(name)
        w = self.wheels.pop(name); st = self.status.pop(name); nt = self.notes.pop(name); self.order.remove(name)
        self.wires = [x for x in self.wires if name not in (x['src'], x['dst'])]
        after = self.report()
        lost = sorted(set(before['spun']) - set(after['spun']) - {name})
        return dict(removed=name, wheels_that_stop_spinning=lost, strings_lost=len(before['links']) - len(after['links']),
                    restore=(name, w, st, nt, idx))
    def restore(self, token):
        name, w, st, nt, idx = token; self.wheels[name] = w; self.status[name] = st; self.notes[name] = nt; self.order.insert(idx, name)
    def swap(self, name, text):
        return self.add(name, text, self.status.get(name, 'OPEN'), self.notes.get(name, ''), index=self.order.index(name))

    # ---- switches and dials
    def switch(self, **kw): self.switches.update(kw); return dict(self.switches)
    def set(self, **vals): self.values.update(vals)
    def freeze(self, *names): self.frozen.update(names)
    def unfreeze(self, *names): self.frozen.difference_update(names)
    def wire(self, src, out, dst, inp): self.wires.append(dict(src=src, out=out, dst=dst, inp=inp))

    # ---- what a wheel needs and gives
    def _io(self, name):
        w = self.wheels[name]
        if w is None: return [], []
        if isinstance(w, EngineWheel): return list(w.inputs), list(w.outputs)
        return [str(s) for s in w._f[0]], ([output_of(w)] if output_of(w) else [])

    # ---- one full spin of the board: wheels fire in dependency order, outputs flow down the strings
    def spin(self):
        vals = dict(self.values); done = {}; pending = [n for n in self.order if self.wheels[n] is not None]
        for _ in range(len(pending) + 1):
            for x in self.wires:
                if x['src'] in done and x['out'] in done[x['src']]: vals[x['inp']] = done[x['src']][x['out']]
            progressed = False
            for n in list(pending):
                ins, outs = self._io(n)
                if all(i in vals for i in ins):
                    w = self.wheels[n]
                    if isinstance(w, EngineWheel): res = w.fn(**{i: vals[i] for i in ins})
                    else: res = {outs[0] if outs else n: float(spin(w, {i: vals[i] for i in ins}))}
                    done[n] = res
                    if self.switches['auto_strings']: vals.update(res)
                    pending.remove(n); progressed = True
            if not progressed: break
        missing = {n: [i for i in self._io(n)[0] if i not in vals] for n in pending}
        return dict(outputs=done, unspun=missing, values=vals)

    def links(self):
        prod = {}
        for n in self.order:
            if self.wheels[n] is None: continue
            for o in self._io(n)[1]: prod[o] = n
        out = []
        if self.switches['auto_strings']:
            for n in self.order:
                if self.wheels[n] is None: continue
                for i in self._io(n)[0]:
                    if i in prod and prod[i] != n: out.append(dict(src=prod[i], dst=n, via=i, kind='auto'))
        out += [dict(src=x['src'], dst=x['dst'], via=f"{x['out']}->{x['inp']}", kind='manual') for x in self.wires]
        shared = []
        names = [n for n in self.order if self.wheels[n] is not None]
        for a, b in itertools.combinations(names, 2):
            for s in sorted(set(self._io(a)[0]) & set(self._io(b)[0])): shared.append(dict(src=a, dst=b, via=s, kind='shared dial'))
        return out + shared

    def report(self):
        s = self.spin(); return dict(spun=sorted(s['outputs']), unspun=s['unspun'], links=self.links(),
                                     marks={n: self.status[n] for n in self.order})

    def shadow_all(self):
        """Take each wheel off in turn and record what stops: which wheels are load-bearing."""
        out = {}
        for n in list(self.order):
            r = self.remove(n); out[n] = dict(stops=r['wheels_that_stop_spinning'], strings_lost=r['strings_lost'])
            self.restore(r['restore'])
        return out

    def tilt(self, rel=0.01):
        """Stiff / sloppy directions of the whole wired board, frozen dials held fixed."""
        base = self.spin(); free = sorted(k for k in self.values if k not in self.frozen and isinstance(self.values[k], (int, float)) and self.values[k] > 0)
        outs = [(n, k) for n, r in base['outputs'].items() for k, v in r.items() if isinstance(v, (int, float)) and v != 0]
        J = np.zeros((len(outs), len(free)))
        for j, d in enumerate(free):
            keep = self.values[d]
            self.values[d] = keep*(1+rel); up = self.spin()['outputs']; self.values[d] = keep*(1-rel); dn = self.spin()['outputs']; self.values[d] = keep
            for i, (n, k) in enumerate(outs):
                a, b = up[n][k], dn[n][k]
                if a > 0 and b > 0: J[i, j] = (math.log(a) - math.log(b)) / (math.log(1+rel) - math.log(1-rel))
        U, S, Vt = np.linalg.svd(J, full_matrices=False)
        return dict(dials=free, outputs=[f'{n}:{k}' for n, k in outs], singular=[round(float(x), 4) for x in S],
                    stiffest={d: round(float(x), 3) for d, x in zip(free, Vt[0]) if abs(x) > 0.1},
                    sloppiest={d: round(float(x), 3) for d, x in zip(free, Vt[-1]) if abs(x) > 0.1}, J=J.tolist())

    def save(self, path):
        data = dict(switches=self.switches, values=self.values, frozen=sorted(self.frozen), wires=self.wires, dims=self.dims,
                    wheels=[dict(name=n, status=self.status[n], note=self.notes[n],
                                 text=(self.wheels[n].readings.get('as_written') if self.wheels[n] is not None and not isinstance(self.wheels[n], EngineWheel) else None),
                                 engine=isinstance(self.wheels[n], EngineWheel)) for n in self.order])
        import json; json.dump(data, open(path, 'w'), indent=1, default=str); return path

    @classmethod
    def load(cls, path, engines=None):
        import json; d = json.load(open(path)); b = cls(d['dims']); b.switches.update(d['switches'])
        b.values = d['values']; b.frozen = set(d['frozen']); b.wires = d['wires']
        for w in d['wheels']:
            text = w['text']
            if text and text.startswith('Eq('): text = text[3:-1].replace(',', ' =', 1)
            b.add(w['name'], text if not w['engine'] else None, w['status'], w['note'],
                  engine=(engines or {}).get(w['name']) if w['engine'] else None)
        return b

# ---------- units fixer: when a wheel's two sides disagree, propose the missing factor
def units_fix(text, dims, fixers, max_pow=3):
    eq = parse(text); l = lens_units(eq.lhs, dims); r = lens_units(eq.rhs, dims)
    if not (l['ok'] and r['ok']): return dict(ok=False, error=l.get('error') or r.get('error'))
    gap = {k: l['result'].get(k, 0) - r['result'].get(k, 0) for k in set(l['result']) | set(r['result'])}
    gap = {k: v for k, v in gap.items() if abs(v) > 1e-12}
    if not gap: return dict(ok=True, balanced=True)
    sols = []
    names = list(fixers)
    for pw in itertools.product(range(-max_pow, max_pow + 1), repeat=len(names)):
        d = {}
        for nm, p in zip(names, pw):
            for k, v in dims[nm].items(): d[k] = d.get(k, 0) + v*p
        if all(abs(d.get(k, 0) - gap.get(k, 0)) < 1e-12 for k in set(d) | set(gap)):
            sols.append((sum(abs(p) for p in pw), ' * '.join(f'{nm}^{p}' for nm, p in zip(names, pw) if p)))
    sols.sort()
    return dict(ok=True, balanced=False, missing_dimension=gap, simplest_fixes=[s for _, s in sols[:3]])

# ---------- reverse spin with sums and logs: y = a + b*f1 (+ c*f2), f from {x^p, ln x}
def _basis(X, names):
    cols, labels, cost = [], [], []
    for j, nm in enumerate(names):
        x = np.abs(X[:, j])
        cols.append(np.log(x)); labels.append(f'ln({nm})'); cost.append(math.log2(len(EXPS)) + 1)
        for p in EXPS:
            if p == 0: continue
            cols.append(x**p); labels.append(f'{nm}^{p:g}'); cost.append(math.log2(len(EXPS)) + 1 + (1 if p % 1 else 0))
    return np.column_stack(cols), labels, np.array(cost)

def reverse_sums(X, y, names, sigma=None, n_controls=50, seed=0, max_terms=2):
    """Search constant + up to two basis terms. Score = MDL (term bits + 32 per coefficient + misfit). Shuffled controls."""
    B, labels, cost = _basis(X, names); n = len(y)
    sigma = sigma if sigma is not None else 0.01 * np.std(y) + 1e-300
    rng = np.random.default_rng(seed); Y = np.column_stack([y] + [rng.permutation(y) for _ in range(n_controls)])
    one = np.ones((n, 1)); cands = [()] + [(i,) for i in range(B.shape[1])]
    if max_terms >= 2: cands += list(itertools.combinations(range(B.shape[1]), 2))
    best = np.full(Y.shape[1], np.inf); arg = [None]*Y.shape[1]; coefs = [None]*Y.shape[1]
    for c in cands:
        A = np.hstack([one] + [B[:, [i]] for i in c])
        if not np.all(np.isfinite(A)): continue
        sol, *_ = np.linalg.lstsq(A, Y, rcond=None); res = Y - A @ sol
        chi2 = (res**2).sum(0) / sigma**2
        score = 32*(1 + len(c)) + sum(cost[i] for i in c) + chi2/(2*math.log(2))
        better = score < best; best[better] = score[better]
        for k in np.where(better)[0]: arg[k] = c; coefs[k] = sol[:, k]
    c = arg[0]; s = coefs[0]
    eq = f'{s[0]:.6g}' + ''.join(f' + {s[i+1]:.6g}*{labels[t]}' for i, t in enumerate(c))
    p = (1 + int((best[1:] <= best[0]).sum())) / (1 + n_controls)
    return dict(equation=eq, terms=[labels[t] for t in c], coefficients=[float(v) for v in s], score_bits=float(best[0]),
                control_best_bits=float(best[1:].min()), look_elsewhere_p=p, candidates=len(cands),
                verdict='REAL PATTERN' if p < 0.05 else 'NOT BEYOND CHANCE')

# ======================================================================== v4: speed + coverage (round 3)
# ---------- 1. memory: an engine wheel never computes the same inputs twice
def memoize(ew, sig=12):
    cache = {}; f = ew.fn
    def g(**kw):
        key = tuple((k, float(f'{float(v):.{sig}g}')) for k, v in sorted(kw.items()))
        if key not in cache: cache[key] = f(**kw)
        return cache[key]
    ew.fn = g; ew.readings['cache'] = cache; return ew

# ---------- 2. stand-in (surrogate) for a slow wheel: Chebyshev fit in log-dial, checked against the real wheel
class Surrogate:
    """Fits each output of a slow wheel over a dial range (others held fixed), then checks itself at random
    points it never saw. It only replaces the real wheel if the check passes; final answers still use the real one."""
    def __init__(self, ew, dial, lo, hi, fixed, nodes=17, deg=12, tol=1e-6, n_check=8, seed=3, outputs=None):
        self.ew, self.dial, self.fixed, self.lo, self.hi = ew, dial, dict(fixed), lo, hi
        self.outputs = list(outputs or ew.outputs)
        k = np.arange(nodes); u = np.cos(math.pi*(k + .5)/nodes)                 # Chebyshev nodes on [-1,1]
        x = np.exp(math.log(lo) + (u + 1)/2*(math.log(hi) - math.log(lo)))
        t = time.time(); Y = [ew.fn(**{**self.fixed, dial: float(v)}) for v in x]; self.build_s = time.time() - t
        self.fits = {o: np.polynomial.chebyshev.Chebyshev.fit(u, [y[o] for y in Y], deg, domain=[-1, 1]) for o in self.outputs}
        rng = np.random.default_rng(seed); xs = np.exp(rng.uniform(math.log(lo), math.log(hi), n_check))
        # error is measured against each output's own size over the range, so a near-zero output (e.g. running)
        # is not judged by dividing by ~0
        scale = {o: max(max(abs(y[o]) for y in Y), 1e-300) for o in self.outputs}
        err = {o: 0.0 for o in self.outputs}
        for v in xs:
            exact = ew.fn(**{**self.fixed, dial: float(v)}); fast = self(**{dial: v})
            for o in self.outputs: err[o] = max(err[o], abs(fast[o] - exact[o]) / scale[o])
        self.err_by_output = err; self.max_rel_err = max(err.values()); self.ok = self.max_rel_err < tol
    def _u(self, v): return 2*(np.log(v) - math.log(self.lo))/(math.log(self.hi) - math.log(self.lo)) - 1
    def __call__(self, **kw):
        v = np.asarray(kw[self.dial], dtype=float)
        if np.any(v < self.lo) or np.any(v > self.hi): return self.ew.fn(**{**self.fixed, **kw})   # outside: ask the real wheel
        return {o: (f(self._u(v)) if v.ndim else float(f(self._u(v)))) for o, f in self.fits.items()}

def fast_wheel(ew, sur):
    """A copy of an engine wheel that answers from its checked stand-in. Refuses if the stand-in failed its check."""
    if not sur.ok: raise ValueError(f'stand-in for {ew.name} failed its check (max err {sur.max_rel_err:.2e}); keep the real wheel')
    return EngineWheel(ew.name + ' [fast]', ew.inputs, sur.outputs, lambda **kw: sur(**{sur.dial: kw[sur.dial]}),
                       dict(surrogate_err=sur.err_by_output, surrogate_ok=sur.ok,
                            note=f'fast outputs only: {sur.outputs}; others need the real wheel'))

# ---------- 3. only re-spin what changed (dirty tracking)
def spin_changed(board, last=None):
    """Re-fires only wheels whose inputs changed since the last spin; everything else is reused."""
    last = last or {}; vals = dict(board.values); done = {}; fired = []
    for n in board.order:
        w = board.wheels[n]
        if w is None: continue
        ins, outs = board._io(n)
        if not all(i in vals for i in ins): continue
        key = tuple((i, vals[i]) for i in ins)
        if n in last and last[n][0] == key: res = last[n][1]
        else:
            res = w.fn(**{i: vals[i] for i in ins}) if isinstance(w, EngineWheel) else {outs[0] if outs else n: float(spin(w, {i: vals[i] for i in ins}))}
            fired.append(n)
        done[n] = res; last[n] = (key, res); vals.update(res)
    return done, last, fired

# ---------- 4. coverage: carry uncertainty through the board (from the tilt's response matrix)
def propagate(board, sigmas_rel):
    """sigmas_rel: {dial: relative 1-sigma}. Returns each output's relative 1-sigma (linear, uncorrelated dials)."""
    t = board.tilt(); J = np.array(t['J']); s = np.array([sigmas_rel.get(d, 0.0) for d in t['dials']])
    return {o: round(float(math.sqrt(((J[i]*s)**2).sum())), 6) for i, o in enumerate(t['outputs'])}

# ---------- 5. coverage: run any wheel backwards for any dial (exact, symbolic)
def solve_for(w, dial):
    eq = w.eq; sol = sp.solve(sp.Eq(eq.lhs, eq.rhs), sp.Symbol(dial))
    return [str(s) for s in sol]

def window_to_dial(w, dial, out_lo, out_hi, values):
    """Map a window on the wheel's output to the window it implies on one dial (others fixed)."""
    s = sp.solve(sp.Eq(w.eq.lhs, w.eq.rhs), sp.Symbol(dial))[0]
    f = sp.lambdify([w.eq.lhs] + [x for x in s.free_symbols if str(x) != str(w.eq.lhs)], s)
    others = [x for x in s.free_symbols if str(x) != str(w.eq.lhs)]
    a = f(out_lo, *[values[str(x)] for x in others]); b = f(out_hi, *[values[str(x)] for x in others])
    return dict(dial=dial, lo=float(min(a, b)), hi=float(max(a, b)), formula=str(s))

# ---------- 6. coverage: target bands per wheel -> a light (IN / EDGE / OUT)
def light(value, centre, sigma):
    z = (value - centre) / sigma
    return dict(z=round(z, 3), light='IN' if abs(z) <= 1 else ('EDGE' if abs(z) <= 2 else 'OUT'))
