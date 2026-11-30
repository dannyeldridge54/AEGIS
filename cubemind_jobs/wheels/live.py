"""Live loop (C114): the field respins itself when the world changes.
Watches data_registry.json, wheel_config.json, live_board.py, field.py and cloud_runs/C114_fermion.json. On any change it respins every field
candidate, compares with the last snapshot (cloud_runs/LIVE_state.json) and prints ALERTS for every lens that flipped.
  python live.py once           one check (use from a scheduled task)
  python live.py watch [sec]    keep checking every sec seconds (default 300)"""
import json, os, sys, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
WATCH = ['data_registry.json', 'wheel_config.json', 'live_board.py', 'field.py', 'cloud_runs/C114_fermion.json', 'goalposts.json', 'gaps.py']
STATE = os.path.join(HERE, 'cloud_runs', 'LIVE_state.json')
def fingerprint(): return {f: hashlib.sha1(open(os.path.join(HERE, f), 'rb').read()).hexdigest()[:12] for f in WATCH if os.path.exists(os.path.join(HERE, f))}
def once(force=False):
    old = json.load(open(STATE)) if os.path.exists(STATE) else {}; fp = fingerprint()
    if not force and old.get('fp') == fp: print('live: nothing changed'); return []
    import field as FD, wheel as WH
    cands = [c for c, v in WH.CFG['candidates'].items() if v.get('field')]; snap = {}; alerts = []
    for c in cands:
        L = FD.spin_field(c, quiet=True)['L']; snap[c] = L; prev = old.get('lights', {}).get(c, {})
        for k, v in L.items():
            if prev.get(k) and prev[k] != v: alerts.append(f'{c} {k}: {prev[k]} -> {v}')
        print(f'live {c}: {WH._count(L)}')
    try:
        import gaps as GP; n = len(GP.build('quiver_mirror')); print(f'open gaps on quiver_mirror: {n}')
    except Exception as e: print('gap count failed:', e)
    changed = [f for f in fp if old.get('fp', {}).get(f) != fp[f]]
    print('changed inputs:', changed); print('ALERTS:' if alerts else 'no lens flipped', *alerts, sep='\n  ')
    json.dump(dict(fp=fp, lights=snap, t=time.strftime('%Y-%m-%d %H:%M'), alerts=alerts), open(STATE, 'w'), indent=1)
    return alerts
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'once'
    if cmd == 'once': once(force='--force' in sys.argv)
    else:
        sec = int(sys.argv[2]) if len(sys.argv) > 2 else 300
        while True: once(); time.sleep(sec)
