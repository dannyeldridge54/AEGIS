"""C91 fold board: every cached (fold, O7) is a row on one wheel, with a light per gate (IN / EDGE / OUT) and global dials.
Rings come from ring_cache/ (built once by c87_stage3x), so a full board spin is pure linear algebra: seconds per row.
Gates (cheapest first, E16/E19): room, U4_tadpole, SpR_spin_refined, triangle (A-C breaking, B meets A and C, ABC tadpole), higgs_curve (B∩C genus >= 1),
B_field (B|_B = B|_C = 0), flux_linear (exact Smith solve: I_S = 0, n_R = -n_L = 3), flux_window (F^2 < 0, budget <= room - hidden), dk_integral, D_term.
EDGE = the gate fails only at the current dial (search-limited); OUT = exact closure; IN = passes.
Dials: KBOX, KDIM (quad window), HIDDEN (room reserved for a hidden sector), HIGGS (require genus >= 1), BULK_SCALE (bulk-flux estimate x scale).
Compass leveling: spin the board at a sequence of dial settings, centre-out (A) and outside-in (B); every light flip is logged (notify), and the
binding gate per row is the first non-IN light. Stops when a full A+B rotation flips nothing."""
import glob, json, pickle, itertools, sys, os, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import fold_wheel as fw
from fold_wheel import FoldWheel
assert fw.positive_control()['PASS'], 'E21 control failed'
IN, EDGE, OUT = 'IN', 'EDGE', 'OUT'
GATES = ['room', 'U4_tadpole', 'triangle', 'SpR_spin', 'higgs_curve', 'local_volume', 'B_field', 'flux_linear', 'flux_window', 'dk_integral', 'D_term', 'volume_balance']
def load(path):
    c = pickle.load(open(path, 'rb')); W = object.__new__(FoldWheel); W.__dict__.update(c['state']); return c, W
_rng = np.random.default_rng(23)
def maxratio(W, idxs, nF=None, starts=4):
    from scipy.optimize import linprog, minimize
    import math
    G = W.GJ; CR = W.CURVE_ROWS; n = G.shape[0]; Ke = W.Ke
    def parts(j):
        J = j @ G; KJ = np.einsum('ijk,j,k->i', Ke, J, J); return float(J @ KJ)/6, 0.5*KJ
    best = 0.0
    for t in range(starts):
        lp = linprog(_rng.normal(size=n), A_ub=-CR, b_ub=-1e-2*np.ones(len(CR)), A_eq=(nF[None, :] if nF is not None else None), b_eq=([0] if nF is not None else None), bounds=[(-60, 60)]*n, method='highs')
        if lp.status: continue
        cons = [dict(type='ineq', fun=lambda j: CR @ j - 1e-4), dict(type='ineq', fun=lambda j: 200 - np.abs(j))] + ([dict(type='eq', fun=lambda j: nF @ j)] if nF is not None else [])
        obj = lambda j: -(math.log(max(parts(j)[0], 1e-12)) - 1.5*math.log(max(max(parts(j)[1][x] for x in idxs), 1e-12)))
        try: r = minimize(obj, lp.x, constraints=cons, method='SLSQP', options=dict(maxiter=300))
        except Exception: continue
        if np.min(CR @ r.x) < -1e-6 or (nF is not None and abs(nF @ r.x) > 1e-5): continue
        V, t_ = parts(r.x)
        if min(t_[x] for x in idxs) <= 0: continue
        best = max(best, V/max(t_[x] for x in idxs)**1.5)
    return best
def spin_row(c, W, dial):
    Ke, I, lab, m = W.Ke, W.I, W.lab, W.m; room = c['room']; bulk = W.bulk*dial['BULK_SCALE']; W.bulk = bulk
    L = {g: OUT for g in GATES}; sig = {}
    if room - dial['HIDDEN'] <= bulk: L['room'] = OUT; return L, sig, None
    L['room'] = IN
    pl = [x for x, (r, k) in enumerate(lab) if r not in (0, W.o7) and (k == -1 or (dial.get('LOCAL', 1) and W.sig[x] == x))]
    spin = [x for x in pl if np.allclose(np.mod(Ke[x, x], 2), 0)]
    As = [x for x in pl if W.d7_tadpole([(x, 4)])]; sig['A_ok'] = len(As)
    if not As: return L, sig, None
    L['U4_tadpole'] = IN; best = None; stage = {g: False for g in GATES}
    cop_of = {r: [W.cop[(r, j)] for j in range(W.CL[r])] for r in W.CL}
    for A in As:
        for C in pl:
            if C == A or not np.any(np.abs(Ke[A, C]) > 1e-9) or not W.d7_tadpole([(A, 4), (C, 1)]): continue
            g2 = W.genus_term(A, C); ncomp = int(round(-g2/2)) if g2 < -2 else 1; genus = (g2 + 2)/2 if g2 >= 0 else 0
            if not (ncomp >= 2 or genus >= 2): continue
            Bc = [b for b in pl if b not in (A, C) and np.any(np.abs(Ke[b, C]) > 1e-9) and np.any(np.abs(Ke[A, b]) > 1e-9) and W.d7_tadpole([(A, 4), (b, 1), (C, 1)])]
            if not Bc: continue
            stage['triangle'] = True
            if C not in spin: continue
            Bc = [b for b in Bc if b in spin]
            if not Bc: continue
            stage['SpR_spin'] = True
            Bh = [b for b in Bc if W.genus_term(b, C) >= 0 or not dial['HIGGS']]
            if not Bh: continue
            stage['higgs_curve'] = True
            if dial.get('R_MIN', 0) > 0:
                Bh = [b for b in Bh if maxratio(W, [A, b, C]) >= dial['R_MIN']]
                if not Bh: continue
            stage['local_volume'] = True
            crs = [r for r in W.CL if abs(W.K[lab[A][0], lab[C][0], r]) > 1e-9]
            seen = {}
            for bits in itertools.product((0, 1), repeat=len(W.odd_half)):
                Bv = W.Bfield(list(bits))
                if not np.allclose(Ke[C] @ Bv, 0, atol=1e-9): continue
                key = tuple(np.round(np.concatenate([Ke[A] @ Bv, (Bv @ W.S.T) @ Ke[A], [float(np.allclose(Ke[b] @ Bv, 0)) for b in Bh]]).ravel(), 6)); seen.setdefault(key, Bv)
            for Bv in seen.values():
                Bok = [b for b in Bh if np.allclose(Ke[b] @ Bv, 0, atol=1e-9)]
                if not Bok: continue
                stage['B_field'] = True
                sg, sols = W.solve_flux(A, C, Bok, Bv, room - dial['HIDDEN'], kbox=dial['KBOX'], kdim=dial['KDIM'], maxsol=200)
                for k_, v_ in sg.items(): sig[k_] = sig.get(k_, 0) + v_
                if sg['solvable']: stage['flux_linear'] = True
                if sg['quad_window']: stage['flux_window'] = True
                for x in sols:
                    F = x['F']
                    if ncomp >= 2:
                        tot = sum(F[q]*Ke[A, C, q] for q in range(m) if lab[q][1] == -1)
                        dk = [tot/ncomp + sum(F[cop_of[r][q]]*Ke[A, C, cop_of[r][q]] for r in crs if q < len(cop_of[r])) for q in range(ncomp)] if crs else [tot/ncomp]*ncomp
                        if not all(abs(z - round(z)) < 1e-9 for z in dk) or not (max(dk) > 1e-9 and min(dk) < -1e-9): continue
                    stage['dk_integral'] = True
                    if W.jointJ([(A, F)]):
                        stage['D_term'] = True
                        if dial.get('R_MIN', 0) > 0:
                            if maxratio(W, [x['b']], W.GJ @ (F @ Ke[A])) < dial['R_MIN']: continue
                        stage['volume_balance'] = True
                        if (best is None or x['budget'] < best['budget']):
                            best = dict(U4=lab[A][0], SpL=lab[x['b']][0], SpR=lab[C][0], budget=x['budget'], room=room, higgs_2g2=float(W.genus_term(x['b'], C)), F=F.tolist())
                        break
    for g in GATES[2:]:
        L[g] = IN if stage[g] else OUT
    # search-limited gates are EDGE, not OUT: linear solvable but no window at this dial, or window found but no integral/D-term solution among the first maxsol
    if stage['flux_linear'] and not stage['flux_window']: L['flux_window'] = EDGE
    if stage['flux_window'] and not stage['dk_integral']: L['dk_integral'] = EDGE
    if stage['dk_integral'] and not stage['D_term']: L['D_term'] = EDGE
    if stage['D_term'] and not stage['volume_balance']: L['volume_balance'] = EDGE
    return L, sig, best
def binding(L):
    for g in GATES:
        if L[g] != IN: return g, L[g]
    return 'ALL', IN
def spin_board(rows, dial, prev=None, note=None):
    out = {}
    for key, (c, W) in rows.items():
        t = time.time()
        import signal
        def _h(a, b): raise TimeoutError()
        signal.signal(signal.SIGALRM, _h); signal.alarm(int(os.environ.get('ROW_ALARM', 300)))
        try: L, sig, best = spin_row(c, W, dial)
        except TimeoutError: L, sig, best = {g: EDGE for g in GATES}, {'timeout': 1}, None
        finally: signal.alarm(0)
        out[key] = dict(lights=L, signals=sig, best=best, binding=binding(L), sec=round(time.time() - t, 1))
        if prev is not None and key in prev:
            flips = {g: (prev[key]['lights'][g], L[g]) for g in GATES if prev[key]['lights'][g] != L[g]}
            if flips and note: note.write(json.dumps(dict(t=time.strftime('%H:%M:%S'), row=key, dial=dial, flips=flips)) + '\n'); note.flush()
        if best and note: note.write(json.dumps(dict(t=time.strftime('%H:%M:%S'), ALERT='ALL GATES IN', row=key, dial=dial, best={k: v for k, v in best.items() if k != 'F'})) + '\n'); note.flush()
    return out
if __name__ == '__main__':
    os.chdir(os.path.join(HERE, 'cloud_runs'))
    rows = {}
    PART, NPRT = int(os.environ.get('PART', 0)), int(os.environ.get('NPRT', 1))
    for p in sorted(glob.glob('ring_cache/*.pkl'))[PART::NPRT]:
        try: c, W = load(p); rows[f"{c['hash']}:{c['O7']}"] = (c, W)
        except Exception as ex: print('skip', p, repr(ex)[:60])
    note = open(f"C100_board_notify_{os.environ.get('PART', 0)}.jsonl", 'a'); base = dict(KBOX=1, KDIM=10, HIDDEN=0.0, HIGGS=True, BULK_SCALE=1.0, LOCAL=1, R_MIN=550.0)
    A_seq = [dict(base), dict(base, KBOX=2, KDIM=9), dict(base, R_MIN=100.0), dict(base, BULK_SCALE=0.5)]                 # centre-out: widen the search, then the softest estimate
    B_seq = list(reversed(A_seq))
    if os.environ.get('ONLY_BASE'): A_seq, B_seq = [dict(base)], []                                                                                            # outside-in
    hist = []; prev = None; rnd = 0
    while True:
        changed = False
        for name, seq in (('A', A_seq), ('B', B_seq)):
            for dial in seq:
                cur = spin_board(rows, dial, prev, note); rnd += 1
                if prev is not None and any(cur[k]['lights'] != prev[k]['lights'] for k in cur): changed = True
                from collections import Counter
                summ = dict(round=rnd, order=name, dial=dial, n=len(cur), binding=Counter(v['binding'][0] for v in cur.values()).most_common(),
                            all_in=[k for k, v in cur.items() if v['binding'][0] == 'ALL'])
                hist.append(summ); print(json.dumps(summ, default=str), flush=True); prev = cur
                json.dump(dict(history=hist, board={k: {kk: vv for kk, vv in v.items() if kk != 'best' or vv is None} | {'best': ({a: b for a, b in v['best'].items() if a != 'F'} if v['best'] else None)} for k, v in cur.items()}),
                          open(f"C100_board_{os.environ.get('PART', 0)}.json", 'w'), indent=1, default=str)
        if not changed or rnd >= int(os.environ.get('MAXR', 24)): break
    print('LEVELED: no light flips over a full A+B rotation' if not changed else 'stopped at round cap')
