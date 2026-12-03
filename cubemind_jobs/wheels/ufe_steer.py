"""C429 STEER: adaptive grab-and-press with a pattern report after every batch (PREREG_C429_STEER)."""
import os, sys, json, math, time, collections
import numpy as np
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
import ufe_derive_dk as K

def log(*a): print('[STEER]', *a, flush=True)

def _vac_spin(job):
    import ufe_engine as UE, field as FD
    i, vac = job
    try: L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(W0=vac['W0'], g_s=vac['g_s'], W0_from='flux'))['L']
    except Exception: return i, None
    out = [k for k, v in L.items() if v == 'OUT']
    return i, dict(vac_OUT=sum(1 for k in out if not k.startswith(K.DARKP) or k == 'U56:alpha_MZ'), outs=sorted(out))

def physics_dedup(vs):
    out = []
    for v in sorted(vs, key=lambda s: s['g_s']):
        if any(abs(p['N'] - v['N']) < 1 and abs(p['W0'] / v['W0'] - 1) < 0.01 and abs(p['g_s'] / v['g_s'] - 1) < 0.01 for p in out): continue
        out.append(v)
    return out

def grab_vacua(lo=0.100, hi=0.150):
    import ufe_engine as UE
    W = UE.WINDOW; good = lambda s: s['trunc'] is not None and s['trunc'] < W['trunc_max'] and s['resid'] < W['resid_max'] and s['g_s'] and s['W0'] > 1e-6
    return physics_dedup([dict(N=s['N'], W0=s['W0'], g_s=s['g_s'], F=s['F'], H=s['H']) for s in K._all_sols() if good(s) and lo <= s['g_s'] <= hi and 0 < s['N'] <= 112])

def focus_round(seed, a, b, sols_seen):
    import e2_vacuum as EV
    from r2sys.checkpoint import stage
    Q = EV.Vacuum(EV.Periods(order=24)).Q
    C = stage('C429_steer_gather', dict(seed=seed, band=(a, b)), lambda: EV.gather(EV.targets_band(seed, a, b), Nmax=112))
    seen = {tuple(s['F'] + s['H']) for s in sols_seen}; can = {}
    for kk, vv in C.items():
        c = EV.canon_sl2z(kk[:10], kk[10:]); Nk = float(np.array(c[:10]) @ Q @ np.array(c[10:]))
        if not (0 < abs(Nk) <= 112): continue
        if c not in seen and (c not in can or vv[2] < can[c][2]): can[c] = vv
    can, _ = EV.vol_aim(can, 2e4, 1.3e5)
    R = stage('C429_curve_round', dict(seed=seed, band=(a, b), n=len(can), steer='STEER'), lambda: EV.run_search(can))
    return len(can), R['sols']

def main(outfn, ckfn, max_batches=8, budget=12000, K8=8):
    import ufe_engine as UE, ufe_derive as UD
    import multiprocessing as mp
    K._init()
    _, _, content = K.reach_grab(); ckeys = sorted(content)
    pool = mp.get_context('fork').Pool(os.cpu_count() or 2, initializer=K._winit)
    def run(jobs, fn):
        res = {}; it = pool.imap_unordered(fn, jobs, chunksize=1)
        for _ in range(len(jobs)):
            try: i, x = it.next(timeout=300)[:2]
            except mp.TimeoutError: log('a spin hung 300 s; pool restarted'); break
            if x is not None: res[i] = x
        return res
    vacs = grab_vacua(); vside = {}; pts = {}; spins = 0; best_hist = []
    vk = lambda v: (round(v['W0'], 6), round(v['g_s'], 6))
    fo = open(ckfn, 'a')
    def spin_points(req):
        nonlocal spins
        jobs = []; keys = []
        for (v, ck, r) in req:
            key = (vk(v), ck, round(math.log10(r), 4))
            if key in pts: continue
            if v['N'] + min(content[ck]['D7']) > 112: continue
            t = K.ties(v, content[ck], r)
            if not t: continue
            jobs.append((len(jobs), v, ck, r, t)); keys.append((key, v, ck, r, t))
        res = run(jobs, K._spin_joint2_safe) if jobs else {}
        for i, x in res.items():
            key, v, ck, r, t = keys[i]; pts[key] = dict(x, N=v['N'], W0=v['W0'], g_s=v['g_s'], n_c=ck[0], n_f=ck[1], r=r, dD_p=t['dD_p'], xi_D=t['xi_D'])
            fo.write(json.dumps(dict(pts[key], outs=None)) + '\n')
        fo.flush(); spins += len(jobs); return len(jobs)
    rank = lambda x: (x['OUT'], x['dark_OUT'], -x['IN'])
    cur_r = {}   # (vac, content) -> best r
    for b in range(max_batches):
        # S1 vacuum axis
        new = [v for v in vacs if vk(v) not in vside]
        res = run([(i, v) for i, v in enumerate(new)], _vac_spin) if new else {}
        for i, x in res.items(): vside[vk(new[i])] = x['vac_OUT']
        spins += len(new)
        vb = min(vside.values()); tier = [v for v in vacs if vside.get(vk(v), 99) <= vb + 1]
        hist = collections.Counter(vside.values())
        log(f'batch {b + 1} S1 vacuum axis: {len(new)} new vacua spun; vacuum-side OUT histogram {dict(sorted(hist.items()))}; tier (<= {vb + 1}): {len(tier)} vacua, g_s '
            f'{min(v["g_s"] for v in tier):.4f}-{max(v["g_s"] for v in tier):.4f}')
        # S3 sideways: live contents
        if pts:
            bc = collections.defaultdict(lambda: 99)
            for x in pts.values(): bc[(x['n_c'], x['n_f'])] = min(bc[(x['n_c'], x['n_f'])], x['dark_OUT'])
            gb = min(bc.values()); live = [c for c in ckeys if bc.get(c, 0) <= gb + 1]
            bestp = min(pts.values(), key=rank); bk = (bestp['n_c'], bestp['n_f'])
            for c in ckeys:
                if (c[0] == bk[0] and abs(c[1] - bk[1]) == 0.5) or (c[0] != bk[0] and c[1] == bk[1]):
                    if c not in live: live.append(c)
            dropped = [c for c in ckeys if c not in live]
        else: live = list(ckeys); dropped = []
        req = []
        for v in tier:
            for c in live:
                r0 = cur_r.get((vk(v), c))
                if r0 is None: req += [(v, c, r) for r in (1.0, 10.0, 100.0, 1000.0, 3000.0)]
                else:
                    step = cur_r.get(('step', vk(v), c), 0.5)
                    if step >= 0.05: req += [(v, c, r0 * 10 ** step), (v, c, r0 * 10 ** -step)]
        for v in [v for v in vacs if v not in tier]:      # sentinels for vacua outside the tier
            if pts: bp = min(pts.values(), key=rank); req.append((v, (bp['n_c'], bp['n_f']), bp['r']))
        for c in dropped[:]:                               # sentinel per dropped content
            if pts: bp = min(pts.values(), key=rank); v0 = next(v for v in vacs if vk(v) == (round(bp['W0'], 6), round(bp['g_s'], 6))); req.append((v0, c, bp['r']))
        # S4 tilt: diagonal moves from the best
        if pts:
            bp = min(pts.values(), key=rank); tg = sorted(tier, key=lambda v: v['g_s']); i0 = next((i for i, v in enumerate(tg) if vk(v) == (round(bp['W0'], 6), round(bp['g_s'], 6))), None)
            if i0 is not None:
                for di in (-1, 1):
                    if 0 <= i0 + di < len(tg):
                        for dr in (-0.25, 0.25): req.append((tg[i0 + di], (bp['n_c'], bp['n_f']), bp['r'] * 10 ** dr))
        n = spin_points(req)
        # update best r per (vac, content) and halve steps (S2 bisection)
        grp = collections.defaultdict(list)
        for x in pts.values(): grp[((round(x['W0'], 6), round(x['g_s'], 6)), (x['n_c'], x['n_f']))].append(x)
        for g, xs in grp.items():
            bx = min(xs, key=rank); old = cur_r.get(g); cur_r[g] = bx['r']
            st = cur_r.get(('step',) + g, 0.5); cur_r[('step',) + g] = st / 2 if old is not None and abs(math.log10(bx['r'] / old)) < 1e-9 else st
        bp = min(pts.values(), key=rank); best_hist.append(rank(bp))
        # pattern report
        rr = collections.defaultdict(lambda: 99)
        for x in pts.values(): rr[round(math.log10(x['r']), 1)] = min(rr[round(math.log10(x['r']), 1)], x['dark_OUT'])
        mp_ = collections.defaultdict(lambda: 99)
        for x in pts.values(): mp_[int(math.floor(math.log10(max(x['dD_p'], 1e-30))))] = min(mp_[int(math.floor(math.log10(max(x['dD_p'], 1e-30))))], x['dark_OUT'])
        sent_broken = [x for x in pts.values() if vside.get((round(x['W0'], 6), round(x['g_s'], 6)), 0) > vb + 1 and x['OUT'] < bp['OUT']]
        log(f'batch {b + 1} S2/S3/S4: {n} new points ({spins} spins total); live contents {len(live)}/{len(ckeys)}; dark OUT by log10 r {dict(sorted(rr.items()))}; '
            f'by log10 m_pD/m_p {dict(sorted(mp_.items()))}')
        log(f'batch {b + 1} best: board OUT {bp["OUT"]} (dark {bp["dark_OUT"]}, IN {bp["IN"]}) at N {bp["N"]:.0f} W0 {bp["W0"]:.3g} g_s {bp["g_s"]:.4f}, SU({bp["n_c"]}) n_f {bp["n_f"]:g}, '
            f'r {bp["r"]:.3g}, m_pD/m_p {bp["dD_p"]:.3g}, xi_D {bp["xi_D"]:.3f}' + (f'; SENTINEL BROKEN x{len(sent_broken)}' if sent_broken else ''))
        # S5 vacuum steering
        a, bb = min(v['g_s'] for v in tier) - 0.004, max(v['g_s'] for v in tier) + 0.004
        try:
            ncan, sols = focus_round(4400 + b, a, bb, K._all_sols())
            nv = physics_dedup(vacs + [dict(N=s['N'], W0=s['W0'], g_s=s['g_s'], F=s['F'], H=s['H']) for s in sols if s['trunc'] is not None and s['trunc'] < UE.WINDOW['trunc_max'] and s['resid'] < UE.WINDOW['resid_max'] and s['g_s'] and s['W0'] > 1e-6 and 0 < s['N'] <= 112])
            log(f'batch {b + 1} S5 vacuum steering: seeds in g_s {a:.4f}-{bb:.4f}, {ncan} aimed candidates, {len(nv) - len(vacs)} new vacua'); vacs = nv
        except Exception as e: log(f'S5 failed: {e!r}'[:200])
        if len(best_hist) >= 3 and best_hist[-1] >= best_hist[-3] or spins >= budget: log('stop: no improvement in two batches' if spins < budget else 'stop: spin budget'); break
    pool.close()
    allp = sorted(pts.values(), key=rank); pick = []; per = {}
    for x in allp:
        v = (round(x['W0'], 6), round(x['g_s'], 6))
        if per.get(v, 0) >= 2: continue
        per[v] = per.get(v, 0) + 1; pick.append(x)
        if len(pick) >= K8: break
    pressed = []
    for j, x in enumerate(pick):
        cx = {'0.2': {'values': {'best': dict(W0=x['W0'], g_s=x['g_s'], N=x['N'])}}, '_track': f'steer{j}', '_over': dict(vD_ratio=x['r'], dD_p_set=x['dD_p'], xi_D=x['xi_D'], dark_mismatch=None)}
        r_ = {k: v for k, v in x.items() if k != 'outs'}
        for nm, f, g in (('ns_pull', UD.d_C1s, lambda o: o['values']['n_s']['pull']), ('eta_B', UD.d_C3b, lambda o: o['values']['eta_B_max']), ('uplift', UD.d_A6, lambda o: o['status'])):
            try: r_[nm] = g(f(cx))
            except Exception: r_[nm] = None
        try: h = UD.d_H1b(cx)['values']; r_.update(chi2=h['chi2'], dof=h['dof'], p=h['p'], top_pulls=sorted(h['pulls'].items(), key=lambda kv: -abs(kv[1]))[:5])
        except Exception: r_.update(chi2=None, p=None)
        r_['hard'] = sum([r_.get('ns_pull') is not None and abs(r_['ns_pull']) <= 2, (r_.get('p') or 0) > 0.05, r_.get('uplift') == 'PASS', (r_.get('eta_B') or 0) >= 6.1e-10 / 3])
        pressed.append(r_); log(f"pressed {j + 1}/{len(pick)}: N {x['N']:.0f} W0 {x['W0']:.3g} g_s {x['g_s']:.4f} SU({x['n_c']}) n_f {x['n_f']:g} r {x['r']:.3g}: OUT {x['OUT']}, n_s pull {r_.get('ns_pull')}, chi2 {r_.get('chi2')}/{r_.get('dof')}, hard {r_['hard']}")
    top = max(pressed, key=lambda r: (r['hard'], -(r.get('chi2') or 1e9), -r['OUT']))
    st = 'PASS' if top['hard'] == 4 and top['OUT'] < 26 else ('EDGE' if top['hard'] >= 3 else 'FAIL')
    out = dict(status=st, spins=spins, batches=len(best_hist), best_history=best_hist, vacua=len(vacs), vacuum_side=sorted(((v['N'], v['W0'], v['g_s'], vside.get(vk(v))) for v in vacs), key=lambda t: t[2]), pressed=pressed, top=top)
    json.dump(out, open(outfn, 'w'), indent=1, default=str)
    log(f'STEERJSON {st}: top N {top["N"]:.0f} W0 {top["W0"]:.3g} g_s {top["g_s"]:.4f} SU({top["n_c"]}) n_f {top["n_f"]:g} r {top["r"]:.3g} m_pD/m_p {top["dD_p"]:.3g} xi {top["xi_D"]:.3f}: '
        f'board OUT {top["OUT"]}, n_s pull {top.get("ns_pull")}, chi2 {top.get("chi2")}/{top.get("dof")} (p {top.get("p")}), hard {top["hard"]}/4')

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
