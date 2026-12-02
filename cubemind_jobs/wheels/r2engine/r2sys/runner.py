"""Worker process: teeth + golden once, then claim -> lock gate -> run -> validate gate -> write. One BLAS thread per process."""
import os, time, json, hashlib, traceback
for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'NUMEXPR_NUM_THREADS'): os.environ[k] = '1'
from .ledger import Ledger
from .kinds import KINDS

def lock_ok(root, lock):
    locks = json.load(open(os.path.join(root, 'locks.json')))
    p = os.path.join(root, 'locks', lock)
    return lock in locks and os.path.exists(p) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == locks[lock]

def worker(root, wid, t_end):
    L = Ledger(os.path.join(root, 'ledger.sqlite')); enabled = []
    for k, K in KINDS.items():
        try:
            ok, info = K['teeth'](); gold = K['golden']() if ok else False
        except Exception as e: ok, info, gold = False, str(e)[:200], False
        L.event(wid, f'teeth {k}: {ok} {info}; golden {gold}')
        if ok and gold: enabled.append(k)
    while time.time() < t_end and enabled:
        t = L.claim(wid, enabled)
        if t is None: time.sleep(2); continue
        tid, kind, params, lock = t; t0 = time.time()
        if not lock_ok(root, lock): L.finish(tid, kind, False, 'lock', dict(reason=f'lock {lock} missing or sha256 mismatch'), 0); continue
        try: data = KINDS[kind]['run'](params)
        except Exception: L.finish(tid, kind, False, 'run', dict(reason=traceback.format_exc()[-600:]), time.time() - t0); continue
        ok, why = KINDS[kind]['validate'](data)
        L.finish(tid, kind, ok, 'validate' if not ok else 'pass', dict(data, gate_note=why), time.time() - t0)
        if ok:
            for ch in data.get('children', []): L.add(ch['id'], ch['kind'], ch['params'], ch['lock'], ch.get('priority', 0.0))   # spawning: each result seeds its own next calculations
        L.event(wid, f'{tid} {"ok" if ok else "REJECT " + why} {time.time() - t0:.1f}s')
