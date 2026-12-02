"""THE SIEVE - exit checks T1-T9 (SIEVE_MASTER_PLAN section 9). python -m sieve.tests [--prize] -> cloud_runs/SIEVE_TESTS.json
T9 (the prize suite) runs only with --prize (about 60 s); the runner runs it when the lens code changes."""
import os, sys, json, time, random, shutil
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
os.environ.setdefault('WHEEL_NORECORD', '1')

def T1():
    from sieve import core as CO; P = CO.parity(); return P['PASS'] and P['SIGN_PASS'], {c: (v['score_old'], v['score_new']) for c, v in P.items() if isinstance(v, dict)}
def T2():
    from sieve import ufe_system as US
    S = US.UFESystem('quiver_onehost_lbu'); T = S.expression('U72', 'dark_rec_T_GeV'); M = S.expression('U66', 'MW_pull')
    ok = abs(T['value'] - S.vals['dark_rec_T_GeV']) <= 1e-12*abs(S.vals['dark_rec_T_GeV']) and abs(M['value'] - S.vals['MW_pull']) <= 1e-12
    def sums(t):
        sh = [c['share'] for c in t['children'] if isinstance(c.get('share'), float)]
        good = (not sh) or abs(sum(abs(x) for x in sh) - 1) < 1e-9 or t['op'] not in ('add', 'mul')
        return good and all(sums(c) for c in t['children'])
    return ok and sums(T) and sums(M), dict(u72=T['value'], mw=M['value'])
def T3():
    from sieve import dissect as DS
    D = DS.dissect_ufe('quiver_onehost_lbu'); unplaced = [n for n in D['nodes'] if n.startswith('unplaced')]
    P = D['patterns']; pats = all(P[k] for k in ('P1_pairs', 'P2_shapes', 'P3_comoving', 'P4_knots', 'P5_time_chains'))
    rng = random.Random(1); qs = [n for n, v in D['nodes'].items() if v['layer'] == 'quantity']; ex = []
    for n in rng.sample(qs, 5):
        u = n.split('/')[-2]; q = n.split('/')[-1]; ex.append(len(DS.explain(D, f'{u}:{q}')) > 20)
    return not unplaced and pats and all(ex), dict(unplaced=unplaced, nodes=len(D['nodes']), terms=len(D['terms']), seconds=D['seconds'])
def T4():
    from sieve import dissect as DS
    D = DS.dissect_ufe('quiver_onehost_lbu', with_terms=False); T = D['timeline']; h = {x['z']: x for x in T['densities']}
    rings = [r['ring'] for r in T['rings']]
    ok = rings == ['R1', 'R2', 'R3', 'R4', 'R5', 'R6'] and h[1e6]['radiation'] > 0.9 and h[1]['baryons'] + h[1]['dark_matter'] > 0.5 and h[0]['dark_energy'] > 0.5
    return ok, dict(rings=rings, z1e6_rad=h[1e6]['radiation'], z1_matter=h[1]['baryons'] + h[1]['dark_matter'], z0_de=h[0]['dark_energy'])
def T5():
    from sieve import equation_system as EQ
    ok = True; got = {}
    for t in ('n_s = 1 − 5/(4(N+0.625))', 'E = m c²', 'y = a·x^b', 'ζ(s) = 0'):
        e = EQ.parse(t)[0]; got[t] = str(e['lhs']) + ' = ' + str(e['rhs'])
    ok = EQ.ufe_match(EQ.parse('n_s = 1 - 5/(4(N+0.625))')[0]).get('N') == 'infl_Nstar'
    try: EQ.parse('__import__("os")'); ok = False
    except ValueError: pass
    return ok, got
def T6():
    from sieve import datafit as DF; r = DF.selftest(); return r['PASS'], r
def T7():
    from sieve import agent as AG
    reqs = [dict(verb='examine', text='x^2 - 5x + 6 = 0', cross=False), dict(verb='fit', text='y = a*x', data=dict(x=[1, 2, 3], y=[2, 4, 6.0])),
            dict(verb='compare', texts=['y = a*x', 'y = a*x + b*x^2'], data=dict(x=[1, 2, 3, 4], y=[2, 4, 6, 8.0])), dict(verb='explain', node='U72:dark_rec_T_GeV'),
            dict(verb='query', what='holds', name='U39:lvs_barrier'), dict(verb='timeline'), dict(verb='status'), dict(verb='dissect', text='E = m c^2', values=dict(m=1, c=3)),
            dict(verb='run', steps=[dict(verb='status'), dict(verb='examine', text='y = 2x', cross=False)])]
    res = [AG.handle(r) for r in reqs]; bad = AG.handle('{not json'); unk = AG.handle(dict(verb='nope'))
    return all(r['ok'] for r in res) and not bad['ok'] and not unk['ok'], {r['verb']: a['ok'] for r, a in zip(reqs, res)} | dict(malformed=bad['error'][:60])
def T8():
    from sieve import pack as PK
    shutil.rmtree(os.path.join(HERE, 'cloud_runs', 'packs'), ignore_errors=True)
    a = PK.solve('sequences'); b = PK.solve('sequences')
    return a['truth']['fraction'] >= 0.95 and b['totals']['improved_this_run'] == 0, dict(recovered=a['truth']['fraction'], rerun_improved=b['totals']['improved_this_run'], seconds=a['totals']['seconds'])
def T9():
    from sieve import lenses as LS
    out, ok = {}, True
    for k, f in LS.PRIZE.items():
        r = f(); out[k] = [dict(name=p['name'], PASS=p['PASS'], label=p['label'], value=str(p['value'])[:240]) for p in r]; ok = ok and all(p['PASS'] for p in r) and all(p.get('label') for p in r)
    return ok, out

def T10():
    from sieve import patterns as PT; r = PT.selftest(); return r['PASS'], r

def T11():
    from sieve import lens as LN; r = LN.control(); return r['PASS'], r

def T13():
    """teething of the toric tool (C309): quintic Hodge/chi and hyperplane chi 55, the quintic orientifold x1 -> -x1 (O7 chi 55 + 1 O3 = Lefschetz 56),
    P(1,1,1,6,9)[18] Hodge numbers, and the host a723 reproduces h11 13, h21 49, chi -72 (all cached after the first run)"""
    from sieve import toric as TO
    ok, d = TO.teeth(); h = TO.analyse([7, 2, 12, 6, 3], 30, flip=1, ntri=10, seed=309)
    host = (h['h11'], h['h21'], h['phases'][0]['chi']); d['host'] = host
    return ok and host == (13, 49, -72), d

def T14():
    """teething of the braid (C313): no kick, no vortex = the single thread; a rotated start changes nothing without a vortex; amp -> 0 = LCDM"""
    import braid as BR; return BR.teeth()

def T15():
    """teething of the gravitational-wave tool (C314): NANOGrav amplitude -> Omega, the inflation plateau at r = 0.1, the string plateau at Gmu = 1e-10"""
    import gw as GW; return GW.teeth()

def T16():
    """teething of the modulus decay channels (C318): the C186 control, the sfermion width against 1511.05447 eq 3.45, the rails-off default (n_H = 1, no sfermions)"""
    import moduli_dr as M, math
    c = 0.23; ok1 = M.control()['ok']; ok2 = abs(M.c0_sf(c) - 90*12.25*c**4*math.sqrt(1 - 4*c*c)) < 1e-12 and M.c0_sf(0.6) == 0.0
    ok3 = M.chan(1e13, 4e4, 0.735, 3.0, 0.0, 0.0) == (1.0, 0.0) and M.chan(1e13, 4e4, 0.735, 3.0, 1.0, 1.0)[0] == 3.0
    return ok1 and ok2 and ok3, dict(control=ok1, sfermion_width=ok2, rails_default=ok3)

def T17():
    """teething of the flavour flat direction (C322/C323): closed form = numerical minimum (n = 4, 5), the inverse kappa map"""
    import flatdir as FD; return FD.teeth()

def T18():
    """teething of the flux-vacuum solver (C324): integer symplectic monodromy and exact quintic vacua (|DW| < 1e-9)"""
    import fluxvac as FV; a, da = FV.teeth(); b, db = FV.teeth_fast(); return a and b, dict(slow=da, fast=db)

def T19():
    """teething of the plasma binding (C328): the field's dark plasma mass reproduces the C328 run and sits inside the measured window"""
    import field as F, json, os
    r = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cloud_runs', 'C328_plasma_binding.json')))
    m = F.dark_plasma_mass(1.0826, 567885.375, 5509.336, 0.2); ok = 2.5e-15 < m < 0.1 and abs(m/r['omega_p_GeV'] - 1) < 0.05
    return ok, dict(m_GeV=m, run=r['omega_p_GeV'])

def T20():
    """teething of the condensate balance point (C331): Lambda_hid = sqrt(m_soft M_s) inside the measured hid window (0.001-0.079 of the LVS scale)"""
    import math, scales as S
    Vol, m32, p, W0, gs = 41491.40973884928, 4.072e13, 0.735, 10.0, 0.121; ms = m32*Vol**(-p); Ms = S.MS(Vol, gs)
    hid = math.sqrt(ms*Ms)/(2.435e18*(W0/Vol**2)**(1/3)); return 0.001 <= hid <= 0.079, dict(hid=hid)

def T21():
    """teething of the knob map (C341): the bisected edge of a single-tie knob (btau) lands within one grid step of the direct C340 sweep"""
    from sieve import knobmap as KM
    return KM.teeth()

def T22():
    """teething of the stepper (C343): a wire factor of 1 reproduces the board; a light broken on purpose (b_tau, knob x1.6) is stepped back IN"""
    from sieve import stepper as SP
    return SP.teeth()

def T23():
    """teething of C344: (1) the loop-inflation r formula reproduces the paper's benchmark Table-1 r; (2) a stale CMB cache counts as pending, not broken; (3) the reheating inflaton mass rule is the same in both places of field.py"""
    import field as F, inspect
    ok1, r = F.loop_teeth(); from sieve import stepper as SP
    ok2 = SP.pending(dict(values=dict(cmb_stale=1.0))) == {'U76:cmb_spectra'} and SP.pending(dict(values=dict(cmb_stale=0.0))) == set()
    src = inspect.getsource(F); ok3 = src.count("in ('blowup', 'loopblowup') else 0.866*H") >= 2
    return ok1 and ok2 and ok3, dict(benchmark_r=r, pending=ok2, reheating_rule=ok3)

def T24():
    """teething of the code itself (C344 balance): every engine file compiles (catches an edit that cut a line in half)"""
    import glob, os
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bad = []
    for f in glob.glob(os.path.join(H, '*.py')) + glob.glob(os.path.join(H, 'sieve', '*.py')):
        try: compile(open(f, encoding='utf-8', errors='replace').read(), f, 'exec')
        except SyntaxError: bad.append(os.path.basename(f))
    return not bad, dict(files_bad=bad)

def T25():
    """teething of the CMB memo (C344 speed): a memo hit returns exactly what a fresh likelihood call returns"""
    import importlib, sys, os
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H); M = importlib.import_module('c294_cmb')
    p = dict(H0=67.4, ombh2=0.02237, omch2=0.12, mnu=0.06, nnu=3.044, ns=0.965, r=0.0)
    fresh = M._chi2_profiled(p); first = M.chi2_profiled(p); again = M.chi2_profiled(p)
    return abs(fresh[0] - first[0]) < 1e-9 and first == again, dict(chi2=fresh[0], hit=first == again)

def T26():
    """teething of the whole front door (C344): an equation goes in (dry spec C286_reentry) and passes parse, control, one point, refit and the stepping stage"""
    import json, os
    from sieve import intake as I
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rep = I.examine(json.load(open(os.path.join(H, 'sieve', 'specs', 'C286_reentry.json'))), cands=['quiver_onehost_lbu'], log=lambda *a: None)
    st = {k: (v.get('PASS') if isinstance(v, dict) else v) for k, v in rep['stages'].items()}
    return all(st.get(k) for k in ('F0', 'F1', 'F2', 'F3_F4', 'F5_step')), st

def T27():
    """teething of the multi-axial probe (C346): a one-knob direction walked out and in lands on that knob's own edges"""
    from sieve import axes as AX
    return AX.teeth()

def T28():
    """teething of the cube (C347): the identity orientation is the record, flip twice = identity, fold is idempotent, turn twice = identity"""
    from sieve import cube as CB
    return CB.teeth()

def T29():
    """teething of the string census (C348): a planted product of two values is found, and the fast chance count equals the full list count"""
    from sieve import census as CS
    return CS.teeth()

def T30():
    """teething of the del Pezzo scan (C349): P(1,1,1,6,9)[18] gives its P^2 (dP0: D^3 = 9, c2.D = -6)"""
    from sieve import dpscan as DP
    return DP.teeth()

def T31():
    """teething of C350: the board's flip (weight-12 coordinate) reproduces C309 - its own divisor is an O7, 4 O3-planes, no O5 - and leaves dP3 cycles off the O7 for an E3 (a = 2 pi)"""
    import json, os
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); r = json.load(open(os.path.join(H, 'cloud_runs', 'C350_instanton.json')))['board'][0]
    return r['N_O3'] == [4] and not r['O5'] and len(r['dP3_E3_a2pi']) >= 1 and r['same_all_phases'], r

def T32():
    """teething of the multi-moduli flux solver (C351): with one modulus it equals fluxvac's D_z W to 1e-10 and finds quintic vacua"""
    import sys, os, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import fluxmm as FM
    return FM.teeth()

def T33():
    """teething of the onion ladder (C352): every scored light gets one level; the volume reaches from the first ring to the sky today"""
    from sieve import onion as ON
    return ON.teeth()

def T34():
    """teething of the universal scale toggles (C355): scale 1 is the record; a scaled output reaches its readers; the record's 'scale:' toggle equals the call; the board restores"""
    from sieve import scales as SC
    return SC.teeth()

def T35():
    """teething of the rigorous layer (C356): x - sin x > 0 on [0.01, 2] is PROVEN by ball arithmetic in layers; exactly 10 zeros proven on the critical line up to T = 50"""
    from sieve import rigorous as RG
    return RG.teeth()

def T36():
    """teething of the geometry ladder (C357): the quintic's polytope is a 4-simplex (5, 10, 10, 5 faces) and every ladder turns inside out on its mirror"""
    from sieve import ladder as LD
    return LD.teeth()

def T37():
    """teething of the dark-proton drift (C363): beta = 0 is the record; today's units see no change; the out-in anchor fixes the early value instead of today's"""
    import json, os, warnings; warnings.filterwarnings('ignore'); import coupled2 as Q2
    from sieve import core as CO
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = CO.Core(); st = json.load(open(os.path.join(H, 'cloud_runs', 'C191_fitall_quiver_onehost_lbu.json')))['state']
    b = C.evaluate('quiver_onehost_lbu', st); z = C.evaluate('quiver_onehost_lbu', dict(st, dark_drift=1, dd_shape=0, dd_slope=1.2, dd_beta=0.0, dd_growing=0))
    f_today, f_early = Q2.drift_factor('exp', 1.2, -0.066, False, 1e-13), Q2.drift_factor('exp', 1.2, -0.066, False, 1.0)
    back = C.evaluate('quiver_onehost_lbu', st)['lights'] == b['lights']
    return z['lights'] == b['lights'] and abs(f_today - 1) < 1e-9 and f_early > 1 and back, dict(identity=z['lights'] == b['lights'], today=f_today, early=f_early, restored=back)

def T38():
    """teething of the coupled dark energy rail (C364): off = the record exactly; on = the scalar axion is read on the canonical field (never phantom) and goes IN"""
    import json, os, warnings; warnings.filterwarnings('ignore')
    from sieve import core as CO
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = CO.Core(); st = json.load(open(os.path.join(H, 'cloud_runs', 'C191_fitall_quiver_onehost_lbu.json')))['state']
    b = C.evaluate('quiver_onehost_lbu', st); s2 = dict(st, coupled_de=1, dark_drift=1, dd_anchor=1, dd_shape=0, dd_slope=1.2, dd_beta=-0.066, dd_growing=0); s2.pop('knob_w0', None); s2.pop('knob_wa', None)
    e = C.evaluate('quiver_onehost_lbu', s2); off = C.evaluate('quiver_onehost_lbu', dict(st, coupled_de=0))['lights'] == b['lights']
    return off and e['lights'].get('U63:scalar_axion') == 'IN', dict(off_is_record=off, U63_on=e['lights'].get('U63:scalar_axion'))

def T39():
    """teething of the vacuum ledger (C365): the observed scale against itself is 0 digits; a planted exact tie is found; the board unit reports without crashing"""
    import vacuum as V
    return V.teeth()

def T40():
    """teething of the dark families (C369): every dark family is its visible family dilated, so the hexagon (Koide) value is carried over exactly"""
    import vacuum as V
    r = V.u81(5.7e5, 5.7e5, 1.0, 0.0100, 0.0549, 0.0636); Ql = V._Q([V._VIS[k] for k in ('e', 'mu', 'tau')])
    return abs(r['dark_Q_leptons'] - Ql) < 1e-12 and abs(r['dark_eD_GeV']/V._VIS['e'] - 5.7e5) < 1e-6, dict(Q=r['dark_Q_leptons'])

def T41():
    """teething of the rigorous zero count (C370): exactly 10 zeros below T = 50 and 29 below T = 100, every one proven on the critical line"""
    from sieve import rigorous as RG
    a, b = RG.all_on_line(50.0), RG.all_on_line(100.0)
    return a['all_on_the_line'] and a['proven_total'] == 10 and b['all_on_the_line'] and b['proven_total'] == 29, dict(T50=a['proven_total'], T100=b['proven_total'])

def T42():
    """teething of the polygon rung (C371): the search found 16 reflexive polygons and every one obeys the 12 rule with its dual"""
    import json, os
    from sieve import ladder as LD
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); return LD.polygon_teeth(json.load(open(os.path.join(H, 'cloud_runs', 'C371_polygons.json'))))

def T43():
    """teething of the blow-up framework (C372): the solver matches the exact CLM solution to 1e-8 and finds the blow-up time T* = 2 to 1%"""
    from sieve import blowup as BU
    return BU.teeth()

def T44():
    """teething of the dimension ladder (C373): elliptic curve, K3 (h11 = 20), our host (13, 49), the sextic fourfold (h31 = 426, chi = 2610) - one tool for every rung"""
    from sieve import ladder as LD
    return LD.rung_teeth()

def T45():
    """teething of the blow-up family (C374): a = 0 (CLM) blows up near T* = 2; a = 1 with w0 = cos x is an exact steady state (no growth)"""
    from sieve import blowup as BU
    F = {x['a']: x for x in BU.family((0.0, 1.0))}
    return F[0.0]['verdict'] == 'blow-up' and abs(F[0.0]['T_star'] - 2) < 0.05 and F[1.0]['runs'][512]['growth'] < 1.01, dict(T0=F[0.0]['T_star'], growth_a1=F[1.0]['runs'][512]['growth'])

def T46():
    """teething of the instanton-corrected flux solver (C375): with no invariants it is the LCS solver exactly; with invariants D_a W matches a numerical derivative to 1e-6"""
    import sys, os, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import fluxmm as FM
    return FM.teeth_inst()

def T47():
    """teething of the opposite turn (C376): a quintic vacuum turned the other way (z -> -conj z) with its integer flux map is again a vacuum, same W0 and tadpole"""
    import sys, os, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import fluxvac as FV
    return FV.cp_teeth()

def T48():
    """teething of the throat scan (C376): GKP z_cf = exp(-2 pi K/(g_s M)) at M = 10, K = 1, g_s = 0.1 is e^(-2 pi); deeper throats lift less"""
    import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import conifold as CF
    z = math.exp(-2*math.pi*1/(0.1*10)); ok1 = abs(math.log10(z) + 2*math.pi/math.log(10)) < 1e-12
    R = CF.throats(); mono = all(a['log10_uplift_over_lvs'] >= b['log10_uplift_over_lvs'] for a in R['hits'] for b in R['hits'] if a['M'] == b['M'] and a['K'] < b['K'])
    return ok1 and mono and len(R['hits']) > 0, dict(z_check=ok1, deeper_lifts_less=mono, hits=len(R['hits']))

def T49():
    """teething of the built-backwards flux search (C378): the lattice rebuilds a planted quintic vacuum; the traced path returns to a planted vacuum on the quintic AND on the
    full 43-modulus mirror with instantons; the acceptance gate refuses an unconverged row; Hodge length = 2 x tadpole on known vacua; the arclength (fold) catcher returns a
    planted mirror path; the board reads the record at the record W0, g_s"""
    import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import inverse_flux as IF
    return IF.teeth_full()

def _run_one(name):
    import time as _t; t0 = _t.time()
    try: ok, info = globals()[name]()
    except Exception as e: ok, info = False, f'{type(e).__name__}: {e}'
    return name, bool(ok), round(_t.time() - t0, 1), (info if isinstance(info, (dict, list, str, int, float, bool, type(None))) else str(info))

try: _LAST = {k: v.get('seconds', 1.0) for k, v in json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cloud_runs', 'SIEVE_TESTS.json'))).items() if isinstance(v, dict)}
except Exception: _LAST = {}

def T12():
    """teething of the background jobs: a good CMB result passes its check, a broken one (NaN, wrong scale) is withheld"""
    from sieve import jobs as JB
    good = dict(key='k', dchi2=3.0, lcdm=dict(chi2=590.0), ufe=dict(chi2=593.0)); bad = dict(key='k', dchi2=float('nan'), lcdm=dict(chi2=590.0), ufe=dict(chi2=float('nan')))
    far = dict(key='k', dchi2=1.0, lcdm=dict(chi2=5.0), ufe=dict(chi2=6.0))
    ok = JB._check_cmb(good) and not JB._check_cmb(bad) and not JB._check_cmb(far) and JB._check_mcmc(dict(samples=500, acceptance=0.3, marginals={'W0': {'p50': 10.0}})) \
         and not JB._check_mcmc(dict(samples=500, acceptance=0.0, marginals={}))
    import tempfile, json as _j, time as _t   # a job that dies without new output must keep the last good result; a fresh bad output is withheld
    d = tempfile.mkdtemp(); out = os.path.join(d, 'r.json'); _j.dump(good, open(out, 'w')); saved = dict(JB.JOBS); HERE0 = JB.HERE
    try:
        JB.HERE = d; JB.JOBS = {'t': dict(key=lambda: 'k', cmd=[], out='r.json', check=JB._check_cmb)}
        S1 = {'t': dict(key='k', pid=999999999, t0=_t.time() + 100)}; r1 = JB.validate(S1); kept = os.path.exists(out)
        rerun = S1['t'].get('key') is None   # a killed run (no fresh output) must clear its key so the next kick reruns it (container-restart bug, 12:45)
        _j.dump(bad, open(out, 'w')); r2 = JB.validate({'t': dict(key='k', pid=999999999, t0=0)}); withheld = os.path.exists(out + '.failed') and not os.path.exists(out)
    finally: JB.JOBS = saved; JB.HERE = HERE0
    ok = ok and kept and withheld and rerun
    return ok, dict(good=JB._check_cmb(good), bad=JB._check_cmb(bad), far=JB._check_cmb(far), died_keeps=kept, bad_withheld=withheld, killed_reruns=rerun)

if __name__ == '__main__':
    tests = [T1, T2, T3, T4, T5, T6, T7, T8, T10, T11, T12, T13, T14, T15, T16, T17, T18, T19, T20, T21, T22, T23, T24, T25, T26, T27, T28, T29, T30, T31, T32, T33, T34, T35, T36, T37, T38, T39, T40, T41, T42, T43, T44, T45, T46, T47, T48] + ([T9] if '--prize' in sys.argv else []) + ([T49] if '--heavy' in sys.argv else [])   # T49 (C378 teeth, ~3 GB) only on demand: in the per-cycle pool it ran the container out of memory and hung the runner; res = {}
    # C359 speed: the tests are independent, so they run on every core at once (longest first); each returns (name, PASS, seconds, info)
    from multiprocessing import Pool
    order = sorted(tests, key=lambda t: -_LAST.get(t.__name__, 1.0)); names = {t.__name__: t for t in tests}
    with Pool(os.cpu_count() or 2) as P:
        for name, ok, sec, info in P.imap_unordered(_run_one, [t.__name__ for t in order]):
            res[name] = dict(PASS=bool(ok), seconds=sec, info=info); print(name, 'PASS' if ok else 'FAIL', sec, 's', str(info)[:300], flush=True)
    res = {k: res[k] for k in [t.__name__ for t in tests] if k in res}
    res['summary'] = f"{sum(v['PASS'] for v in res.values())}/{len(tests)} PASS"
    fn = os.path.join(HERE, 'cloud_runs', 'SIEVE_TESTS.json')
    if '--prize' not in sys.argv and os.path.exists(fn):
        old = json.load(open(fn))
        if 'T9' in old: res['T9'] = old['T9']   # keep the last prize-suite result
    json.dump(res, open(fn, 'w'), indent=1, default=str); print(res['summary'])
