"""C74 = C72 stage 3 + D7-tadpole and Higgs (B-C meet) gates before the flux search.
C67 stage 3: refined ring (fold_wheel) on the stage-2 survivors. Pati-Salam U(4)@A x Sp(1)_L@B x Sp(1)_R@C, B and C spin in the REFINED ring,
A-C a curve of n >= 2 disjoint P1 (or irreducible genus >= 2). Flux F = D_A/2 + L, L over A's refined lattice (copy classes included), MITM |c| <= 2.
Gates: I_S = 0; F^2 < 0; n_L = +-3; n_R = -+3; per-component degrees d_k on A-C of BOTH signs (vector-like (4,1,2) pair) or genus >= 2;
D-term in the refined curve cone; budget 4(-F^2/2) + bulk <= room. Records the gate counts (E17)."""
import os, json, sys, glob, itertools, signal, numpy as np; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fold_wheel import FoldWheel
import fold_wheel as fw
assert fw.positive_control()['PASS'], 'E21: positive control failed -- no verdict'   # C81 gate
exec(open('c67_inputs.py').read().split("if __name__")[0])
part, NP = int(sys.argv[1]), int(sys.argv[2])
only = sys.argv[3].split(',') if len(sys.argv) > 3 else None   # C77: (hash,O7) pairs from the stage-1 screen not yet run
todo = [r for r in json.load(open(os.environ.get('TODO', 'c87_todo.json'))) if only is None or f"{r['hash']}:{r['O7']}" in only][part::NP]
class TO(Exception): pass
def hnd(s, f): raise TO()
signal.signal(signal.SIGALRM, hnd); out = []
import os; KBOX, KDIM, HIGGS = int(os.environ.get('KBOX', 1)), int(os.environ.get('KDIM', 10)), os.environ.get('HIGGS', '1') == '1'
for rec in todo:
    res = dict(hash=rec['hash'], O7=rec['O7'], weights=rec['weights']); cnt = {}
    try:
        signal.alarm(int(os.environ.get("ALARM", "900"))); w, d, o7c = rec['weights'], json.load(open('C52_scan_0.json'))[0]['d'], int(rec['O7'][1:])
        d = json.load(open('./c90_index.json'))[rec['hash']]['d']
        try: inp = inputs(w, d, o7c, jac=(os.environ.get('NOJAC') != '1'))
        except TO: raise
        if os.environ.get('NOJAC') == '1': inp['h21_minus'] = 0; res['h21_optimistic'] = True   # C75: bulk lower bound, necessary-condition screen
        ks = {k for k in inp['clusters'].values()}; swaps = set(inp['pairing'].values())
        res.update(clusters=inp['clusters'], pairing=inp['pairing'], h11_minus=inp['h11_minus'], h21_minus=inp.get('h21_minus'), nontoric_check=inp['nontoric_check'])
        if not inp['nontoric_check']: res['skip'] = 'non-toric count mismatch'; raise StopIteration
        pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}   # C72: per-cluster pairing
        k = max(ks, default=0)
        W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=inp['h21_minus'])
        g = W.guardrails(); res['guardrails'] = g
        if g['light_guardrails'] != 0.0: res['skip'] = 'guardrails failed'; raise StopIteration
        room = W.room()['room']; res['room'] = room; res['bulk'] = W.bulk
        try:   # C91 ring cache: everything the board needs, without the cytools object (one build per fold/O7, reruns are instant)
            import pickle; st = {k: v for k, v in W.__dict__.items() if k not in ('cy',)}
            pickle.dump(dict(state=st, hash=rec['hash'], O7=rec['O7'], room=room, clusters=inp['clusters'], pairing=inp['pairing']), open(f"ring_cache/{rec['hash']}_{rec['O7']}.pkl", 'wb'))
        except Exception as ex: res['cache_error'] = repr(ex)[:80]
        Ke, I, lab, m, S, O = W.Ke, W.I, W.lab, W.m, W.S, W.O; eO = I[O]
        pl = [x for x, (r, kk) in enumerate(lab) if kk == -1 and r not in (0, W.o7)]
        spin = [x for x in pl if np.allclose(np.mod(Ke[x, x], 2), 0)]; res['spin_refined'] = [lab[x][0] for x in spin]
        cop_of = {r: [W.cop[(r, j)] for j in range(W.CL[r])] for r in W.CL}
        found = None
        res['stage'] = 'search'; print('inputs done', rec['hash'], flush=True)
        pl = [x for x in pl if W.d7_tadpole([(x, 4)])]; cnt['A_tadpole_ok'] = len(pl)   # C74: D7 tadpole gate first (C73 lesson)
        for A in pl:
            for C in spin:
                if C == A or not np.any(np.abs(Ke[A, C]) > 1e-9): continue
                if not W.d7_tadpole([(A, 4), (C, 1)]): continue
                Bc = [b for b in spin if b not in (A, C) and np.any(np.abs(Ke[b, C]) > 1e-9) and W.d7_tadpole([(A, 4), (b, 1), (C, 1)])]
                if not Bc: continue
                cnt['ABC_tadpole_BC_meet'] = cnt.get('ABC_tadpole_BC_meet', 0) + 1
                g2 = W.genus_term(A, C); cnt['AC'] = cnt.get('AC', 0) + 1
                ncomp = int(round(-g2/2)) if g2 < -2 else 1; genus = (g2 + 2)/2 if g2 >= 0 else 0
                if not (ncomp >= 2 or genus >= 2): continue
                cnt['breaking_curve'] = cnt.get('breaking_curve', 0) + 1
                crs = [r for r in W.CL if abs(W.K[A if False else lab[A][0], lab[C][0], r]) > 1e-9]
                Bs_ok = [W.Bfield(list(bits)) for bits in itertools.product((0, 1), repeat=len(W.odd_half))]
                Bs_ok = [Bv for Bv in Bs_ok if np.allclose(Ke[C] @ Bv, 0, atol=1e-9)]   # Sp(1)_R needs B|_C = 0 (curly F_C = 0)
                cnt['B_ok_for_SpR'] = cnt.get('B_ok_for_SpR', 0) + len(Bs_ok)
                # C78: B enters the search only through Ke[A].B, (B S^T).Ke[A] and B*Ke[A,C] -> keep one B per class
                seen = {}; 
                for Bv in Bs_ok:
                    key = tuple(np.round(np.concatenate([(Ke[A] @ Bv).ravel(), ((Bv @ S.T) @ Ke[A]).ravel(), Bv*Ke[A, C], np.concatenate([(Ke[b] @ Bv).ravel() for b in spin])]), 6))
                    seen.setdefault(key, Bv)
                Bs_ok = list(seen.values()); cnt['B_classes'] = cnt.get('B_classes', 0) + len(Bs_ok)
                Bh = [b for b in Bc if (W.genus_term(b, C) >= 0) or not HIGGS]   # H1 (C87): Higgs bidoublet needs a genus >= 1 component of B∩C
                cnt['H1_higgs_curve'] = cnt.get('H1_higgs_curve', 0) + len(Bh)
                if not Bh: continue
                for Bv in Bs_ok:
                    Bok = [b for b in Bh if np.allclose(Ke[b] @ Bv, 0, atol=1e-9)]
                    if not Bok: continue
                    sg, sols = W.solve_flux(A, C, Bok, Bv, room, kbox=KBOX, kdim=KDIM)
                    for k_, v_ in sg.items(): cnt[k_] = cnt.get(k_, 0) + v_
                    for x in sols:
                        F = x['F']; tot_plain = sum(F[q]*Ke[A, C, q] for q in range(m) if lab[q][1] == -1)
                        if ncomp >= 2:
                            dk = [tot_plain/ncomp + sum(F[cop_of[r][q]]*Ke[A, C, cop_of[r][q]] for r in crs if q < len(cop_of[r])) for q in range(ncomp)] if crs else [tot_plain/ncomp]*ncomp
                            if not all(abs(z - round(z)) < 1e-9 for z in dk): cnt['dk_nonint'] = cnt.get('dk_nonint', 0) + 1; continue
                            if not (max(dk) > 1e-9 and min(dk) < -1e-9): continue
                        else: dk = None
                        cnt['mixed_degrees'] = cnt.get('mixed_degrees', 0) + 1
                        if W.jointJ([(A, F)]):
                            found = dict(U4=lab[A][0], SpL=lab[x['b']][0], SpR=lab[C][0], components=ncomp, genus=genus, budget=x['budget'], room=room,
                                         degrees=dk, F=F.tolist(), IS_IA=[float(z) for z in W.index_SA(A, F)], higgs_2g2=float(W.genus_term(x['b'], C))); break
                    if found: break
                if found: break
            if found: break
        res['found'] = found; res['PASS3'] = bool(found)
    except StopIteration: pass
    except TO: res['error'] = 'timeout'
    except Exception as ex: res['error'] = repr(ex)[:160]
    signal.alarm(0); res['gate_counts'] = cnt; out.append(res)
    print(res['hash'], res['O7'], 'PASS3', res.get('PASS3'), res.get('skip', ''), res.get('error', ''), cnt, (res.get('found') or {}).get('budget'), flush=True)
json.dump(out, open(os.environ.get('OUTP', 'C87_stage3_') + ('all' if only is None else '_'.join(only)).replace(':','_') + '.json', 'w'), indent=1, default=str)
