"""C88: put the stage-4 models back on the board's scalar axis. Over the D-term-allowed Kahler region (curve cone + J.(F.A) = 0) sample J,
vol(X) = 1/2 J.J.X. Signals: can vol(B) = vol(C) (g_L = g_R at M_s -> M_PS = 6.55e12, C69)? range of vol(A)/vol(B) (alpha_4^-1/alpha_L^-1 at tree level;
board needs alpha_4^-1 - alpha_L^-1 = 0.55, i.e. ratio slightly above 1 with alpha^-1 ~ 41); Higgs curve; hidden room = room - budget."""
import json, glob, sys, numpy as np; sys.path.insert(0, '/home/claude/wheels')
from scipy.optimize import linprog
from fold_wheel import FoldWheel
import fold_wheel as fw; assert fw.positive_control()['PASS']
exec(open('c67_inputs.py').read().split("if __name__")[0])
IDX = json.load(open('/home/claude/dannyeldridge54/aegis/geometry/cy_index_v2.json'))['by_hash']
files = sys.argv[1:] or ['C86_stage3_*.json']
recs = [r for pat in files for f in glob.glob(pat) for r in json.load(open(f)) if r.get('PASS3')]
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
    out.append(o); print(json.dumps(o, default=float), flush=True)
json.dump(out, open('C88_board_fit.json', 'w'), indent=1, default=float)
