"""N7 container (term 12) for the Hexagon engine — D2422. Reads the same F_T as D2418 (tools/bridge/two_object_handover.py) and puts the
container's numbers on the bus: where the separate copy rests during inflation, how heavy it is (expansion rate WITH the inflation energy,
D2394a), the racetrack's end minimum, and the locked hand-over runs (D2418) as stored results. It has no data term in the Bloom score; it can only
FLAG. Its postulate step scans the copy strength h for one that is BOTH heavy (m^2/H^2 >= 9/4) AND rests within 1% of the racetrack minimum."""
import functools, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.abspath(os.path.join(HERE, '..', '..'))

@functools.lru_cache(maxsize=1)
def _ft():
    import numpy as np
    cwd = os.getcwd(); os.chdir(AEGIS)
    try:
        src = open('tools/bridge/two_object_handover.py').read().split("\nout={'path'")[0]; ns = {}; exec(src, ns)
    finally: os.chdir(cwd)
    _F = ns['_FT']
    FT = lambda s: float(_F(math.log(s)))
    d2 = lambda s: (float(_F(math.log(s), 2)) - float(_F(math.log(s), 1))) / s ** 2
    return FT, d2, ns['SSTAR'], ns['FS_of_left']

@functools.lru_cache(maxsize=256)
def copy_state(h, fs=1.0):
    """Resting point of fs s^-3 + h F_T(s) on the size's lattice (i line) and its canonical mass^2 / H^2 with H^2 = (fs + U_min)/3."""
    from scipy.optimize import minimize_scalar
    FT, d2, SSTAR, _ = _ft()
    U = lambda s: fs * s ** -3 + h * FT(s)
    s = minimize_scalar(U, bounds=(1.01, 60), method='bounded', options=dict(xatol=1e-12)).x
    Upp = 12 * fs * s ** -5 + h * d2(s)
    return dict(s=s, m2_over_H2=(2 / 3) * s * s * Upp / ((fs + U(s)) / 3), U_min=U(s))

def stored_handover():
    p = os.path.join(AEGIS, 'field_tests', 'results', 'd2418_two_object_handover.json')
    try: return json.load(open(p))
    except Exception: return {}

class Container:
    name = 'N7 container'
    H_COPY = 0.1
    def run(self, bus):
        FT, d2, SSTAR, _ = _ft(); c = copy_state(self.H_COPY)
        bus.put(self.name, 'copy_h', self.H_COPY, 'INPUT (D2411)')
        bus.put(self.name, 'copy_rest_s', c['s'], 'LIVE'); bus.put(self.name, 'copy_m2_over_H2', c['m2_over_H2'], 'LIVE (D2394a convention)')
        bus.put(self.name, 'racetrack_s_star', SSTAR, 'STORED (D2362)')
        bus.put(self.name, 'rest_mismatch_pct', 100 * (c['s'] / SSTAR - 1), 'LIVE')
        for k, r in stored_handover().items():
            if k.startswith('h') and isinstance(r, dict) and 'leftover_energy' in r:
                bus.put(self.name, f'handover_{k}_leftover', r['leftover_energy'], 'RUN (D2418)' if r.get('status') == 0 else 'RUN, solver status != 0: unreliable')
        return dict(copy_heavy=c['m2_over_H2'] >= 2.25, rest_matches_racetrack=abs(c['s'] / SSTAR - 1) <= 0.01)
    def scan(self, hs=None):
        hs = hs or [10 ** (-2 + 4 * i / 80) for i in range(81)]
        _, _, SSTAR, _ = _ft(); rows = []
        for h in hs:
            c = copy_state(round(h, 12)); rows.append(dict(h=h, s=c['s'], m2_over_H2=c['m2_over_H2'], heavy=c['m2_over_H2'] >= 2.25, matched=abs(c['s'] / SSTAR - 1) <= 0.01))
        return rows
    def postulates(self, bus, knobs):
        rows = self.scan(); both = [r for r in rows if r['heavy'] and r['matched']]; SSTAR = _ft()[2]
        if both: return [dict(node=self.name, why=f"copy strength h = {both[0]['h']:.3g} is heavy and rests at the racetrack minimum", knobs=None)]
        heavy = [r for r in rows if r['heavy']]; match = [r for r in rows if r['matched']]
        why = (f'FLAG term 12: no copy strength in 0.01-100 is both heavy (m^2/H^2 >= 9/4) and resting within 1% of s* = {SSTAR:.3f}. ' +
               (f"Heavy from h = {heavy[0]['h']:.3g} (rests at s = {heavy[0]['s']:.3f}); " if heavy else 'never heavy; ') +
               (f"matched near h = {match[0]['h']:.3g} (m^2/H^2 = {match[0]['m2_over_H2']:.2f})." if match else 'never matched.'))
        return [dict(node=self.name, why=why, knobs=None)]
