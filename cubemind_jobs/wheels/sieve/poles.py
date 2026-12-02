"""C354 one container for every pole map (Danny 18:26: built to run the fastest): knob map -> axes -> cube -> census -> onion -> turning in ONE process
on ONE shared engine, so the unit memo carries from map to map (most board points repeat between them) and the field is loaded once, not six times.
Each map still writes its own file. Timing per map is written to cloud_runs/C354_poles.json."""
import os, json, time
def run():
    from sieve import core as CO
    shared = CO.Core(); _Core = CO.Core; CO.Core = lambda *a, **k: shared   # every map gets the same engine (and its memo)
    from sieve import knobmap as KM, axes as AX, cube as CB, census as CS, onion as ON, scales as SC
    tm = {}; t0 = time.time()
    try:
        for name, fn in (('knobmap', KM.build), ('axes', AX.run), ('cube', CB.run), ('census', CS.run), ('onion', ON.run), ('turning', ON.turning), ('scales', SC.run)):
            t = time.time(); fn(); tm[name] = round(time.time() - t, 1)
            json.dump(dict(done=list(tm), seconds=tm, total=round(time.time() - t0, 1), memo_hits=shared.stats.get('hits'), calls=shared.stats.get('calls')), open('cloud_runs/C354_poles.json', 'w'), indent=1)
    finally: CO.Core = _Core
    return tm
if __name__ == '__main__':
    os.environ.setdefault('WHEEL_NORECORD', '1'); print(run())
