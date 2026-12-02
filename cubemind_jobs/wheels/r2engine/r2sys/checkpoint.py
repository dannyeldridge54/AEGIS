"""Checkpoint + probe ("reach and feel") layer (C395, Danny 12:44: don't redo the full calculation every time).
Each heavy stage is stored once with a fingerprint (stage name + inputs + the source of its compute function). On the next run the stored
result is NOT trusted blindly: a few cheap probes (spot recomputations, symmetry checks) run against it first. All probes pass -> resume from
the stored result in seconds; any probe fails -> that stage alone is recomputed and stored again.

    from r2sys.checkpoint import stage
    res = stage('P1_lattice', inputs, compute, probes=[probe1, probe2])   # probe(res) -> (ok, note)
"""
import os, json, hashlib, pickle, inspect, time

STORE = os.environ.get('R2_CHECKPOINTS', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'checkpoints'))


def _fp(name, inputs, fn):
    try: src = inspect.getsource(fn)
    except (OSError, TypeError): src = repr(fn)
    try: src += inspect.getsource(inspect.getmodule(fn))      # C395a: any edit to the stage's module (its helpers) also invalidates the checkpoint
    except (OSError, TypeError): pass
    for dep in getattr(fn, 'deps', ()):                         # optional extra modules the stage relies on (e.g. lattice.py)
        try: src += inspect.getsource(dep)
        except (OSError, TypeError): pass
    blob = json.dumps(dict(name=name, inputs=inputs), sort_keys=True, default=str) + src
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


def stage(name, inputs, compute, probes=(), log=print):
    os.makedirs(STORE, exist_ok=True)
    fp = _fp(name, inputs, compute); path = os.path.join(STORE, f'{name}_{fp}.pkl')
    if os.path.exists(path):
        t = time.time(); res = pickle.load(open(path, 'rb')); notes = []
        ok = True
        for p in probes:
            good, note = p(res); notes.append(note); ok = ok and bool(good)
            if not good: break
        if ok:
            log(f'[checkpoint] {name}: resumed from {os.path.basename(path)} - {len(probes)} probes PASS ({time.time() - t:.1f} s): {"; ".join(notes)}')
            return res
        log(f'[checkpoint] {name}: probe FAILED ({notes[-1]}) - recomputing this stage only')
    t = time.time(); res = compute()
    for p in probes:                                  # the same probes must pass on a fresh result too (teeth)
        good, note = p(res)
        if not good: raise AssertionError(f'{name}: probe fails on a fresh computation: {note}')
    pickle.dump(res, open(path + '.tmp', 'wb')); os.replace(path + '.tmp', path)
    log(f'[checkpoint] {name}: computed and stored ({time.time() - t:.1f} s)')
    return res
