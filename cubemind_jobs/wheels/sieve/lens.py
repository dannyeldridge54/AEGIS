"""THE SIEVE - lens layer (SIEVE_MASTER_PLAN 16.3). Danny's lenses as one registry, run over the dissection already in memory.
Each lens: source (Danny's words), label (FACT = exact math/physics, ANALOGY = organising, TEST = scored with a null), and for TEST lenses a vectorised
Monte Carlo null with a Holm correction across every lens x set cell. A hit (Holm p < 0.01) is written as a hypothesis for a locked intake test;
nothing a lens finds enters the score unlocked.  python -m sieve.lens [cand] [--control] -> cloud_runs/LENS_<cand>.json"""
import os, sys, json, math, time
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
PHI, SIL = (1 + 5**.5)/2, 1 + 2**.5
NMC, ALPHA = 10000, 0.01

# ---------------------------------------------------------------- the sets of numbers a lens looks at (all dimensionless)
def sets(D, M, V=None):
    out = {}
    vals = V or {}   # geometry counts from the field values (rule: count-type names only; settings, targets, light codes and e-fold numbers left out)
    GEO = ('chi', 'fold_', 'lib_', 'fam_', 'room', 'h11', 'h21', 'tadpole', 'N_D3', 'N_O3', 'n_fam', 'quiver_')
    ints = {k: abs(int(round(x))) for k, x in vals.items() if k.startswith(GEO) and isinstance(x, (int, float)) and not isinstance(x, bool) and x == x
            and abs(x) < 1e7 and abs(x - round(x)) < 1e-12 and abs(round(x)) >= 2}
    out['field_integers'] = dict(kind='int', values=list(ints.values()), labels=list(ints), note='geometry counts the field computes (Euler number, fold Hodge numbers, tadpoles, rooms, library pairs)')
    sc = M.get('scales', {}); chain = [('M_P', 2.435e18), ('M_s', sc.get('M_s_in')), ('m32', sc.get('m32')), ('M_S', sc.get('M_S')), ('T_rh', sc.get('T_rh'))]
    chain = [(a, b) for a, b in chain if isinstance(b, (int, float)) and b > 0]
    out['scale_ladder'] = dict(kind='ratio', values=[chain[i][1]/chain[i + 1][1] for i in range(len(chain) - 1)], labels=[f'{chain[i][0]}/{chain[i + 1][0]}' for i in range(len(chain) - 1)],
                               note='each step down the matter-generation ladder')
    P = D['patterns'].get('P1_pairs', []); r = [(p['pair'], p['ratio']) for p in P if isinstance(p.get('ratio'), (int, float)) and p['ratio'] > 0 and abs(math.log(p['ratio'])) > 1e-9]
    out['mirror_ratios'] = dict(kind='ratio', values=[max(x, 1/x) for _, x in r], labels=[a for a, _ in r], note='dark / visible (folded above 1)')
    f = os.path.join(HERE, 'cloud_runs', 'C290_flavour_ladder.json')
    if os.path.exists(f):
        e = json.load(open(f))['tol_015']['1/4']['H1']['exponents']; V = 41491.40973884925
        out['flavour_ratios'] = dict(kind='ratio', values=[V**p for p in e.values()], labels=list(e), note='inverse flavour ratios (heavy/light) and 1/CKM angles')
    return out

# ---------------------------------------------------------------- test lenses: hit(x) -> bool array; draw(n, x) -> random sets like x
def _near_power(b, tol_rel=0.02):
    return lambda x, **k: np.abs(np.log(x)/np.log(b) - np.round(np.log(x)/np.log(b)))*np.log(b) <= tol_rel
def _vol_lattice(step=0.25, tol=0.15):
    def h(x, Vol=41491.4, **k):
        lv = math.log(Vol); p = np.log(x)/lv; return np.abs(p - step*np.round(p/step))*lv <= tol
    return h
def _member(S): return lambda x, **k: np.isin(np.asarray(x).astype(np.int64), np.array(sorted(S), dtype=np.int64))
def _primes(N):
    s = np.ones(N + 1, bool); s[:2] = False
    for i in range(2, int(N**.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
PR = _primes(10**7)
def _isprime(x, **k): return np.isin(np.asarray(x).astype(np.int64), PR)
def _axis369(x, **k): return np.asarray(x).astype(np.int64) % 3 == 0
def _seq(a, b, f, top=10**7):
    s = [a, b]
    while s[-1] < top: s.append(f(s))
    return set(s)
FIB = _seq(1, 2, lambda s: s[-1] + s[-2]); PELL = _seq(1, 2, lambda s: 2*s[-1] + s[-2])
def _markov(top=10**7):
    seen, front = {(1, 1, 1)}, [(1, 1, 1)]
    while front:
        new = []
        for t in front:
            for i in range(3):
                a = list(t); o = [a[j] for j in range(3) if j != i]; a[i] = 3*o[0]*o[1] - a[i]; s = tuple(sorted(a))
                if s not in seen and max(s) < top: seen.add(s); new.append(s)
        front = new
    return {x for t in seen for x in t}
MARKOV = _markov()

TESTS = {   # lens id -> (applies to set kind, hit function, plain words)
    'L1_golden': ('ratio', _near_power(PHI), 'a whole-number power of the golden ratio (within 2 %)'),
    'L1_silver': ('ratio', _near_power(SIL), 'a whole-number power of the silver ratio (within 2 %)'),
    'L4_vol_quarter': ('ratio', _vol_lattice(0.25), 'a quarter-step power of the volume (the matter-generation ladder)'),
    'L1_primes': ('int', _isprime, 'a prime'),
    'L1_fibonacci': ('int', _member(FIB), 'a Fibonacci number'),
    'L1_pell': ('int', _member(PELL), 'a Pell number'),
    'L3_markov': ('int', _member(MARKOV), 'a Markov number (on the duality tree from the 0-1-2 centre)'),
    'L2_axis369': ('int', _axis369, 'on the vortex 3-6-9 axis (digital root 3, 6 or 9 = charge 0 of Z3)'),
}
READOUTS = {   # FACT / ANALOGY lenses that read existing outputs (no score)
    'L2_vortex_mod3': dict(label='FACT', source='Danny 10:00', reads='C292', words='vortex math mod 3 = the Z3 charges {0,1,2}; the 3-6-9 axis is charge 0, the doubling cycle swings 1-2'),
    'L3_tree': dict(label='FACT', source='Danny 10:02', reads='C293', words='the Seiberg-duality tree of the C3/Z3 quiver is the Markov tree; golden and silver are its outer branches'),
    'L4_unfolding': dict(label='TEST', source='Danny 09:50', reads='C290', words='scales ride Vol powers; family ratios do not (MISS)'),
    'L5_senses': dict(label='FACT', source='Danny 09:56', reads='SENSES_RUNG.json (C291), senses.py (C187/C188)', words='five senses on one atomic rung; dark copy 6.8e5 higher'),
    'L6_seven_bands': dict(label='ANALOGY', source='Danny 09:56', reads='SENSES_RUNG.md', words='colour bands with chakra column; sins column is Danny\'s to fill'),
    'L7_octave': dict(label='FACT', source='C291', reads='SENSES_RUNG.json', words='the visible band is one octave (factor 1.97)'),
    'L8_mirror': dict(label='FACT', source='dissection P1', reads='DISSECT P1_pairs', words='visible and dark side by side; scored through mirror_ratios here'),
    'L9_vitruvian': dict(label='ANALOGY', source='Danny 09:58', reads='-', words='circle (navel) and square (groin): one figure, two centres, like the visible/dark pair; body fractions 1/7, 1/10'),
    'L10_lore': dict(label='ANALOGY', source='AEGIS lenses page', reads='-', words='sky-lore and number traditions; organising only'),
    'L12_three_slits': dict(label='ANALOGY', source='Danny 15:57-16:02', reads='C332_three_slits.json', words='every knob through past, present, future; past threads woven to the centre (g_s/volume); the future threads (w0, wa) are the open end'),
    'L11_prize': dict(label='FACT', source='PRIZE_SUITE.md', reads='sieve.lenses.PRIZE', words='the seven Millennium lenses (numerical evidence, not proofs)'),
}

def _draw(kind, x, n, rng):
    x = np.asarray(x, float); lo, hi = np.log(max(x.min(), 2 if kind == 'int' else 1.0001)), np.log(max(x.max(), 3))
    r = np.exp(rng.uniform(lo, hi, (n, len(x))))
    return np.round(r).astype(np.int64) if kind == 'int' else r

def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0.0]*len(ps); run = 0.0
    for r, i in enumerate(order): run = max(run, min(1.0, (len(ps) - r)*ps[i])); adj[i] = run
    return adj

def run(cand='quiver_onehost_lbu', D=None, M=None, S=None, V=None, seed=16, write=True):
    t = time.time(); rng = np.random.default_rng(seed)
    if D is None: D = json.load(open(os.path.join(HERE, 'cloud_runs', f'DISSECT_{cand}.json')))
    if M is None: M = json.load(open(os.path.join(HERE, 'cloud_runs', 'SYSTEM_MAP.json')))['candidates'].get(cand, {})
    if S is None:
        if V is None:
            try:
                os.environ.setdefault('WHEEL_NORECORD', '1'); from sieve import ufe_system as US; V = US.UFESystem(cand).vals
            except Exception: V = {}
        S = sets(D, M, V)
    cells = []
    for sname, s in S.items():
        x = np.asarray(s['values'], float)
        if len(x) < 3: continue
        for lid, (kind, hit, words) in TESTS.items():
            if kind != s['kind']: continue
            h = hit(x); k = int(h.sum()); R = hit(_draw(kind, x, NMC, rng)).sum(-1); p = float((R >= k).mean()) if k else 1.0
            cells.append(dict(lens=lid, set=sname, n=len(x), hits=k, chance_mean=round(float(R.mean()), 3), p=p, words=words,
                              which=[(s.get('labels') or [None]*len(x))[i] or s['values'][i] for i in np.nonzero(h)[0][:20]]))
    for c, a in zip(cells, holm([c['p'] for c in cells])): c['p_holm'] = a; c['hit'] = a < ALPHA and c['hits'] > c['chance_mean']
    out = dict(candidate=cand, generated=time.strftime('%Y-%m-%d %H:%M'), cells=cells, hits=[c for c in cells if c['hit']], readouts=READOUTS,
               sets={k: dict(n=len(v['values']), kind=v['kind'], note=v['note']) for k, v in S.items()}, seconds=round(time.time() - t, 2),
               rule=f'Monte Carlo null ({NMC} random sets, log-uniform over each set\'s own range), Holm over {len(cells)} cells, hit = Holm p < {ALPHA}')
    if write:
        json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'LENS_{cand}.json'), 'w'), indent=1, default=str)
        hd = os.path.join(HERE, 'sieve', 'specs', 'hypotheses'); os.makedirs(hd, exist_ok=True)
        for c in out['hits']: json.dump(dict(c, status='hypothesis: needs a locked intake spec before any scoring'), open(os.path.join(hd, f"{cand}_{c['lens']}_{c['set']}.json"), 'w'), indent=1, default=str)
    return out

def control():
    """T11: a planted golden chain must hit; pure noise across all cells must give no Holm hit"""
    S = dict(planted=dict(kind='ratio', values=[PHI**n*(1 + 0.003*((-1)**n)) for n in (3, 5, 8, 11, 13, 17, 19, 23)], note='planted phi^n'),
             noise_r=dict(kind='ratio', values=list(np.exp(np.random.default_rng(1).uniform(0, 20, 12))), note='noise'),
             noise_i=dict(kind='int', values=list(np.random.default_rng(2).integers(2, 10**6, 15)), note='noise'))
    o = run(S=S, D={'patterns': {}, 'nodes': {}}, M={}, write=False)
    g = [c for c in o['cells'] if c['set'] == 'planted' and c['lens'] == 'L1_golden'][0]; noise_hits = [c for c in o['cells'] if c['set'].startswith('noise') and c['hit']]
    return dict(PASS=bool(g['hit'] and not noise_hits), planted_p_holm=g['p_holm'], noise_hits=len(noise_hits))

if __name__ == '__main__':
    if '--control' in sys.argv: print(json.dumps(control(), indent=1)); sys.exit()
    o = run(*(a for a in sys.argv[1:2]))
    print(o['rule'], o['seconds'], 's'); print({k: v['n'] for k, v in o['sets'].items()})
    for c in o['cells']: print(f"{c['lens']:16s} {c['set']:16s} {c['hits']:3d}/{c['n']:<3d} chance {c['chance_mean']:6.2f}  p {c['p']:.4f}  holm {c['p_holm']:.3f}{'  HIT' if c['hit'] else ''}")
