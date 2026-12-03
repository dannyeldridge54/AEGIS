"""C429 DGP: reach, grab and press on the dark side, with Danny's inverse hypothesis (PREREG_C429_DGP)."""
import os, sys, json, math, itertools
import numpy as np
WH = os.path.dirname(os.path.abspath(__file__))
if WH not in sys.path: sys.path.insert(0, WH)
PRE = ('U48:', 'U56:', 'U57:', 'U64:', 'U68:', 'U69:', 'U72:', 'U77:')
R_GRID = [10 ** (k / 2) for k in range(-6, 7)]
XI = (0.1, 0.2, 0.4)

def reach_grab(room=12):
    import dpquiver as DQ
    cr = os.path.join(WH, 'cloud_runs')
    Q = {'dP0': [np.array([[0, 3, -3], [-3, 0, 3], [3, -3, 0]])], 'dP1': [np.array(json.load(open(os.path.join(cr, 'C122_dP1_quiver.json')))['arrows'])]}
    R = json.load(open(os.path.join(cr, 'C122_dPn_quivers.json')))
    for k in ('dP2', 'dP3'): Q[k] = [np.array(b['A']) for b in R[k]]
    reached = grabbed = 0; content = {}
    for k, As in Q.items():
        for A in As:
            for n in itertools.product(range(4), repeat=len(A)):
                reached += 1
                if not (max(n) >= 2 and 1 in n): continue
                an = DQ.anomaly(A, list(n)); d7 = sum(abs(x) for x in an) // 2
                if d7 > room: continue
                grabbed += 1
                i = int(np.argmax(n)); nc = n[i]
                fund = int(sum(abs(A[i][j]) * n[j] for j in range(len(n)) if j != i)) + abs(an[i])
                key = (nc, fund / 2); c = content.setdefault(key, dict(n_c=nc, n_f=fund / 2, n=0, U1=set(), D7=set(), example=None))
                c['n'] += 1; c['U1'].add(sum(1 for x in n if x == 1)); c['D7'].add(int(d7))
                if c['example'] is None: c['example'] = dict(dP=k, ranks=list(n), D7=int(d7))
    for c in content.values(): c['U1'] = sorted(c['U1']); c['D7'] = sorted(c['D7'])
    return reached, grabbed, content

def dark_point(nc, nf, r, ainv3):
    import darkmirror as DM
    D = DM.dilations(r); b0 = (11 * nc - 2 * nf) / 3
    if b0 <= 0: return None
    lam = D['Lambda_dark'] * math.exp(-2 * math.pi * ainv3 * (1 / b0 - 1 / 7))
    floor = (2 * DM.MQ['u'] + DM.MQ['d']) * r
    return dict(dD_e=D['d_e'], dD_a=D['d_a'], dD_p=max(lam / D['Lambda_vis'] * 0.938, floor) / 0.938, dD_h=r, b0=b0, Lambda_D=lam)

def _init():
    import ufe_engine as UE
    os.chdir(UE.ROOT)

def _winit():
    os.environ['LB_TRACK'] = f'_dgp{os.getpid()}'                        # DGP D2: one board-memory file per worker (a forked sqlite handle deadlocked)

def _spin(job):
    import ufe_engine as UE, field as FD
    key, r, xi, over = job
    try: L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(xi_D=xi, dark_mismatch=None, vD_ratio=over['dD_h'], dD_p_set=over['dD_p']))['L']   # DGP D3: r through the mirror block, dD_p of the content after it   # DGP D1: stop the soft-scale block overwriting the dials
    except Exception as e: return key, r, xi, None, repr(e)[:120]
    dk = {k: v for k, v in L.items() if k.startswith(PRE)}
    return key, r, xi, dk, None

def d_DGP(ctx, procs=None):
    import ufe_derive as UD
    ainv3 = UD.d_B6(ctx)['values']['inv_alpha_at_Ms'][2]
    reached, grabbed, content = reach_grab()
    jobs = []; dropped = []
    for key, c in sorted(content.items()):
        for r in R_GRID:
            p = dark_point(c['n_c'], c['n_f'], r, ainv3)
            if p is None: dropped.append(key); break
            c.setdefault('pts', {})[r] = p
            for xi in XI: jobs.append((key, r, xi, {k: p[k] for k in ('dD_e', 'dD_a', 'dD_p', 'dD_h')}))
    import multiprocessing as mp
    procs = procs or max(1, (os.cpu_count() or 2))
    res = []
    _init()
    ck = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])) if len(sys.argv) > 1 and __name__ != 'ufe_derive_dk' else WH, 'dgp_spins.jsonl')
    done = {}
    if os.path.exists(ck):
        for l in open(ck):
            k, r, xi, dk, err = json.loads(l); done[(tuple(k), r, xi)] = (tuple(k), r, xi, dk, err)
    todo = [j for j in jobs if (j[0], j[1], j[2]) not in done]; res = list(done.values())
    print(f'[DGP] {len(done)} spins from the checkpoint, {len(todo)} to run', flush=True)
    with mp.get_context('fork').Pool(procs, initializer=_winit) as pool, open(ck, 'a') as fo:   # fork + per-worker board memory; checkpointed (DGP D2)
        it = pool.imap_unordered(_spin, todo, chunksize=1)
        for i in range(len(todo)):
            try: x = it.next(timeout=300)
            except mp.TimeoutError: print('[DGP] a spin hung for 300 s - stopping the pool; rerun resumes from the checkpoint', flush=True); pool.terminate(); break
            res.append(x); fo.write(json.dumps(x) + '\n'); fo.flush()
            if i % 100 == 99: print(f'[DGP] {i + 1}/{len(todo)} spins', flush=True)
    if len(res) < len(jobs): return dict(status='OPEN', values=dict(spins=len(res), jobs=len(jobs)), note=f'DGP incomplete: {len(res)}/{len(jobs)} spins (rerun resumes)')
    rows = []
    for key, r, xi, dk, err in res:
        if dk is None: continue
        rows.append(dict(n_c=key[0], n_f=key[1], r=r, xi_D=xi, IN=sum(v == 'IN' for v in dk.values()), EDGE=sum(v == 'EDGE' for v in dk.values()),
                         OUT=sum(v == 'OUT' for v in dk.values()), bad={k: v for k, v in dk.items() if v != 'IN'}, dD_p=content[key]['pts'][r]['dD_p']))
    ctl = [x for x in rows if (x['n_c'], x['n_f']) == (3, 6.0) and x['xi_D'] == 0.2 and x['r'] in (R_GRID[0], R_GRID[-1])]
    if len(ctl) == 2 and ctl[0]['bad'] == ctl[1]['bad']: return dict(status='OPEN', values=dict(control=ctl), note='DGP control failed: the dark lights do not move with r (dials not reaching the board) - run void')
    sk = lambda x: (x['OUT'], -x['IN'], x['EDGE'])
    best = min(rows, key=sk); lo = [x for x in rows if x['r'] < 1]; hi = [x for x in rows if x['r'] >= 1]
    bl, bh = min(lo, key=sk), min(hi, key=sk)
    inv = 'SUPPORTED' if sk(bl) < sk(bh) else ('NOT SUPPORTED' if sk(bh) < sk(bl) else 'TIE')
    allin = [x for x in rows if x['OUT'] == 0 and x['EDGE'] == 0]; noout = [x for x in rows if x['OUT'] == 0]
    st = 'PASS' if allin else ('EDGE' if noout else 'FAIL')
    sym = []
    for key in content:
        for r in R_GRID:
            if r >= 1: continue
            a = [x['OUT'] for x in rows if (x['n_c'], x['n_f']) == key and x['r'] == r]; b = [x['OUT'] for x in rows if (x['n_c'], x['n_f']) == key and abs(x['r'] - 1 / r) < 1e-9 * (1 / r)]
            if a and b: sym.append(min(a) - min(b))
    never = sorted(set.intersection(*[set(k for k, v in x['bad'].items() if v == 'OUT') for x in rows])) if rows else []
    per = {}
    for x in rows:
        k = f"SU({x['n_c']}) n_f {x['n_f']:g}"
        if k not in per or sk(x) < sk(per[k]): per[k] = x
    fmt = lambda x: f"SU({x['n_c']}) n_f {x['n_f']:g}, r {x['r']:.3g}, xi_D {x['xi_D']}: {x['IN']} IN / {x['EDGE']} EDGE / {x['OUT']} OUT" + (f" (OUT: {', '.join(k for k, v in x['bad'].items() if v == 'OUT')})" if x['OUT'] else '')
    cont_out = {f"SU({c['n_c']}) n_f {c['n_f']:g}": {k: c[k] for k in ('n', 'U1', 'D7', 'example')} for c in content.values()}
    return dict(status=st, values=dict(reached=reached, grabbed=grabbed, contents=cont_out, dropped_no_confinement=[f'SU({a}) n_f {b:g}' for a, b in dropped],
                                       spins=len(rows), best=best, best_r_below_1=bl, best_r_at_or_above_1=bh, inverse_hypothesis=inv,
                                       r_vs_inverse_mean_dOUT=(float(np.mean(sym)) if sym else None), never_fixed=never, best_per_content=per, alpha3_inv_Ms=ainv3),
                note=f'reached {reached} dark rank assignments, grabbed all {grabbed} that fit the D7 room ({len(content)} distinct contents, {len(dropped)} without confinement); '
                     f'pressed {len(rows)} board spins. Best: {fmt(best)}. Best with r < 1: {fmt(bl)}; best with r >= 1: {fmt(bh)}. Inverse hypothesis: {inv}'
                     + (f'; dark lights no grabbed copy fixes: {never}' if never else ''))

# ---------------------------------------------------------------- DGP2: the two lights no dark copy fixes (PREREG_C429_DGP2)
TWO = ('U48:extra_radiation', 'U56:alpha_MZ')
RAILS = [dict(nH_quiver=a, sfermion_channel=b, winding_running=c, dark_photon_plasma=e, p=p) for a in (0.0, 1.0) for b in (0.0, 1.0) for c in (0.0, 1.0) for e in (0.0, 1.0) for p in (0.5, 0.75, 1.0)]
DARKP = ('U48:', 'U57:', 'U64:', 'U68:', 'U69:', 'U72:', 'U77:', 'U56:')

def _spin_full(job):
    import ufe_engine as UE, field as FD
    i, rail, pt = job
    over = dict(rail, xi_D=pt['xi_D'], dark_mismatch=None, vD_ratio=pt['r'], dD_p_set=pt['dD_p'])
    try:
        g, d, *_ = FD.wire(UE.LEAD_CAND, over=over); L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=over)['L']
        return i, L, dict(dN_axion=d.get('dN_axion'), alphaEM_inv_MZ=d.get('alphaEM_inv_MZ'), Vol=d.get('Vol'), m32=d.get('m32'), T_rh=d.get('T_rh'), seq_power=d.get('seq_power')), None
    except Exception as e: return i, None, None, repr(e)[:160]

def d_DGP2(ctx, dgp=None, procs=None):
    import ufe_engine as UE, field as FD, moduli_dr as MD
    import multiprocessing as mp
    V = (ctx.get('DGP') or {}).get('values') or (json.load(open(dgp))['values'] if dgp else None)
    if not V: return dict(status='OPEN', values={}, note='needs the DGP press')
    pts = list(V['best_per_content'].values())
    _init(); base = FD.spin_field(UE.LEAD_CAND, quiet=True)['L']; base_out = {k for k, v in base.items() if v == 'OUT'}
    jobs = [(i, rail, pt) for i, (rail, pt) in enumerate((r_, p_) for r_ in RAILS for p_ in pts)]
    res = []
    with mp.get_context('fork').Pool(procs or os.cpu_count() or 2, initializer=_winit) as pool:
        it = pool.imap_unordered(_spin_full, jobs, chunksize=1)
        for k in range(len(jobs)):
            try: res.append(it.next(timeout=300))
            except mp.TimeoutError: pool.terminate(); break
            if k % 200 == 199: print(f'[DGP2] {k + 1}/{len(jobs)} spins', flush=True)
    rows = []
    for i, L, d, err in res:
        if L is None: continue
        _, rail, pt = jobs[i]; out = {k for k, v in L.items() if v == 'OUT'}
        rows.append(dict(rail=rail, dark=f"SU({pt['n_c']}) n_f {pt['n_f']:g} r {pt['r']:.3g} xi {pt['xi_D']}", OUT=len(out), IN=sum(v == 'IN' for v in L.values()),
                         dark_OUT=sum(1 for k in out if k.startswith(DARKP) and k != 'U56:alpha_MZ'), two={k: L.get(k) for k in TWO}, new_out=sorted(out - base_out - set(TWO)), **(d or {})))
    verdict = {}
    for k in TWO:
        fx = [r for r in rows if r['two'][k] == 'IN' and not r['new_out']]; ed = [r for r in rows if r['two'][k] in ('IN', 'EDGE')]
        verdict[k] = dict(status='FIXED' if fx else ('EDGE' if ed else 'STRUCTURAL'), example=(fx or ed or [None])[0], range_dN=[min(r['dN_axion'] for r in rows), max(r['dN_axion'] for r in rows)] if k == TWO[0] else None,
                          range_aEMinv=[min(r['alphaEM_inv_MZ'] for r in rows), max(r['alphaEM_inv_MZ'] for r in rows)] if k == TWO[1] else None)
    best = min(rows, key=lambda r: (r['OUT'], r['dark_OUT'], -r['IN']))
    b0 = min(rows, key=lambda r: abs(r['seq_power'] - 0.75) if r['seq_power'] else 9)
    R = __import__('regcache').load(); N, sN = R['N_eff'][0], R['N_eff'][1]
    z_need = math.sqrt(max(MD.pref(106.75) / max(N + 2 * sN - 3.044, 1e-6), 0.0) / 2)
    gs = ((ctx.get('0.2') or {}).get('values') or {}).get('best', {}).get('g_s', 0.1065)
    import ufe_derive as UD
    tauY = (127.95 - best['alphaEM_inv_MZ']) / (2 * 0.25); tau_s = UD.tau_s(gs); tau_b = best['Vol'] ** (2 / 3)
    st = 'PASS' if all(v['status'] == 'FIXED' for v in verdict.values()) else ('EDGE' if any(v['status'] != 'STRUCTURAL' for v in verdict.values()) else 'FAIL')
    return dict(status=st, values=dict(spins=len(rows), base_OUT=len(base_out), verdict=verdict, best=best, z_needed_nH1=z_need, tauY_needed=tauY, tau_s=tau_s, tau_b=tau_b),
                note=f'{len(rows)} full-board spins (48 rail sets x 41 dark contents): extra_radiation {verdict[TWO[0]]["status"]} (dN_axion {verdict[TWO[0]]["range_dN"][0]:.2f}-{verdict[TWO[0]]["range_dN"][1]:.2f}, '
                     f'needs <= {N + 2 * sN - 3.044:.2f}; Giudice-Masiero z >= {z_need:.1f} with one Higgs pair would do it); alpha_MZ {verdict[TWO[1]]["status"]} (alpha_EM^-1 {verdict[TWO[1]]["range_aEMinv"][0]:.1f}-{verdict[TWO[1]]["range_aEMinv"][1]:.1f} vs 127.95; '
                     f'a D7 U(1) would need tau_Y ~ {tauY:.0f} vs tau_s {tau_s:.1f}, tau_b {tau_b:.0f}). Best spin: {best["OUT"]} board OUT (lead master {len(base_out)}), rails {best["rail"]}, dark {best["dark"]}')

STAGES = [('DGP', 'reach, grab and press on the dark side (+ inverse hypothesis)', d_DGP), ('DGP2', 'the two lights no dark copy fixes', d_DGP2)]

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'DGP2':
        out = d_DGP2({}, dgp=sys.argv[3]); json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str); print('DGP2JSON', out['status'], out['note']); sys.exit()
    out = d_DGP({}); json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'dgp.json', 'w'), indent=1, default=str)
    print('DGPJSON', out['status'], out['note'])
