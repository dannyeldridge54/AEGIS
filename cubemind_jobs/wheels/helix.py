"""Helix wheel (Danny, 30 Nov): three strands measuring the SAME rungs at the same time, so the measurement stays balanced.
  strand P (outer, particles)  : reads the shape from the gauge couplings: tau_B = alpha_L^-1(M_s) fixes the scale; the U(4) D-term slice caps the volume
                                 (Vol_P = r_max(D-term) tau_B^1.5); g_s from tau_A and c_A; PS ratio from vol(C)/vol(B).
  strand C (outer, cosmology)  : reads the shape from the sky: n_s fixes C = chi/(4(2pi)^3 Vol) -> Vol_C = Vol_ref chi/chi_ref; N_eff, BBN from the live board.
  centre strand G (geometry)   : the fold itself: chi, h11, h21, the fibre (D^2 = 0) for fibre inflation, the D-term planes, the room.
Rungs (each measured by both outer strands through the centre): R1 volume ln(Vol_P/Vol_C); R2 couplings (g_s in (0,1)); R3 PS ratio; R4 room (budget <= room).
A wave runs P -> G -> C, the centre FLIPS which outer strand leads (P-led: scale from couplings; C-led: scale from n_s), the wave runs back C -> G -> P,
and breathing (+-a on the free direction) checks the rung tensions hold. Tension T = sum of squared rung residuals. Candidates are ranked by T; the loop
asks for new shapes when no candidate gets T below the target."""
import json, glob, pickle, sys, math, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); CR = os.path.join(HERE, 'cloud_runs')
from scipy.optimize import linprog, minimize
from fold_wheel import FoldWheel
VOL_REF, CHI_REF, TAU_B = 2.055e4, 24.0, 40.83
rng = np.random.default_rng(41)
def load(key):
    h, O7 = key.split(':'); c = pickle.load(open(f'{CR}/ring_cache/{h}_{O7}.pkl', 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state']); return c, W
def strand_G(W, c):
    Ke = W.Ke; lab = W.lab; hodge = None
    I = json.load(open(f'{CR}/c90_index.json')).get(c['hash'], {})
    fib = [lab[x][0] for x in range(W.m) if lab[x][1] == -1 and lab[x][0] != 0 and np.allclose(Ke[x, x], 0)]
    return dict(fibre=fib, room=c['room'], bulk=W.bulk, hodge=I.get('hodge'))
def parts(W, j):
    J = j @ W.GJ; KJ = np.einsum('ijk,j,k->i', W.Ke, J, J); return float(J @ KJ)/6, 0.5*KJ
def strand_P(W, A, B, C, F, cA, starts=8):
    nF = W.GJ @ (F @ W.Ke[A]); CRw = W.CURVE_ROWS; n = W.GJ.shape[0]; best = (0, None)
    for t in range(starts):
        lp = linprog(rng.normal(size=n), A_ub=-CRw, b_ub=-1e-2*np.ones(len(CRw)), A_eq=nF[None, :], b_eq=[0], bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CRw @ j - 1e-4), dict(type='ineq', fun=lambda j: 200 - np.abs(j)), dict(type='eq', fun=lambda j: nF @ j)]
        try: r = minimize(lambda j: -(math.log(max(parts(W, j)[0], 1e-12)) - 1.5*math.log(max(parts(W, j)[1][B], 1e-12))), lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=300))
        except Exception: continue
        if np.min(CRw @ r.x) < -1e-6 or abs(nF @ r.x) > 1e-5: continue
        V, t_ = parts(W, r.x)
        if t_[B] > 0 and V/t_[B]**1.5 > best[0]: best = (V/t_[B]**1.5, r.x)
    ratio, j = best
    if j is None: return None
    V, t_ = parts(W, j); s = TAU_B/t_[B]; tau = t_*s
    return dict(Vol_P=ratio*TAU_B**1.5, tau_A=float(tau[A]), tau_C=float(tau[C]), gs=(cA/(49.3 - tau[A]) if 49.3 - tau[A] > 0 else None), ps_ratio=float(t_[C]/t_[B]))
def strand_C(chi): return dict(Vol_C=VOL_REF*chi/CHI_REF)
def wave(key, A_, B_, C_, F, budget, bulk):
    c, W = load(key); lab = W.lab; A, B, C = (lab.index((x, -1)) for x in (A_, B_, C_)); F = np.array(F); cA = (budget - bulk)/4
    G = strand_G(W, c); chi = 2*(G['hodge'][1] - G['hodge'][0]) if G['hodge'] else None
    P = strand_P(W, A, B, C, F, cA); Cs = strand_C(chi) if chi else None
    if not P or not Cs: return dict(key=key, T=float('inf'), why='strand missing')
    R1 = math.log(P['Vol_P']/Cs['Vol_C']); R2 = 0.0 if (P['gs'] and 0 < P['gs'] < 1) else 1.0
    R3 = math.log(max(P['ps_ratio'], 1e-9)/(72.4/40.82)); R4 = 0.0 if budget <= c['room'] else math.log(budget/c['room'])
    T = R1**2 + R2**2 + R3**2 + R4**2
    # centre flip: which strand leads the scale. P-led (above) vs C-led: put Vol = Vol_C and read tau_B back from the slice ratio
    tauB_C = (Cs['Vol_C']/max(P['Vol_P']/TAU_B**1.5, 1e-12))**(2/3)
    return dict(key=key, model=f'U4@D{A_} x SpL@D{B_} x SpR@D{C_}', chi=chi, fibre=G['fibre'], T=T, rungs=dict(volume=R1, couplings=R2, ps_ratio=R3, room=R4),
                P_led=dict(Vol=P['Vol_P'], tau_B=TAU_B, g_s=P['gs']), C_led=dict(Vol=Cs['Vol_C'], tau_B=tauB_C, alpha_L_inv=tauB_C))
if __name__ == '__main__':
    rows = []
    for f in glob.glob(f'{CR}/C90s3_*.json') + glob.glob(f'{CR}/C86_stage3_*.json'):
        for r in json.load(open(f)):
            if r.get('PASS3') and r.get('found') and os.path.exists(f"{CR}/ring_cache/{r['hash']}_{r['O7']}.pkl"):
                fd = r['found']; rows.append((f"{r['hash']}:{r['O7']}", fd['U4'], fd['SpL'], fd['SpR'], fd['F'], fd['budget'], r['bulk']))
    for f in glob.glob(f'{CR}/C100_board_*.json'):
        for k, v in json.load(open(f))['board'].items():
            if v.get('best') and 'F' in v['best']: pass   # board 'best' stores no F; stage-3 files carry the flux
    out = [wave(*r) for r in rows]; out.sort(key=lambda o: o['T'])
    for o in out[:12]:
        print(f"T {o['T']:7.2f}  {o['key']:22s} {o.get('model','')}  chi {o.get('chi')}  rungs {({k: round(v, 2) for k, v in o.get('rungs', {}).items()})}  "
              f"P-led Vol {o.get('P_led', {}).get('Vol', 0):.2e} | C-led Vol {o.get('C_led', {}).get('Vol', 0):.2e} -> alpha_L^-1 {o.get('C_led', {}).get('alpha_L_inv', 0):.0f} (need 40.8)")
    json.dump(out, open(f'{CR}/C104_helix.json', 'w'), indent=1, default=float)
