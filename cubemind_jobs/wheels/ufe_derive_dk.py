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

# ---------------------------------------------------------------- JGP: both sides at once (PREREG_C429_JGP)
def eligible_vacua(room=112):
    import glob, pickle, ufe_engine as UE, r2sys.checkpoint as C
    W = UE.WINDOW; sols = []
    for f in glob.glob(os.path.join(C.STORE, 'C41[267]_*round*.pkl')) + glob.glob(os.path.join(C.STORE, 'C412_vacuum_search*.pkl')):
        try: sols += pickle.load(open(f, 'rb')).get('sols', [])
        except Exception: pass
    good = lambda s: s['trunc'] is not None and s['trunc'] < W['trunc_max'] and s['resid'] < W['resid_max'] and s['g_s'] and s['W0'] > 1e-6
    inw = [s for s in sols if good(s) and W['gs'][0] <= s['g_s'] <= W['gs'][1] and 0 < s['N'] <= min(W['N_max'], room)]
    u = {}
    for s in sorted(inw, key=lambda s: s['N']): u.setdefault((round(s['W0'], 6), round(s['g_s'], 6)), dict(N=s['N'], W0=s['W0'], g_s=s['g_s']))
    return list(u.values())

def _spin_joint(job):
    import ufe_engine as UE, field as FD
    i, vac, key, r, dDp = job
    over = dict(W0=vac['W0'], g_s=vac['g_s'], W0_from='flux', vD_ratio=r, dD_p_set=dDp, xi_D=0.1, dark_mismatch=None)
    try: L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=over)['L']
    except Exception as e: return i, None, repr(e)[:120]
    out = [k for k, v in L.items() if v == 'OUT']
    return i, dict(OUT=len(out), IN=sum(v == 'IN' for v in L.values()), dark_OUT=sum(1 for k in out if k.startswith(DARKP) and k != 'U56:alpha_MZ'), outs=sorted(out)), None

def d_JGP(ctx, procs=None, K=8, ck=None):
    import ufe_engine as UE, ufe_derive as UD
    import multiprocessing as mp
    ainv3 = UD.d_B6(ctx)['values']['inv_alpha_at_Ms'][2]
    vacs = eligible_vacua(); _, grabbed, content = reach_grab()
    jobs = []
    for vac in vacs:
        for key, c in sorted(content.items()):
            for r in R_GRID:
                p = dark_point(c['n_c'], c['n_f'], r, ainv3)
                if p: jobs.append((len(jobs), vac, key, r, p['dD_p']))
    ck = ck or os.path.join(WH, 'jgp_spins.jsonl'); done = {}
    if os.path.exists(ck):
        for l in open(ck): i, x = json.loads(l); done[i] = x
    todo = [j for j in jobs if j[0] not in done]
    print(f'[JGP] grabbed {len(vacs)} vacua x {len(content)} dark contents x {len(R_GRID)} r = {len(jobs)} points; {len(done)} from the checkpoint', flush=True)
    _init()
    with mp.get_context('fork').Pool(procs or os.cpu_count() or 2, initializer=_winit) as pool, open(ck, 'a') as fo:
        it = pool.imap_unordered(_spin_joint, todo, chunksize=1)
        for n in range(len(todo)):
            try: i, x, err = it.next(timeout=300)
            except mp.TimeoutError: pool.terminate(); break
            if x is not None: done[i] = x; fo.write(json.dumps([i, x]) + '\n')
            if n % 2000 == 1999: fo.flush(); print(f'[JGP] {n + 1}/{len(todo)}', flush=True)
    rows = []
    for i, x in done.items():
        _, vac, key, r, dDp = jobs[i]; rows.append(dict(x, N=vac['N'], W0=vac['W0'], g_s=vac['g_s'], n_c=key[0], n_f=key[1], r=r, dD_p=dDp))
    sk = lambda x: (x['OUT'], x['dark_OUT'], -x['IN'])
    rows.sort(key=sk); pick = []; per = {}
    for x in rows:
        vk = (round(x['W0'], 6), round(x['g_s'], 6))
        if per.get(vk, 0) >= 2: continue
        per[vk] = per.get(vk, 0) + 1; pick.append(x)
        if len(pick) >= K: break
    pressed = []
    for j, x in enumerate(pick):
        cx = {'0.2': {'values': {'best': dict(W0=x['W0'], g_s=x['g_s'], N=x['N'])}}, '_track': f'jgp{j}',
              '_over': dict(vD_ratio=x['r'], dD_p_set=x['dD_p'], xi_D=0.1, dark_mismatch=None)}
        r_ = dict(x); r_.pop('outs', None)
        try: t = UD.d_C1s(cx)['values']; r_['ns_pull'] = t['n_s']['pull']
        except Exception: r_['ns_pull'] = None
        try: h = UD.d_H1b(cx)['values']; r_.update(chi2=h['chi2'], dof=h['dof'], p=h['p'])
        except Exception: r_.update(chi2=None, p=None)
        try: r_['eta_B'] = UD.d_C3b(cx)['values']['eta_B_max']
        except Exception: r_['eta_B'] = None
        try: r_['uplift'] = UD.d_A6(cx)['status']
        except Exception: r_['uplift'] = None
        try: r_['d23'] = UD.d_B6(cx)['values']['d23']; r_['dNeff_C4'] = UD.d_C4(cx)['values']['dN_eff']; r_['Li7'] = UD.d_E2(cx)['values']['Li7_H_pred']
        except Exception: pass
        r_['hard'] = sum([r_.get('ns_pull') is not None and abs(r_['ns_pull']) <= 2, (r_.get('p') or 0) > 0.05, r_.get('uplift') == 'PASS', (r_.get('eta_B') or 0) >= 6.1e-10 / 3])
        pressed.append(r_); print(f"[JGP] pressed {j + 1}/{len(pick)}: N {x['N']:.0f} W0 {x['W0']:.3g} g_s {x['g_s']:.4f} SU({x['n_c']}) n_f {x['n_f']:g} r {x['r']:.3g}: OUT {x['OUT']}, chi2 {r_.get('chi2')}, hard {r_['hard']}", flush=True)
    top = max(pressed, key=lambda r: (r['hard'], -(r.get('chi2') or 1e9), -r['OUT']))
    st = 'PASS' if top['hard'] == 4 and top['OUT'] < 27 else ('EDGE' if top['hard'] >= 3 else 'FAIL')
    lead = (ctx.get('0.2') or {}).get('values', {}).get('best') or {}
    same_vac = bool(lead) and abs(top['W0'] - lead.get('W0', 0)) < 1e-6
    same_dark = (top['n_c'], top['n_f'], top['r']) == (3, 4.0, 1000.0)
    fmt = lambda r: f"N {r['N']:.0f} W0 {r['W0']:.3g} g_s {r['g_s']:.4f} + SU({r['n_c']}) n_f {r['n_f']:g} r {r['r']:.3g}: board OUT {r['OUT']} (dark {r['dark_OUT']}), n_s {r.get('ns_pull') if r.get('ns_pull') is None else round(r['ns_pull'], 1)} sigma, chi2 {r.get('chi2') if r.get('chi2') is None else round(r['chi2'], 1)}/{r.get('dof')}, eta_B {r.get('eta_B') or 0:.1e}, uplift {r.get('uplift')}, hard {r['hard']}/4"
    return dict(status=st, values=dict(vacua=len(vacs), contents=len(content), points=len(jobs), spun=len(rows), reach_top=[{k: v for k, v in x.items() if k != 'outs'} for x in rows[:20]],
                                       pressed=pressed, top=top, same_vacuum_as_alone=same_vac, same_dark_as_alone=same_dark, top_outs=next(x['outs'] for x in rows if x is pick[pressed.index(top)])),
                note=f'grabbed {len(vacs)} tadpole-eligible vacua x {len(content)} dark contents x {len(R_GRID)} dark scales = {len(jobs)} joint points ({len(rows)} spun); '
                     f'pressed the best {len(pressed)}. Top: ' + fmt(top) + f'. Same vacuum as the scalar side alone: {same_vac}; same dark copy as the dark side alone: {same_dark}')

# ---------------------------------------------------------------- JGP2: the sides wired through the bulk and the flux (PREREG_C429_JGP2)
def ties(vac, c, r, lead_gs=0.1065, lead_vol=None):
    import darkmirror as DM, scales
    nc, nf = c['n_c'], c['n_f']; nU1 = min(c['U1']); b0 = (11 * nc - 2 * nf) / 3
    if b0 <= 0: return None
    import ufe_derive as UD
    vol = UD._vol_lvs(vac['W0'], vac['g_s']); lead_vol = lead_vol or UD._vol_lvs(3.7894692544082362, lead_gs)
    ainvD = 39.86 * lead_gs / vac['g_s']                                          # T2
    D = DM.dilations(r)
    lam = D['Lambda_dark'] * math.exp(-2 * math.pi * (ainvD / b0 - 39.86 / 7)) * scales.MS(vol, vac['g_s']) / scales.MS(lead_vol, lead_gs)
    dDp = max(lam / D['Lambda_vis'] * 0.938, (2 * DM.MQ['u'] + DM.MQ['d']) * r) / 0.938
    NgD = nc * nc - 1 + nU1; aV = 1 / 39.86; aD = 1 / ainvD                     # T1
    Gv = 2 * 1 * 1 + 12 * (aV / (4 * math.pi)) ** 2; Gd = NgD * (aD / (4 * math.pi)) ** 2; B = Gd / Gv
    gD = 2 * NgD + 7 / 8 * 4 * nc * nf; xi = (B * 106.75 / gD) ** 0.25
    return dict(dD_p=dDp, xi_D=xi, B=B, ainvD=ainvD, Lambda_D=lam, Vol=vol)

def _spin_joint2(job):
    import ufe_engine as UE, field as FD
    i, vac, key, r, t = job
    over = dict(W0=vac['W0'], g_s=vac['g_s'], W0_from='flux', vD_ratio=r, dD_p_set=t['dD_p'], xi_D=t['xi_D'], dark_mismatch=None)
    try: L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=over)['L']
    except Exception as e: return i, None, repr(e)[:120]
    out = [k for k, v in L.items() if v == 'OUT']
    return i, dict(OUT=len(out), IN=sum(v == 'IN' for v in L.values()), dark_OUT=sum(1 for k in out if k.startswith(DARKP) and k != 'U56:alpha_MZ'), outs=sorted(out)), None

def _spin_joint2_safe(job):
    i, x, err = _spin_joint2(job); return i, x

def d_JGP2(ctx, procs=None, K=8, ck=None):
    import ufe_derive as UD, collections
    import multiprocessing as mp
    vacs = eligible_vacua(); _, grabbed, content = reach_grab()
    jobs = []; vetoed = 0
    for vac in vacs:
        for key, c in sorted(content.items()):
            if vac['N'] + min(c['D7']) > 112: vetoed += len(R_GRID); continue      # T3
            for r in R_GRID:
                t = ties(vac, c, r)
                if t: jobs.append((len(jobs), vac, key, r, t))
    ck = ck or os.path.join(WH, 'jgp2_spins.jsonl'); done = {}
    if os.path.exists(ck):
        for l in open(ck): i, x = json.loads(l); done[i] = x
    todo = [j for j in jobs if j[0] not in done]
    if os.environ.get('JGP2_PRUNE'):                                         # D1: P1 r < 0.1 skipped (r = 1e-3 sentinel), P2 dD_p < 1e-4 skipped (one sentinel per vacuum)
        sent_v = set(); keep = []; skipped = []
        for j in todo:
            _, vac, key, r, t = j; vk_ = (round(vac['W0'], 6), round(vac['g_s'], 6))
            if t['dD_p'] < 1e-4:
                if vk_ not in sent_v: sent_v.add(vk_); keep.append(j)
                else: skipped.append(j[0])
                continue
            if r < 0.1 and r != R_GRID[0]: skipped.append(j[0]); continue
            keep.append(j)
        print(f'[JGP2] pruning (D1): {len(skipped)} points skipped, {len(keep)} to spin', flush=True); todo = keep; ctx['_skipped'] = skipped
    print(f'[JGP2] {len(vacs)} vacua x {len(content)} contents x {len(R_GRID)} r: {len(jobs)} allowed, {vetoed} removed by the shared D7 budget; {len(done)} from the checkpoint', flush=True)
    _init()
    with mp.get_context('fork').Pool(procs or os.cpu_count() or 2, initializer=_winit) as pool, open(ck, 'a') as fo:
        it = pool.imap_unordered(_spin_joint2, todo, chunksize=1)
        for n in range(len(todo)):
            try: i, x, err = it.next(timeout=300)
            except mp.TimeoutError: pool.terminate(); break
            if x is not None: done[i] = x; fo.write(json.dumps([i, x]) + '\n')
            if n % 2000 == 1999: fo.flush(); print(f'[JGP2] {n + 1}/{len(todo)}', flush=True)
    rows = []
    for i, x in done.items():
        _, vac, key, r, t = jobs[i]; rows.append(dict(x, N=vac['N'], W0=vac['W0'], g_s=vac['g_s'], n_c=key[0], n_f=key[1], r=r, dD_p=t['dD_p'], xi_D=t['xi_D'], B=t['B']))
    if ctx.get('_skipped') is not None:                                      # D1 sentinel check
        bestv = {}; broken = []
        for x in rows:
            if x['r'] >= 0.1 and x['dD_p'] >= 1e-4: v = (round(x['W0'], 6), round(x['g_s'], 6)); bestv[v] = min(bestv.get(v, 99), x['OUT'])
        for x in rows:
            v = (round(x['W0'], 6), round(x['g_s'], 6))
            if (x['r'] == R_GRID[0] or x['dD_p'] < 1e-4) and x['OUT'] < bestv.get(v, 99): broken.append(dict(W0=x['W0'], g_s=x['g_s'], r=x['r'], dD_p=x['dD_p'], OUT=x['OUT']))
        ctx['_broken'] = broken
    O = np.array([x['OUT'] for x in rows], float); vk = [(round(x['W0'], 6), round(x['g_s'], 6)) for x in rows]; dk = [(x['n_c'], x['n_f'], x['r']) for x in rows]
    vm = collections.defaultdict(list); dm = collections.defaultdict(list)
    for v, d, o in zip(vk, dk, O): vm[v].append(o); dm[d].append(o)
    pred = np.array([np.mean(vm[v]) + np.mean(dm[d]) - O.mean() for v, d in zip(vk, dk)]); resid = float(np.sqrt(np.mean((O - pred) ** 2)))
    lights = sorted({k for x in rows for k in x['outs']}); both = []
    for L in lights:
        gv = collections.defaultdict(set); gd = collections.defaultdict(set)
        for x, v, d in zip(rows, vk, dk): gv[d].add(L in x['outs']); gd[v].add(L in x['outs'])
        if any(len(s) > 1 for s in gv.values()) and any(len(s) > 1 for s in gd.values()): both.append(L)
    sk = lambda x: (x['OUT'], x['dark_OUT'], -x['IN'])
    rows.sort(key=sk); pick = []; per = {}
    for x in rows:
        v = (round(x['W0'], 6), round(x['g_s'], 6))
        if per.get(v, 0) >= 2: continue
        per[v] = per.get(v, 0) + 1; pick.append(x)
        if len(pick) >= K: break
    pressed = []
    for j, x in enumerate(pick):
        cx = {'0.2': {'values': {'best': dict(W0=x['W0'], g_s=x['g_s'], N=x['N'])}}, '_track': f'jgp2{j}', '_over': dict(vD_ratio=x['r'], dD_p_set=x['dD_p'], xi_D=x['xi_D'], dark_mismatch=None)}
        r_ = {k: v for k, v in x.items() if k != 'outs'}
        try: r_['ns_pull'] = UD.d_C1s(cx)['values']['n_s']['pull']
        except Exception: r_['ns_pull'] = None
        try: h = UD.d_H1b(cx)['values']; r_.update(chi2=h['chi2'], dof=h['dof'], p=h['p'])
        except Exception: r_.update(chi2=None, p=None)
        try: r_['eta_B'] = UD.d_C3b(cx)['values']['eta_B_max']
        except Exception: r_['eta_B'] = None
        try: r_['uplift'] = UD.d_A6(cx)['status']
        except Exception: r_['uplift'] = None
        r_['hard'] = sum([r_.get('ns_pull') is not None and abs(r_['ns_pull']) <= 2, (r_.get('p') or 0) > 0.05, r_.get('uplift') == 'PASS', (r_.get('eta_B') or 0) >= 6.1e-10 / 3])
        pressed.append(r_); print(f"[JGP2] pressed {j + 1}/{len(pick)}: N {x['N']:.0f} W0 {x['W0']:.3g} g_s {x['g_s']:.4f} SU({x['n_c']}) n_f {x['n_f']:g} r {x['r']:.3g} xi {x['xi_D']:.3f}: OUT {x['OUT']}, chi2 {r_.get('chi2')}, hard {r_['hard']}", flush=True)
    top = max(pressed, key=lambda r: (r['hard'], -(r.get('chi2') or 1e9), -r['OUT']))
    st = 'PASS' if top['hard'] == 4 and top['OUT'] < 27 else ('EDGE' if top['hard'] >= 3 else 'FAIL')
    fmt = lambda r: f"N {r['N']:.0f} W0 {r['W0']:.3g} g_s {r['g_s']:.4f} + SU({r['n_c']}) n_f {r['n_f']:g} r {r['r']:.3g} (xi_D {r['xi_D']:.3f} from the reheating split): board OUT {r['OUT']} (dark {r['dark_OUT']}), n_s {None if r.get('ns_pull') is None else round(r['ns_pull'], 1)} sigma, chi2 {None if r.get('chi2') is None else round(r['chi2'], 1)}/{r.get('dof')}, hard {r['hard']}/4"
    return dict(status=st, values=dict(points=len(jobs), vetoed_by_budget=vetoed, spun=len(rows), skipped_D1=len(ctx.get('_skipped') or []), sentinels_broken=ctx.get('_broken'), additive_residual=resid, lights_reading_both_sides=both,
                                       reach_top=[{k: v for k, v in x.items() if k != 'outs'} for x in rows[:20]], pressed=pressed, top=top, top_outs=next(x['outs'] for x in rows if x is pick[pressed.index(top)]),
                                       xi_range=[min(x['xi_D'] for x in rows), max(x['xi_D'] for x in rows)]),
                note=f'{len(jobs)} wired joint points ({vetoed} removed by the shared D7 budget), {len(rows)} spun; additive residual {resid:.3f} (0 = the sides do not touch); '
                     f'{len(both)} lights read both sides; xi_D from the reheating split {min(x["xi_D"] for x in rows):.3f}-{max(x["xi_D"] for x in rows):.3f}. Top: ' + fmt(top))

# ---------------------------------------------------------------- CURVE: follow the g_s x dark-proton curve (PREREG_C429_CURVE)
def _all_sols():
    import glob, pickle, r2sys.checkpoint as C
    sols = []
    for f in glob.glob(os.path.join(C.STORE, 'C41[267]_*round*.pkl')) + glob.glob(os.path.join(C.STORE, 'C412_vacuum_search*.pkl')) + glob.glob(os.path.join(C.STORE, 'C429_curve_round*.pkl')):
        try: sols += pickle.load(open(f, 'rb')).get('sols', [])
        except Exception: pass
    return sols

def d_CURVE(ctx, rounds=6, band=(0.100, 0.150), procs=None, K=8):   # CURVE D1: band to 0.150
    import ufe_engine as UE, ufe_derive as UD, e2_vacuum as EV, field as FD
    import multiprocessing as mp
    from r2sys.checkpoint import stage
    W = UE.WINDOW; sols = _all_sols(); new_in = 0
    good = lambda s: s['trunc'] is not None and s['trunc'] < W['trunc_max'] and s['resid'] < W['resid_max'] and s['g_s'] and s['W0'] > 1e-6
    Q = EV.Vacuum(EV.Periods(order=24)).Q; sband = (0.100, 0.115)              # CURVE D2: steer seeds to the low-flux, good-volume corner
    for k in range(rounds):
        C = stage('C429_curve_gather', dict(round=k, band=sband, seed=4300 + k, Nmax=112), lambda: EV.gather(EV.targets_band(4300 + k, *sband), Nmax=112))
        seen = {tuple(s['F'] + s['H']) for s in sols}; can = {}
        for kk, vv in C.items():
            c = EV.canon_sl2z(kk[:10], kk[10:])
            Nk = float(np.array(c[:10]) @ Q @ np.array(c[10:]))
            if not (0 < abs(Nk) <= 112): continue                                # D2: flux budget before solving
            if c not in seen and (c not in can or vv[2] < can[c][2]): can[c] = vv
        n0 = len(can); can, _pv = EV.vol_aim(can, 2e4, 1.3e5)                    # D2: predicted volume in the good band
        print(f'[CURVE] round {k + 1}: {len(C)} gathered, {n0} within N <= 112, {len(can)} aimed at Vol 2e4-1.3e5 -> solving', flush=True)
        R = stage('C429_curve_round', dict(round=k, n=len(can), band=sband, seed=4300 + k, steer='D2'), lambda: EV.run_search(can))
        nw = [s for s in R['sols'] if good(s) and band[0] <= s['g_s'] <= band[1] and 0 < s['N'] <= 112]
        new_in += len(nw); sols += R['sols']; print(f'[CURVE] round {k + 1}/{rounds}: {len(can)} new candidates, {len(nw)} controlled vacua in the band', flush=True)
    u = {}
    for s in sorted([s for s in sols if good(s) and band[0] <= s['g_s'] <= band[1] and 0 < s['N'] <= 112], key=lambda s: s['N']):
        u.setdefault((round(s['W0'], 6), round(s['g_s'], 6)), dict(N=s['N'], W0=s['W0'], g_s=s['g_s']))
    vacs = sorted(u.values(), key=lambda v: v['g_s'])
    _, _, content = reach_grab(); conts = [content[(3, 4.0)], content[(2, 1.0)]]
    rs = list(np.logspace(np.log10(0.3), np.log10(3000), 25)); jobs = []
    for vac in vacs:
        jobs.append((len(jobs), vac, None, None, None))
        for c in conts:
            for r in rs:
                t = ties(vac, c, r)
                if t: jobs.append((len(jobs), vac, (c['n_c'], c['n_f']), r, t))
    print(f'[CURVE] grabbed {len(vacs)} vacua in g_s {band} with N <= 112 ({new_in} new); {len(jobs)} spins', flush=True)
    def _sp(job):
        i, vac, key, r, t = job
        if key is None:
            try: L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(W0=vac['W0'], g_s=vac['g_s'], W0_from='flux'))['L']
            except Exception as e: return i, None
            out = [k for k, v in L.items() if v == 'OUT']; return i, dict(OUT=len(out), dark_OUT=sum(1 for k in out if k.startswith(DARKP) and k != 'U56:alpha_MZ'), outs=sorted(out))
        return _spin_joint2(job)[:2]
    global _CURVE_SP; _CURVE_SP = _sp
    _init(); res = {}
    with mp.get_context('fork').Pool(procs or os.cpu_count() or 2, initializer=_winit) as pool:
        it = pool.imap_unordered(_curve_worker, jobs, chunksize=1)
        for n in range(len(jobs)):
            try: i, x = it.next(timeout=300)
            except mp.TimeoutError: pool.terminate(); break
            if x is not None: res[i] = x
            if n % 500 == 499: print(f'[CURVE] {n + 1}/{len(jobs)}', flush=True)
    vside = {}; curve = []; rows = []
    for i, x in res.items():
        _, vac, key, r, t = jobs[i]; vk = (round(vac['W0'], 6), round(vac['g_s'], 6))
        if key is None: vside[vk] = x['OUT'] - x['dark_OUT']
        else: rows.append(dict(x, N=vac['N'], W0=vac['W0'], g_s=vac['g_s'], n_c=key[0], n_f=key[1], r=r, dD_p=t['dD_p'], xi_D=t['xi_D']))
    for vac in vacs:
        vk = (round(vac['W0'], 6), round(vac['g_s'], 6)); mine = [x for x in rows if (round(x['W0'], 6), round(x['g_s'], 6)) == vk]
        if not mine: continue
        b = min(mine, key=lambda x: (x['OUT'], x['dark_OUT']))
        curve.append(dict(N=vac['N'], W0=vac['W0'], g_s=vac['g_s'], vac_OUT=vside.get(vk), best_OUT=b['OUT'], dark_OUT=b['dark_OUT'], best_r=b['r'], mpD_over_mp=b['dD_p'], content=f"SU({b['n_c']}) n_f {b['n_f']:g}"))
    lowv = [c for c in curve if c['vac_OUT'] is not None and c['vac_OUT'] <= 25]; highv = [c for c in curve if c['vac_OUT'] is not None and c['vac_OUT'] >= 30]
    cliff = dict(last_good_gs=max((c['g_s'] for c in lowv), default=None), first_bad_gs=min((c['g_s'] for c in highv if c['g_s'] > max((x['g_s'] for x in lowv), default=0)), default=None))
    rows.sort(key=lambda x: (x['OUT'], x['dark_OUT'], -x['IN'])); pick = []; per = {}
    for x in rows:
        v = (round(x['W0'], 6), round(x['g_s'], 6))
        if per.get(v, 0) >= 2: continue
        per[v] = per.get(v, 0) + 1; pick.append(x)
        if len(pick) >= K: break
    pressed = []
    for j, x in enumerate(pick):
        cx = {'0.2': {'values': {'best': dict(W0=x['W0'], g_s=x['g_s'], N=x['N'])}}, '_track': f'curve{j}', '_over': dict(vD_ratio=x['r'], dD_p_set=x['dD_p'], xi_D=x['xi_D'], dark_mismatch=None)}
        r_ = {k: v for k, v in x.items() if k != 'outs'}
        try: r_['ns_pull'] = UD.d_C1s(cx)['values']['n_s']['pull']
        except Exception: r_['ns_pull'] = None
        try: h = UD.d_H1b(cx)['values']; r_.update(chi2=h['chi2'], dof=h['dof'], p=h['p'])
        except Exception: r_.update(chi2=None, p=None)
        try: r_['eta_B'] = UD.d_C3b(cx)['values']['eta_B_max']
        except Exception: r_['eta_B'] = None
        try: r_['uplift'] = UD.d_A6(cx)['status']
        except Exception: r_['uplift'] = None
        r_['hard'] = sum([r_.get('ns_pull') is not None and abs(r_['ns_pull']) <= 2, (r_.get('p') or 0) > 0.05, r_.get('uplift') == 'PASS', (r_.get('eta_B') or 0) >= 6.1e-10 / 3])
        pressed.append(r_); print(f"[CURVE] pressed {j + 1}/{len(pick)}: N {x['N']:.0f} W0 {x['W0']:.3g} g_s {x['g_s']:.4f} {x['n_c']},{x['n_f']:g} r {x['r']:.3g} m_pD/m_p {x['dD_p']:.3g}: OUT {x['OUT']}, chi2 {r_.get('chi2')}, hard {r_['hard']}", flush=True)
    top = max(pressed, key=lambda r: (r['hard'], -(r.get('chi2') or 1e9), -r['OUT'])) if pressed else None
    st = 'FAIL' if not top else ('PASS' if top['hard'] == 4 and top['OUT'] < 26 else ('EDGE' if top['hard'] == 4 or top['hard'] == 3 else 'FAIL'))
    return dict(status=st, values=dict(vacua=len(vacs), new_vacua=new_in, spins=len(res), cliff=cliff, curve=curve, pressed=pressed, top=top),
                note=f'{len(vacs)} vacua in g_s {band[0]}-{band[1]} with N <= 112 ({new_in} new from {rounds} focused rounds), {len(res)} spins; g_s cliff between {cliff["last_good_gs"]} and {cliff["first_bad_gs"]}; '
                     + (f"top: N {top['N']:.0f} W0 {top['W0']:.3g} g_s {top['g_s']:.4f} SU({top['n_c']}) n_f {top['n_f']:g} r {top['r']:.3g} (m_pD/m_p {top['dD_p']:.3g}, xi_D {top['xi_D']:.3f}): board OUT {top['OUT']}, chi2 {top.get('chi2')}, hard {top['hard']}/4" if top else 'nothing pressed'))

def _curve_worker(job): return _CURVE_SP(job)
_CURVE_SP = None

_HEAVY = [('DGP', 'reach, grab and press on the dark side (+ inverse hypothesis)', d_DGP), ('DGP2', 'the two lights no dark copy fixes', d_DGP2), ('JGP', 'both sides at once: scalar field x dark field', d_JGP), ('JGP2', 'both sides wired through the bulk and the flux', d_JGP2), ('CURVE', 'follow the g_s x dark-proton curve', d_CURVE)]
STAGES = _HEAVY if os.environ.get('UFE_HEAVY') else []   # C429: the dark/joint/curve searches take minutes-hours; run on demand (UFE_HEAVY=1), TIERS runs every pass

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'CURVE':
        out = d_CURVE({}); json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str); print('CURVEJSON', out['status'], out['note']); sys.exit()
    if len(sys.argv) > 2 and sys.argv[2] == 'JGP2':
        out = d_JGP2({}, ck=sys.argv[3]); json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str); print('JGP2JSON', out['status'], out['note']); sys.exit()
    if len(sys.argv) > 2 and sys.argv[2] == 'JGP':
        S = json.load(open(UE_STATUS)) if (UE_STATUS := os.path.join(WH, 'ufe_status.json')) and os.path.exists(UE_STATUS) else {}
        out = d_JGP({'0.2': (S.get('items') or {}).get('0.2') or {}}, ck=sys.argv[3]); json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str); print('JGPJSON', out['status'], out['note']); sys.exit()
    if len(sys.argv) > 2 and sys.argv[2] == 'DGP2':
        out = d_DGP2({}, dgp=sys.argv[3]); json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str); print('DGP2JSON', out['status'], out['note']); sys.exit()
    out = d_DGP({}); json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'dgp.json', 'w'), indent=1, default=str)
    print('DGPJSON', out['status'], out['note'])
