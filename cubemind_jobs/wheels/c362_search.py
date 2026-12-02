"""C362 search: every shape x slope x coupling (constant / growing), projected and judged by the board; both cores; live progress in C362_progress.json"""
import json, os, sys, time, warnings, numpy as np
warnings.filterwarnings('ignore'); os.environ.setdefault('WHEEL_NORECORD', '1')
from multiprocessing import Pool
SL = dict(exp=np.linspace(0.2, 2.4, 12), hilltop=np.geomspace(0.3, 3, 12), pngb=np.geomspace(0.3, 3, 12), power=np.geomspace(0.2, 4, 12))
def job(args):
    shape, growing = args
    import coupled2 as Q2
    from sieve import core as CO, stepper as SP
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; b = C.evaluate('quiver_onehost_lbu', st); keep = [l for l in b['scored'] if b['lights'][l] == 'IN']
    rows = []
    for s in SL[shape]:
        for beta in (np.linspace(-0.2, 0.2, 9) if growing else np.linspace(-0.066, 0.066, 9)):
            p = Q2.project(shape, float(s), float(beta), growing)
            if not p: continue
            e = C.evaluate('quiver_onehost_lbu', dict(st, knob_w0=p['w0e'], knob_wa=p['wae']))
            rows.append(dict(shape=shape, slope=float(s), growing=growing, broke=[l for l in keep if e['lights'].get(l) != 'IN' and l not in SP.pending(e)], **p))
    return rows
if __name__ == '__main__':
    t = time.time(); allr = []
    with Pool(2) as P:
        for r in P.imap_unordered(job, [(s, g) for s in SL for g in (False, True)]):   # (guarded points)
            allr += r; json.dump(dict(done=len(allr), seconds=round(time.time() - t)), open('cloud_runs/C362_progress.json', 'w'))
    allr.sort(key=lambda r: (len(r['broke']), abs(r['w0e'] + 0.7943) + abs(r['wae'] + 0.7917)))
    json.dump(dict(rows=allr, best=allr[:10], seconds=round(time.time() - t)), open('cloud_runs/C362_shapes.json', 'w'), indent=1, default=float)
    for r in allr[:8]: print(r['shape'], 'grow' if r['growing'] else 'const', 'slope %.3g beta %+.3f -> (%.3f, %.3f) breaks %d %s' % (r['slope'], r['beta_today'], r['w0e'], r['wae'], len(r['broke']), [x.split(':')[1] for x in r['broke']][:5]))
    print('points', len(allr), 'seconds', round(time.time() - t))
