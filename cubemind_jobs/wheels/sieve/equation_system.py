"""THE SIEVE - EquationSystem (SIEVE_MASTER_PLAN section 4): any equation pasted as text, read, classified, solved, dissected.
parse(text): unicode normalised (× · − ² ³ √ π ≤ ≥), ^ -> **, implicit multiplication, several equations split on ';' or new lines,
a restricted namespace (no __, import, lambda, exec, eval, open). 'lhs = rhs' becomes the residual lhs - rhs; a bare expression is kept as is.
layers: equation -> side -> term -> factor -> atom (from exprtree.from_sympy)."""
import re, math
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
from sieve import exprtree as XT

TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)
BAD = ('__', 'import', 'lambda', 'exec', 'eval', 'open(', 'os.', 'sys.', 'subprocess')
UNI = {'×': '*', '·': '*', '−': '-', '–': '-', '²': '**2', '³': '**3', '√': 'sqrt', 'π': 'pi', '≤': '<=', '≥': '>=', '∞': 'oo', 'ζ': 'zeta', 'Γ': 'gamma',
       '∑': 'Sum', '∏': 'Product', '÷': '/', '’': "'", 'ν': 'nu', 'ρ': 'rho', 'α': 'alpha', 'β': 'beta', 'λ': 'lamda', 'Δ': 'Delta', 'σ': 'sigma', 'ξ': 'xi', 'φ': 'phi', 'ψ': 'psi', 'μ': 'mu', 'θ': 'theta', 'ω': 'omega', 'ε': 'epsilon', 'τ': 'tau', 'κ': 'kappa', 'η': 'eta'}
FUNCS = {k: getattr(sp, k) for k in ('sin', 'cos', 'tan', 'exp', 'log', 'sqrt', 'gamma', 'zeta', 'besselj', 'Ei', 'li', 'erf', 'sinh', 'cosh', 'tanh', 'atan', 'asin', 'acos', 'factorial', 'binomial', 'Abs', 'sign', 'floor', 'ceiling', 'Sum', 'Product', 'Integral', 'Derivative', 'Function', 'pi', 'E', 'I', 'oo', 'diff', 'integrate', 'polylog', 'dirichlet_eta', 'loggamma', 'primepi', 'prime')}
FUNCS['ln'] = sp.log

def normalise(text):
    t = text.strip()
    for a, b in UNI.items(): t = t.replace(a, b)
    t = re.sub(r'(\w)\s*\^\s*', r'\1^', t)
    return t

KEEP = {'pi', 'oo'}
def _locals(part):
    """every identifier is a plain symbol unless it is a known function or constant (so N, E, S, Q, O are symbols, not sympy objects)"""
    d = {}
    for name in set(re.findall(r'[A-Za-z_][A-Za-z_0-9]*', part)):
        if name in FUNCS and name not in ('E', 'I') and (name in KEEP or callable(FUNCS[name])): d[name] = FUNCS[name]
        else: d[name] = sp.Symbol(name)
    return d

def parse(text):
    """-> list of dict(text, lhs, rhs, residual, kind) ; raises ValueError with a plain message"""
    t = normalise(text)
    if any(b in t for b in BAD): raise ValueError('refused: the text contains code-like tokens (__, import, lambda, exec, eval, open)')
    out = []
    for part in [p.strip() for p in re.split(r'[;\n]+', t) if p.strip()]:
        rel = None
        for op in ('<=', '>=', '==', '=', '<', '>'):
            if op in part and not (op == '=' and ('<=' in part or '>=' in part or '==' in part)):
                rel = op; break
        try:
            if rel:
                l, r = part.split(rel, 1); L = parse_expr(l, local_dict=_locals(part), transformations=TRANS); R_ = parse_expr(r, local_dict=_locals(part), transformations=TRANS)
                out.append(dict(text=part, lhs=L, rhs=R_, rel='=' if rel in ('=', '==') else rel, residual=(L - R_) if rel in ('=', '==') else None))
            else:
                E = parse_expr(part, local_dict=_locals(part), transformations=TRANS); out.append(dict(text=part, lhs=E, rhs=None, rel=None, residual=None))
        except Exception as e: raise ValueError(f'could not read "{part}": {type(e).__name__}: {e}')
    return out

def symbols(eq):
    ex = [eq['lhs']] + ([eq['rhs']] if eq['rhs'] is not None else [])
    return sorted({str(s) for e in ex for s in e.free_symbols})

def functions(eq):
    ex = [eq['lhs']] + ([eq['rhs']] if eq['rhs'] is not None else [])
    return sorted({type(f).__name__ for e in ex for f in e.atoms(sp.Function)} | {type(f).__name__ for e in ex for f in e.atoms(sp.Derivative)} | ({'Sum'} if any(e.has(sp.Sum) for e in ex) else set()) | ({'Product'} if any(e.has(sp.Product) for e in ex) else set()))

def classify(eq):
    """algebraic (degree) / transcendental (which functions) / differential (order) / series-product / identity / inequality"""
    ex = eq['residual'] if eq['residual'] is not None else eq['lhs']; c = []
    if eq['rel'] in ('<', '>', '<=', '>='): c.append('inequality')
    if ex.has(sp.Derivative): c.append('differential (order %d)' % max((len(d.variables) for d in ex.atoms(sp.Derivative)), default=1))
    if ex.has(sp.Sum) or ex.has(sp.Product): c.append('series/product')
    fs = [f for f in functions(eq) if f not in ('Derivative', 'Sum', 'Product')]
    if fs: c.append('transcendental: ' + ', '.join(fs))
    if not fs and not ex.has(sp.Derivative):
        try: c.append('algebraic (polynomial degree %d)' % sp.Poly(ex, *ex.free_symbols).total_degree() if ex.free_symbols else 'constant')
        except Exception: c.append('algebraic (rational/radical)')
    if eq['residual'] is not None:
        try:
            if sp.simplify(eq['residual']) == 0: c.append('identity (true for all values)')
        except Exception: pass
    return c

def solve(eq, var=None):
    """symbolic solutions in their simplest form, else None"""
    if eq['residual'] is None: return None
    syms = sorted(eq['residual'].free_symbols, key=str)
    v = sp.Symbol(var) if var else (sp.Symbol(str(eq['lhs'])) if eq['lhs'].is_Symbol else (syms[0] if syms else None))
    if v is None: return None
    try:
        sols = sp.solve(eq['residual'], v, dict=False)
        return dict(var=str(v), solutions=[str(sp.nsimplify(sp.simplify(s))) for s in sols[:6]])
    except Exception as e: return dict(var=str(v), error=f'{type(e).__name__}')

UFE_ALIASES = {'N': 'infl_Nstar', 'Nstar': 'infl_Nstar', 'n_s': 'infl_ns', 'ns': 'infl_ns', 'r': 'r_infl', 'M_s': 'M_s_in', 'Ms': 'M_s_in', 'H': 'H_INF', 'Vol': 'Vol', 'V': 'Vol',
               'g_s': 'gs_m', 'W0': 'W0', 'm32': 'm32', 'T_rh': 'T_rh', 'xi': 'xi_D', 'f_a': 'f_a_GeV', 'm_a': 'm_a_eV', 'M_W': 'MW_pred', 'eta_B': 'eta_B'}
def ufe_match(eq, ufe_names=None):
    """each symbol -> the UFE quantity it names (direct name or alias), when one exists"""
    out = {}
    for s in symbols(eq):
        if ufe_names and s in ufe_names: out[s] = s
        elif s in UFE_ALIASES and (ufe_names is None or UFE_ALIASES[s] in ufe_names): out[s] = UFE_ALIASES[s]
    return out

def dissect(eq, subs=None, depth=6):
    """equation -> sides -> terms -> factors (values at subs when given)"""
    subs = {sp.Symbol(k): v for k, v in (subs or {}).items()}
    sides = [XT.from_sympy(eq['lhs'], subs, depth)] + ([XT.from_sympy(eq['rhs'], subs, depth)] if eq['rhs'] is not None else [])
    for s, nm in zip(sides, ('left', 'right')): s['label'] = f'{nm}: ' + s['label']
    return dict(label=eq['text'], src=eq['text'], value=None, op='equation', share=None, children=sides, note=eq['rel'])

def numeric(eq, which='residual', modules='mpmath'):
    ex = eq[which] if eq.get(which) is not None else eq['lhs']; syms = sorted(ex.free_symbols, key=str)
    return sp.lambdify(syms, ex, modules=modules), [str(s) for s in syms]
