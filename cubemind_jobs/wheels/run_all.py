"""wheel.py run: everything at once, in order, one report (C140).
controls -> derivations (dP quivers, dimer, thread field, fermion fits read) -> field (every candidate) -> song (cosmology, all notes) -> interlace ->
scanner (cups, reservoirs) -> compass (breathe until still) -> gap register. Each stage's verdict goes into cloud_runs/RUN_<date>.json.
  python run_all.py [candidate] [--quick]   (--quick skips the song and the compass, the two slow stages)"""
import sys, os, json, time, io, contextlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def stage(name, fn):
    t = time.time(); buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): r = fn()
        ok = True
    except Exception as e: r, ok = repr(e), False
    print(f"[{'ok' if ok else 'FAIL'}] {name} ({time.time() - t:.0f} s)"); return dict(ok=ok, out=buf.getvalue()[-3000:], result=r if isinstance(r, (dict, list, str, int, float)) else str(r)[:500])
if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'quiver_mirror'; quick = '--quick' in sys.argv; rep = dict(candidate=cand, t=time.strftime('%Y-%m-%d %H:%M'))
    import controls as CT
    rep['controls'] = stage('controls (E21)', lambda: {f.__name__: f()['PASS'] for f in (CT.c_ruler, CT.c_cmb_priors, CT.c_growth, CT.c_chronometer, CT.c_breath, CT.c_embed, CT.c_lvs, CT.c_joint, CT.c_field, CT.c_mh, CT.c_boltz)})
    if not all(rep['controls']['result'].values()) if isinstance(rep['controls']['result'], dict) else True: print('a control FAILED - verdicts below do not count')
    import dpquiver as DQ, dimer as DM, thread as TH
    rep['derive_dP'] = stage('dP quivers from geometry', lambda: DQ.control())
    rep['derive_dimer'] = stage('dimer superpotential (Z3 control)', lambda: DM.control())
    rep['derive_thread'] = stage('thread field (LCDM limit)', lambda: TH.E_of(1e-8, 0.31, 9e-5)[1])
    import field as FD, wheel as WH
    def fields():
        out = {}
        for c, v in WH.CFG['candidates'].items():
            if v.get('field'): out[c] = WH._count(FD.spin_field(c, quiet=True)['L'])
        return out
    rep['field'] = stage('field: every candidate', fields)
    if not quick:
        rep['song'] = stage('song (cosmology, all notes)', lambda: subprocess.run([sys.executable, os.path.join(HERE, 'song.py'), 'fit'], capture_output=True, text=True, timeout=5000).stdout[-1500:])
    import interlace as IL
    rep['interlace'] = stage('interlace map (LCDM end)', lambda: IL.band_report(IL.notes_all(0.688, 0.1402, -1.0, 0.0)))
    import scanner as SC
    rep['scanner'] = stage('scanner cups', lambda: {k: (v if isinstance(v, list) else len(v)) for k, v in SC.cups(cand).items() if k != 'unknown'})
    if not quick:
        import compass_field as CF
        rep['compass'] = stage('compass breath', lambda: CF.run(cand, 4)[0])
    import gates as GT
    rep['gates'] = stage('referee gates', lambda: (lambda C: dict(closed=sum(1 for v in C.values() if v['gate'] == 'CLOSED'), total=len(C)))(GT.cards(cand)))
    import gaps as GP
    rep['gaps'] = stage('gap register', lambda: dict(register=len(GP.build(cand)), deep=sum(1 for x in GP.deep(cand) if x['kind'] != 'info')))
    import equation as EQ
    rep['equation'] = stage('equation write-up (G47)', lambda: EQ.build(cand)[0])
    fn = os.path.join(HERE, 'cloud_runs', f"RUN_{time.strftime('%Y%m%d_%H%M')}_{cand}.json"); json.dump(rep, open(fn, 'w'), indent=1, default=str)
    print('field:', rep['field']['result']); print('gates:', rep['gates']['result']); print('gaps:', rep['gaps']['result']); print('report:', fn)
