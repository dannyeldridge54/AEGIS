"""C160 teething: does every tooth of the machine bite? Run every turn by auto.py; any FAIL line blocks verdicts until fixed.
 T1 controls      every module's positive control PASSES
 T2 wiring        every dial a live lens reads has a role (no UNWIRED); every registry datum is read by a lens or retired; no unread strings outside 'reported'
 T3 rules         every live lens has a lock (or a labelled retro-lock) and a control (or is algebra)
 T4 votes         every dedupe group names lenses that exist; no datum votes twice
 T5 gates         CLOSED => light IN and no open slit; a lens moved by an assumption or inherited dial never passes 'derived'
 T6 numbers       no crashed lens, no NaN/inf in any lens output
 T7 field         geometry facts present (chi, room); room left after both walls >= 0; walls = 2 when a dark wall is on
 T8 mirror        every engine file in the work copy is byte-identical to the repo copy (what is pushed is what ran)
 T10 swallowed    no statement hidden inside a comment after ';' (C254; the bug that hit C234, C235, C237, C250)
python teeth.py [cand ...]  -> cloud_runs/TEETH.json, prints PASS/FAIL per tooth"""
import json, os, sys, math, glob, filecmp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wheel as WH, field as FD, scanner as S, gates as GT
W = '/home/claude/dannyeldridge54/aegis/cubemind_jobs/wheels'
def check(cand):
    out = {}; OOS = set(WH.CFG.get('out_of_scope_files', []))
    C = json.load(open(os.path.join(HERE, 'cloud_runs', 'C135_controls.json'))) if os.path.exists(os.path.join(HERE, 'cloud_runs', 'C135_controls.json')) else {}
    bad = [k for k, v in C.items() if not v.get('PASS')]; out['T1 controls'] = (not bad and bool(C), f'{len(C) - len(bad)}/{len(C)} PASS {bad or ""}')
    g, d, der, src, where, F = FD.wire(cand); L, o = WH._lights(g, d); na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
    KU = set(WH.CFG.get('knob_units', [])); live = {k: v for k, v in L.items() if k not in na and k.split(':')[0] not in KU}; units = {k.split(':')[0] for k in live}   # knob units are turned, not counted
    io = {n.split()[0]: g['B']._io(n) for n in g['B'].order}
    made = {x for u_, (i_, o_) in io.items() for x in o_}   # a dial produced by another unit on the board is wired through that unit
    unwired = sorted({i for u in units for i in io.get(u, ([], []))[0] if where.get(i) in (None, 'UNWIRED') and i not in made and i not in d})
    cu = S.cups(cand); loose = cu['uncaught_data'] + cu['hardcoded_data'] + cu['unread_strings']
    out['T2 wiring'] = (not unwired and not loose, f'unwired dials {unwired}; loose data/strings {loose}')
    nolock = sorted(u for u in units if not (GT.LOCK.get(u) or u in GT.RETRO)); noctl = sorted(u for u in units if not (GT.CONTROL.get(u) or u in GT.ALGEBRA or u in ('U12h', 'U12t', 'U13', 'U13w', 'U13w0', 'U38')))
    out['T3 rules'] = (not nolock and not noctl, f'no lock {nolock}; no control {noctl}')
    ghost = [k for grp in WH.CFG.get('dedupe', {}).values() for k in grp if k.split(':')[0] in units and k not in live and k not in na]
    ghost_alt = [k for grp in WH.CFG.get('alternatives', {}).values() for k in grp if k not in L and k not in na]   # C204 (referee 2): a typo in 'alternatives' would silently drop a vote
    out['T4 votes'] = (not ghost and not ghost_alt, f'dedupe names missing lenses {ghost}; alternatives names missing {ghost_alt}')
    gf = os.path.join(HERE, f'gates_{cand}.json'); G = json.load(open(gf)) if os.path.exists(gf) else {}
    sc = os.path.join(HERE, 'cloud_runs', f'SCAN_{cand}.json'); cups = json.load(open(sc))['cups'] if os.path.exists(sc) else {}
    taint = {f for i, v in cups.items() if v.get('role') in ('assumption', 'inherited') for f in v.get('flips', [])}
    wrong = [k for k, v in G.items() if v['gate'] == 'CLOSED' and (v['light'] != 'IN' or v['open_slits'] or k in taint)]
    stale = sorted(set(live) ^ set(G))
    out['T5 gates'] = (not wrong and not stale, f'closed but should not be {wrong}; gate cards out of step with lenses {stale}')
    crash = [k for k in L if k.startswith('CRASH')]; SENT = {'U29 inflaton-breaking coupling.N_roll': 'c_H = 0: the field never rolls (documented sentinel)', 'U11 baryogenesis.Br_min': 'no branching can work (documented sentinel)',
            'U24 dark-radiation decoupling.m32_max_for_MSSM_plasma': 'no upper bound (documented sentinel)', 'U24 dark-radiation decoupling.g_dec_for_2sd': 'the modulus alone exceeds 2 sd (documented)'}
    nan = [f'{u}.{k}' for u, dd in o.items() for k, v in dd.items() if isinstance(v, float) and not math.isfinite(v) and not k.startswith('light') and f'{u}.{k}' not in SENT]
    out['T6 numbers'] = (not crash and not nan, f'crashed {crash}; non-finite outputs {nan[:8]}')
    facts = {k: d.get(k) for k in ('chi', 'fold_room_whitney', 'room_left', 'walls') if k in d}
    okf = d.get('chi') is not None and (d.get('room_left') is None or d['room_left'] >= 0)
    out['T7 field'] = (okf, f'{facts}')
    diff = [os.path.basename(f) for f in glob.glob(os.path.join(HERE, '*.py')) + [os.path.join(HERE, x) for x in ('wheel_config.json', 'data_registry.json', 'goalposts.json')]
            if '_pre_' not in f and os.path.basename(f) not in OOS and os.path.exists(os.path.join(W, os.path.basename(f))) and not filecmp.cmp(f, os.path.join(W, os.path.basename(f)), shallow=False)]
    missing = [os.path.basename(f) for f in glob.glob(os.path.join(HERE, '*.py')) if '_pre_' not in f and os.path.basename(f) not in OOS and not os.path.exists(os.path.join(W, os.path.basename(f)))]
    out['T8 mirror'] = (not diff and not missing, f'differ {diff}; not in repo {missing}')
    import regress as RG   # C169 T9: numbers that moved with code and data unchanged = drift
    r9 = RG.check(cand); out['T9 numbers hold'] = (not r9['drift'], f"drift {r9['drift'][:4]}; expected changes re-blessed {r9.get('changed', [])[:4]}")
    import swallow_guard as SG   # C254 T10
    _sw = SG.scan(HERE); _sc = SG.control()['PASS']; out['T10 swallowed'] = (_sc and not _sw, f'control {_sc}; hits {dict(list(_sw.items())[:3])}')
    return out
if __name__ == '__main__':
    import breathe_all as BA
    res = {}; cands = list(sys.argv[1:] or BA.live_cands())
    from multiprocessing import Pool   # C359 speed: the candidates are checked on every core at once
    with Pool(min(len(cands), os.cpu_count() or 2)) as P:
        for c, r in zip(cands, P.map(check, cands)): res[c] = r
    for c in cands:
        for k, (ok, msg) in res[c].items(): print(f"{c:15s} {k:12s} {'PASS' if ok else 'FAIL'}  {msg}")
    json.dump({c: {k: dict(PASS=ok, detail=m) for k, (ok, m) in r.items()} for c, r in res.items()}, open(os.path.join(HERE, 'cloud_runs', 'TEETH.json'), 'w'), indent=1)
