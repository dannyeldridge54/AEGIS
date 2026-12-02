"""Kind registry: kind -> run, teeth, validate, golden. Teeth run once per worker process; a kind with failed teeth is disabled."""
import sympy as sp
from . import interior as R, algebra as A, vortex as V

def teeth_point_scan():
    x = sp.symbols('x1:6'); spec = [(x[i] ** 5, (x[i],), (1,)) for i in range(5)]
    blocks, allvars, w, W, rows = R.setup(spec, 5, 101); G, _ = R.exponent_group(rows); basis = R.full_basis(blocks, 5)
    GSL = [q for q in G if sum(q) % 1 == 0]; inv = [c for c in basis if all(R.character(c, q, blocks) == 0 for q in GSL)]
    pc, _ = R.poincare_coeff(w, 5, 5)
    t1 = len(G) == 3125 and len(basis) == 101 == pc and len(inv) == 1 and R.yukawa(blocks, inv[0], inv[0], inv[0]) != 0
    spec2 = A.spec_of([[0, 4, 1], [1, 15, None], [2, 2, 3], [3, 5, None], [4, 10, None]])
    bl = [A.block(*b) for b in spec2]; ww = [v for b in bl for v in b.w]
    rows2 = [list(m) for m in sp.Poly(sum(b[0] for b in spec2), *[v for b in bl for v in b.vars]).monoms()]
    G2, det2 = R.exponent_group(rows2); pc2, mu2 = R.poincare_coeff(ww, 30, 30); tot = 1
    for b in bl: tot *= len(b.basis)
    t2 = len(G2) == 6000 == det2 and len(R.full_basis(bl, 30)) == pc2 == 43 and tot == mu2 == 2484
    t3 = A.rank_modp([[1, 2], [2, 4]]) == 1 and A.rank_modp([[1, 0], [0, A.P - 1]]) == 2
    return bool(t1 and t2 and t3), dict(quintic=t1, lead_host=t2, modp=t3)

def validate_point_scan(d):
    need = ('W', 'dim_R30', 'h_inv', 'rank', 'involutions', 'draws_agree')
    if any(k not in d for k in need): return False, 'missing keys'
    if not d['draws_agree']: return False, 'two random draws disagree on a rank'
    if not (0 <= d['rank'] <= d['dim_R30']) or d['dim_R30'] != 43: return False, 'rank/dimension out of range'
    if any(not (0 <= i['rank'] <= i['h21_minus_poly']) for i in d['involutions']): return False, 'involution rank out of range'
    return True, 'ok'

GOLDEN = {'point_scan': ([[0, 4, 1], [1, 15, None], [2, 2, 3], [3, 5, None], [4, 10, None]],
                         lambda d: d['rank'] == 35 and sorted(i['rank'] for i in d['involutions']) == [27, 32])}

KINDS = {'point_scan': dict(run=lambda p: A.point_scan(p['terms']), teeth=teeth_point_scan, validate=validate_point_scan,
                            golden=lambda: GOLDEN['point_scan'][1](A.point_scan(GOLDEN['point_scan'][0])),
                            score=lambda d: (d['rank'] / max(d['dim_R30'], 1) + max((i['rank'] / max(i['h21_minus_poly'], 1) for i in d['involutions']), default=0)) / 2)}

def _vstage(p): return V.stage(p['strand'], p['i'])
def _vval(d):
    ok = all(k in d for k in ('stage', 'T_GeV', 'spin_rate_H_per_s', 'ledger')) and d['spin_rate_H_per_s'] > 0
    return ok, 'ok' if ok else 'missing keys or non-positive rate'
KINDS['vortex_stage'] = dict(run=_vstage, teeth=lambda: (V.teeth_stage(), dict(branch=V.teeth_branch(), confine=V.teeth_confine())), validate=_vval,
                             golden=lambda: V.stage('visible', 0)['ledger']['family']['Q (quark doublet)']['n'] == 6, score=lambda d: 1.0)
