"""R2 engine entry (CubeMind job cm_r2_flux). sync + predictor in this process, workers as separate processes, all through one ledger.
Prints one JSON line: c1 teeth+golden passed in every worker, c2 no task left claimed or failed, c3 every queued task finished."""
import os, sys, json, time, hashlib
from multiprocessing import Process
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r2sys.ledger import Ledger
from r2sys import sync, predictor, runner
CFG = dict(minutes=600, workers=0, stale_s=3600)
try: CFG.update(json.load(open(os.path.join(HERE, 'config.json'))))
except Exception: pass
if __name__ == '__main__':
    t0 = time.time(); t_end = t0 + 60 * CFG['minutes']; L = Ledger(os.path.join(HERE, 'ledger.sqlite'))
    nin = sync.import_tasks(L, HERE); L.event('main', f'imported {nin}'); predictor.reprioritise(L)
    nw = CFG['workers'] or max(1, (os.cpu_count() or 4) - 2)
    procs = [Process(target=runner.worker, args=(HERE, f'w{i}', t_end)) for i in range(nw)]
    for p in procs: p.start()
    while time.time() < t_end:
        time.sleep(10); L.release_stale(CFG['stale_s']); sync.import_tasks(L, HERE); predictor.reprioritise(L); sync.export_results(L, HERE)
        c = L.counts(); json.dump(dict(t=time.strftime('%H:%M:%S'), counts=c), open(os.path.join(HERE, 'progress.json'), 'w'))
        if not c.get('queued') and not c.get('claimed'): break
        if not any(p.is_alive() for p in procs): break
    for p in procs: p.terminate()
    sync.export_results(L, HERE); c = L.counts()
    teeth = [w for t, w, e in L.c.execute("select t, who, what from events where what like 'teeth%'")]
    golden_all = all('golden True' in e for e, in L.c.execute("select what from events where what like 'teeth%'"))
    res = dict(c1_ok=int(golden_all and len(teeth) == nw), c2_ok=int(not c.get('claimed') and not c.get('failed')), c3_ok=int(not c.get('queued')),
               counts=c, workers=nw, seconds=round(time.time() - t0), category='physics/r2-engine')
    res['hash'] = hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12]; print(json.dumps(res))
