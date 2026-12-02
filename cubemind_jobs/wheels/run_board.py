"""Launcher (C395 speed fix): run the live board / field from any working directory.
usage: python run_board.py <candidate> [json-overrides]   -> wires the candidate and prints the light counts"""
import os, sys, json
WH = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(WH, '..', '..'))
os.chdir(ROOT); sys.path[:0] = [ROOT, WH]
for h in ('a723d5aa1c7b:x2', 'adf9c88ce30c:x1', '042dbd0e33ec:x3'):            # rebuild any missing ring cache (3 s each)
    k = h.replace(':', '_')
    if not os.path.exists(os.path.join(WH, 'cloud_runs', 'ring_cache', f'{k}.pkl')):
        sys.argv = ['build_rings.py', 'none']; src = open(os.path.join(WH, 'build_rings.py')).read().split('\nif __name__')[0]
        cwd = os.getcwd(); g = {'__file__': os.path.join(WH, 'build_rings.py')}; exec(compile(src, 'build_rings', 'exec'), g); os.chdir(cwd)
        e = g['IDX'][h.split(':')[0]]; cwd = os.getcwd(); os.chdir(os.path.join(WH, 'cloud_runs')); print('ring', h, g['build'](h.split(':')[0], h.split(':')[1])[1]); os.chdir(cwd)
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] != 'none':
    import field as F
    over = json.loads(sys.argv[2]) if len(sys.argv) > 2 else None
    r = F.wire(sys.argv[1], quiet=True, over=over)
    ds = [x for x in (r if isinstance(r, tuple) else [r]) if isinstance(x, dict)]
    vals = {}
    for d in ds:
        for k in ('fold_h21m', 'bulk_min', 'room_left', 'fold_room_whitney'):
            if k in d and not isinstance(d[k], str): vals.setdefault(k, d[k])
    for d in ds:
        for k in ('vac_w0_point', 'vac_twin', 'vac_N_gs', 'gs_m'):
            if k in d and not isinstance(d[k], str): vals.setdefault(k, d[k])
    try:
        import live_board as LB
        vals['U82'] = LB.u82(vals.get('vac_w0_point', 0.0), vals.get('vac_twin', 0.0), vals.get('vac_N_gs', -1.0), vals.get('room_left', 0.0), vals.get('gs_m', 0.12))
    except Exception as ex: vals['U82'] = 'error ' + repr(ex)[:80]
    print(json.dumps(vals, default=str))
