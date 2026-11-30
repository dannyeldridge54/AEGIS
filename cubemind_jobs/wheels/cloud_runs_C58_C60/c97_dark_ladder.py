"""C97 dark ladder on fold 45: a weakly coupled hidden brane slot. Hidden SU(N) on an invariant divisor H that misses the visible stacks A, B, C
(no bifundamentals, no tree-level kinetic mixing), D7 tadpole with the visible sector + N(H + H') effective, alpha_h^-1 = tau_H = (vol H/vol B) tau_B >= 2.52
over some point of the D-term Kahler region. Then the dark ladder: Lambda_h = M_s exp(-2 pi tau_H/(3N)), glueball ~ 7 Lambda, rung k = ln(M_P/m)/ln Vol."""
import json, pickle, sys, math, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog
from fold_wheel import FoldWheel
key = ('w1-3-6-13-22d45', 'x4'); c = pickle.load(open(f'ring_cache/{key[0]}_{key[1]}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state'])
f = json.load(open('C90s3_w1-3-6-13-22d45_x4.json'))[0]['found']; lab, Ke, I = W.lab, W.Ke, W.I
A, B, C = (lab.index((f['U4'], -1)), lab.index((f['SpL'], -1)), lab.index((f['SpR'], -1))); F = np.array(f['F'])
rng = np.random.default_rng(7); n = W.GJ.shape[0]; Aeq = (W.GJ @ (F @ Ke[A]))[None, :]; P = []
for t in range(120):
    lp = linprog(rng.normal(size=n), A_ub=-W.CURVE_ROWS, b_ub=-1e-2*np.ones(len(W.curves)), A_eq=Aeq, b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
    if lp.status == 0: P.append(lp.x)
P = np.array(P); P = np.vstack([P] + [w @ P for w in rng.dirichlet(np.ones(len(P)), 600)])
vol = lambda j, X: 0.5*float(np.einsum('ijk,i,j,k', Ke, j @ W.GJ, j @ W.GJ, X))
MP, Vol, tauB = 2.435e18, 1.4385e5, 40.83; Ms = MP/math.sqrt(Vol); LV = math.log(Vol)
cands = [x for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, W.o7) and x not in (A, B, C)]
slots = []
for H in cands:
    meets = [nm for nm, X in (('A', A), ('B', B), ('C', C)) if np.any(np.abs(Ke[H, X]) > 1e-9)]
    if meets: continue
    Hv = I[H] if W.sig[H] == H else I[H] + I[W.sig[H]]
    rat = [vol(j, Hv)/vol(j, I[B]) for j in P if vol(j, I[B]) > 0 and vol(j, Hv) > 0]
    if not rat: continue
    tmax = max(rat)*tauB; Nmax = 0
    for N in range(2, 11):
        if W.d7_tadpole([(A, 4), (B, 1), (C, 1), (H, N)]): Nmax = N
        else: break
    row = dict(D=lab[H][0], invariant=bool(W.sig[H] == H), D3=float(Ke[H, H, H]), chi=float(Ke[H, H, H] + W.c2e[H]), tau_max=tmax, N_max=Nmax, weak=tmax >= 2.52 and Nmax >= 2)
    if row['weak']:
        ladder = {}
        for N in range(2, Nmax + 1):
            tau = tmax; Lam = Ms*math.exp(-2*math.pi*tau/(3*N)); g = 7*Lam
            ladder[N] = dict(Lambda_GeV=Lam, glueball_GeV=g, rung=math.log(MP/g)/LV)
        row['ladder_at_tau_max'] = ladder
    slots.append(row)
weak = [s for s in slots if s['weak']]
print('divisors missing all visible stacks:', len(slots), ' weakly coupled slots:', len(weak))
for s in sorted(slots, key=lambda s: -s['tau_max'])[:8]: print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in s.items() if k != 'ladder_at_tau_max'})
for s in weak[:4]:
    print('slot D%d' % s['D'], {N: ('Lambda %.2e glueball %.2e rung %.2f' % (v['Lambda_GeV'], v['glueball_GeV'], v['rung'])) for N, v in s['ladder_at_tau_max'].items()})
json.dump(dict(slots=slots, Ms=Ms, Vol=Vol), open('C97_dark_ladder.json', 'w'), indent=1, default=float)
print('--- bounce: no decoupled slot. Portal slots: weakly coupled divisors that DO meet visible stacks (bifundamental messengers) ---')
portal = []
for H in [x for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, W.o7) and x not in (A, B, C)]:
    meets = [nm for nm, X in (('A', A), ('B', B), ('C', C)) if np.any(np.abs(Ke[H, X]) > 1e-9)]
    if not meets: continue
    Hv = I[H] if W.sig[H] == H else I[H] + I[W.sig[H]]
    rat = [vol(j, Hv)/vol(j, I[B]) for j in P if vol(j, I[B]) > 0 and vol(j, Hv) > 0]
    if not rat or max(rat)*tauB < 2.52: continue
    Nmax = 0
    for N in range(2, 11):
        if W.d7_tadpole([(A, 4), (B, 1), (C, 1), (H, N)]): Nmax = N
        else: break
    if Nmax < 2: continue
    # chiral messengers with zero flux on H: I_{AH} = int A.H.F_A (bifundamental (4, Nbar)); Sp stacks: vector-like only
    IAH = float((F @ Ke[A]) @ I[H]); g_AH = float(np.einsum('ijk,i,j,k', Ke, I[A], I[H], I[A] + I[H]))/2 + 1
    portal.append(dict(D=lab[H][0], meets=meets, tau_range=[min(rat)*tauB, max(rat)*tauB], N_max=Nmax, chiral_4xN=IAH, A_H_curve_genus=g_AH))
for p in sorted(portal, key=lambda p: -p['tau_range'][1])[:10]: print({k: ([round(x, 2) for x in v] if isinstance(v, list) and v and isinstance(v[0], float) else (round(v, 2) if isinstance(v, float) else v)) for k, v in p.items()})
json.dump(dict(slots=slots, portal=portal, Ms=Ms, Vol=Vol), open('C97_dark_ladder.json', 'w'), indent=1, default=float)
