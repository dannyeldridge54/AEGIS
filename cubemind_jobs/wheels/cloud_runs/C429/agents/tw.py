"""Locked lens test (see PREREG.txt): do twisted (1,1) moduli of the lead LG model sit on the mod-9 doubling cycle?
Run: python3 tw.py [N_null=200]      test: python3 tw.py --test"""
import sys, random, itertools, math, signal
from fractions import Fraction as Fr
sys.path.insert(0, '/tmp/claude-0/agentA')
import count as C

D9 = {1, 2, 4, 5, 7, 8}

# ---- cache Groebner bases (pure function of block exps, wts, deg)
_orig = C.block_jac_basis; _cache = {}
def _cached(block_exp, wts, deg):
    key = (tuple(block_exp), tuple(wts), deg)
    if key not in _cache: _cache[key] = _orig(block_exp, wts, deg)
    return _cache[key]
C.block_jac_basis = _cached

def states(wexp, wts, d):
    """(sector k, monomial m) for all (1,1) states, via count.vafa logic"""
    _, sect = C.vafa(wexp, wts, d)
    return [(k, m) for k, v in sect.items() for m, _ in v]

def labels(st, wts, d):
    k, m = st; dm = sum(a * w for a, w in zip(m, wts))
    return {'L1': k % 9, 'L2': dm % 9, 'L3': (k + dm) % 9}

def T(vals): return sum(v in D9 for v in vals) / len(vals) if vals else None

def step_stat(res_seq):
    seq = [r for i, r in enumerate(res_seq) if i == 0 or r != res_seq[i - 1]]
    st = [(a, b) for a, b in zip(seq, seq[1:])]
    return (sum(b in ((2 * a) % 9, (5 * a) % 9) for a, b in st) / len(st)) if st else None

def analyse(wexp, wts, d):
    allst = states(wexp, wts, d)
    tw = sorted(s for s in allst if s[0] != 0); un = [s for s in allst if s[0] == 0]
    out = {'n_tw': len(tw), 'n_un': len(un)}
    for L in ('L1', 'L2', 'L3'):
        rt = [labels(s, wts, d)[L] for s in tw]; ru = [labels(s, wts, d)[L] for s in un]
        out[L] = {'tw_res': rt, 'T_tw': T(rt), 'S_tw': step_stat(rt), 'T_un': T(ru)}
    return out

# ---- invertible CY LG enumeration
def block_q(kind, a):
    n = len(a); E = [[0] * n for _ in range(n)]
    for i in range(n):
        E[i][i] = a[i]
        if i + 1 < n: E[i][i + 1] = 1
    if kind == 'L': E[n - 1][0] = 1
    M = [[Fr(x) for x in row] + [Fr(1)] for row in E]       # solve E q = 1
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    q = tuple(M[i][n] / M[i][i] for i in range(n))
    return (q, E) if all(0 < x < Fr(1, 2) for x in q) else None

BOUND = {1: 40, 2: 40, 3: 15, 4: 8, 5: 6}
def blocks_of_size(n):
    out = []
    for a in itertools.product(range(2, BOUND[n] + 1), repeat=n):
        for kind in (('F',) if n == 1 else ('C', 'L')):
            if kind == 'L' and n >= 2 and a != min(a[i:] + a[:i] for i in range(n)): continue  # loop rotation dedup
            r = block_q(kind, list(a))
            if r: out.append((kind, a, r[0], r[1]))
    return out

def enumerate_models(maxd=120):
    B = {n: blocks_of_size(n) for n in range(1, 6)}
    idx = {n: {} for n in B}
    for n in B:
        for j, b in enumerate(B[n]): idx[n].setdefault(sum(b[2]), []).append(j)
    models = set()
    def parts(n, mx):
        if n == 0: yield []; return
        for s in range(min(n, mx), 0, -1):
            for p in parts(n - s, s): yield [s] + p
    for P in parts(5, 5):
        head, last = P[:-1], P[-1]
        ranges = [range(len(B[s])) for s in head]
        for combo in itertools.product(*ranges):
            # unordered: require nondecreasing indices within equal sizes
            if any(head[i] == head[i + 1] and combo[i] > combo[i + 1] for i in range(len(head) - 1)): continue
            s = sum(sum(B[h][c][2]) for h, c in zip(head, combo))
            if s >= 1: continue
            for j in idx[last].get(1 - s, []):
                key = tuple(sorted([(h, c) for h, c in zip(head, combo)] + [(last, j)]))
                models.add(key)
    res = []
    for key in models:
        q = [x for h, c in key for x in B[h][c][2]]
        d = math.lcm(*[x.denominator for x in q])
        if d <= maxd: res.append((key, B))
    return res, B

def to_W(key, B):
    wexp, q, off = [], [], 0
    for h, c in key:
        kind, a, qb, E = B[h][c]
        for row in E: wexp.append(tuple([0] * off + row + [0] * (5 - off - h)))
        q += qb; off += h
    d = math.lcm(*[x.denominator for x in q])
    return wexp, tuple(int(x * d) for x in q), d

class TO(Exception): pass
def _alarm(*_): raise TO()

def main(N=200):
    lead = analyse(C.W_EXP, C.WTS, C.D)
    print('LEAD', lead)
    obs = {L: lead[L]['T_tw'] for L in ('L1', 'L2', 'L3')}
    obsS = {L: lead[L]['S_tw'] for L in ('L1', 'L2', 'L3')}
    print('L0 (d*q_R mod 9) for every (1,1) state:', C.D % 9)
    print('N1 polynomial-moduli T:', {L: lead[L]['T_un'] for L in obs})
    models, B = enumerate_models()
    models.sort(key=lambda kb: kb[0])
    print('enumerated invertible CY models (d<=120):', len(models))
    rng = random.Random(12345); order = list(range(len(models))); rng.shuffle(order)
    null, tried, skipped = [], 0, 0
    signal.signal(signal.SIGALRM, _alarm)
    for i in order:
        if len(null) >= N: break
        wexp, wts, d = to_W(*models[i])
        if sorted(wts) == sorted(C.WTS) and d == C.D: continue
        tried += 1
        try:
            signal.alarm(20); r = analyse(wexp, wts, d); signal.alarm(0)
        except Exception:
            signal.alarm(0); skipped += 1; continue
        if r['n_tw'] >= 1: null.append((wts, d, r))
    print(f'null: tried {tried}, errors/timeouts {skipped}, kept (>=1 twisted) {len(null)}')
    ps = {}
    for L in obs:
        Tn = [r[L]['T_tw'] for _, _, r in null]
        ps[L] = (1 + sum(t >= obs[L] - 1e-12 for t in Tn)) / (1 + len(Tn))
        Sn = [r[L]['S_tw'] for _, _, r in null if r[L]['S_tw'] is not None]
        pS = (1 + sum(s >= obsS[L] - 1e-12 for s in Sn)) / (1 + len(Sn)) if obsS[L] is not None else None
        print(f'{L}: obs residues {lead[L]["tw_res"]} T={obs[L]:.3f}  null mean T={sum(Tn)/len(Tn):.3f}  p={ps[L]:.4f} | step S obs={obsS[L]} p_S={pS}')
    pc = min(1.0, min(3 * p for p in ps.values()))
    print(f'p_min_corr = {pc:.4f} ->', 'LENS-MATCH' if pc < 0.01 else 'LENS-HINT' if pc < 0.05 else 'LENS-NULL')
    # context: Z12 corner weights (7,2,3)
    for m in (12, 9):
        orb = {}
        for w in (7, 2, 3):
            x, o = w % m, []
            while x not in o: o.append(x); x = 2 * x % m
            orb[w] = o
        print(f'x2 orbits mod {m}:', orb)
    return pc

def test():
    lead = analyse(C.W_EXP, C.WTS, C.D)
    assert lead['n_tw'] == 6 and lead['n_un'] == 43, lead
    assert sorted(lead['L1']['tw_res']) == [1, 1, 2, 2, 6, 6]
    assert block_q('F', [5])[0] == (Fr(1, 5),)
    q = block_q('C', [4, 15])[0]; assert q == (Fr(7, 30), Fr(1, 15)), q
    w, wts, d = to_W(((1, 0),) * 5, {1: [('F', (5,), (Fr(1, 5),), [[5]])]})
    assert d == 5 and wts == (1,) * 5
    print('tests OK')

if __name__ == '__main__':
    if '--test' in sys.argv: test()
    else: main(int(sys.argv[1]) if len(sys.argv) > 1 else 200)
