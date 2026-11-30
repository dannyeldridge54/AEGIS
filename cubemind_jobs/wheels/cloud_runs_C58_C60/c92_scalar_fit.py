"""C88: put the stage-4 models back on the board's scalar axis. Over the D-term-allowed Kahler region (curve cone + J.(F.A) = 0) sample J,
vol(X) = 1/2 J.J.X. Signals: can vol(B) = vol(C) (g_L = g_R at M_s -> M_PS = 6.55e12, C69)? range of vol(A)/vol(B) (alpha_4^-1/alpha_L^-1 at tree level;
board needs alpha_4^-1 - alpha_L^-1 = 0.55, i.e. ratio slightly above 1 with alpha^-1 ~ 41); Higgs curve; hidden room = room - budget."""
import json, glob, sys, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog
from fold_wheel import FoldWheel
import fold_wheel as fw; assert fw.positive_control()['PASS']
exec(open('c67_inputs.py').read().split("if __name__")[0])
IDX = json.load(open('/home/claude/wheels/cloud_runs/c90_index.json'))
files = sys.argv[1:] or ['C86_stage3_*.json']
ALL = {(r['hash'], r['O7']) for r in json.load(open('C90_stage4.json')) if r['ALL']}
recs = [r for pat in files for f in glob.glob(pat) for r in json.load(open(f)) if r.get('PASS3') and (r['hash'], r['O7']) in ALL]
out = []; rng = np.random.default_rng(1)
for rec in recs:
    d = IDX[rec['hash']]['d']; inp = inputs(rec['weights'], d, int(rec['O7'][1:]), jac=False)
    pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}
    W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=rec['h21_minus']); W.guardrails()
    f = rec['found']; lab, Ke, I = W.lab, W.Ke, W.I
    A, B, C = (lab.index((f['U4'], -1)), lab.index((f['SpL'], -1)), lab.index((f['SpR'], -1))); F = np.array(f['F'])
    Aeq = (W.GJ @ (F @ Ke[A]))[None, :]; n = W.GJ.shape[0]; pts = []
    for t in range(60):
        lp = linprog(rng.normal(size=n), A_ub=-W.CURVE_ROWS, b_ub=-1e-2*np.ones(len(W.curves)), A_eq=Aeq, b_eq=[0], bounds=[(-50, 50)]*n, method='highs')
        if lp.status == 0: pts.append(lp.x)
    pts = np.array(pts)
    if len(pts): pts = np.vstack([pts] + [w @ pts for w in rng.dirichlet(np.ones(len(pts)), 300)])
    V = lambda j, X: 0.5*float(np.einsum('ijk,i,j,k', Ke, j @ W.GJ, j @ W.GJ, I[X]))
    rows = [(V(j, A), V(j, B), V(j, C)) for j in pts]; rows = [r for r in rows if min(r) > 0]
    BC = [b/c for a, b, c in rows]; AB = [a/b for a, b, c in rows]
    o = dict(hash=rec['hash'], O7=rec['O7'], model=f"U4@D{f['U4']} x Sp(1)L@D{f['SpL']} x Sp(1)R@D{f['SpR']}", budget=f['budget'], room=f['room'],
             hidden_room=f['room'] - f['budget'], higgs_2g2=float(W.genus_term(B, C)), n_J=len(rows),
             volB_over_volC=[min(BC), max(BC)] if BC else None, gL_eq_gR_possible=bool(BC) and min(BC) <= 1 <= max(BC),
             volA_over_volB=[min(AB), max(AB)] if AB else None)
    # dark axis (C92): hidden SU(N) on a rigid-like invariant divisor H (D^3 > 0, chi(D) = D^3 + c2.D <= 12: dP-type) missing A, B, C (no bifundamentals,
    # no tree-level kinetic mixing with the visible stacks), tadpole with the visible sector still effective
    pl = [x for x, (r_, k_) in enumerate(lab) if k_ == -1 and r_ not in (0, W.o7) and x not in (A, B, C) and W.sig[x] == x]
    hid = []
    for H in pl:
        d3 = float(Ke[H, H, H]); chiH = d3 + float(W.c2e[H])
        if d3 <= 0 or chiH > 12: continue
        meets = [nm for nm, X in (('A', A), ('B', B), ('C', C)) if np.any(np.abs(Ke[H, X]) > 1e-9)]
        Nmax = 0
        for N in range(2, 9):
            if W.d7_tadpole([(A, 4), (B, 1), (C, 1), (H, N)]): Nmax = N
            else: break
        hid.append(dict(D=lab[H][0], D3=d3, chi=chiH, meets_visible=meets, N_max=Nmax))
    o['hidden_candidates'] = hid; o['hidden_clean'] = [h for h in hid if not h['meets_visible'] and h['N_max'] >= 2]
    out.append(o); print(json.dumps(o, default=float), flush=True)
json.dump(out, open('C92_scalar_fit.json', 'w'), indent=1, default=float)
