"""C447 DOMAINS (PREREG_C447_DOMAINS): any domain as a pack on the same wheel_engine Board the UFE uses, so every fold stage runs on it.
A pack module defines: UNITS = [(name, inputs, outputs, fn)], DIALS(key) -> dict, ROLES {input: DATA|DIAL|KNOB|GEOMETRY}, EPOCHS {unit: scale},
SECTORS {unit: name} (optional), LEAD (2-tuple key), VACUA [keys], DATA {name: source} (optional). fn returns outputs incl. light_* in {0, 1, 2}."""
import os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
ROLE_MAP = {'DATA': 'registry', 'DIAL': 'string', 'KNOB': 'knob', 'GEOMETRY': 'geometry'}

class Pack:
    def __init__(self, mod):
        self.mod = mod; self.name = mod.__name__.split('.')[-1]
        self.LEAD = tuple(mod.LEAD); self.VACUA = [tuple(v) for v in getattr(mod, 'VACUA', [mod.LEAD])]
        self.EPOCHS = getattr(mod, 'EPOCHS', {}); self.SECTORS = getattr(mod, 'SECTORS', {}); self._cache = {}

    def board(self):
        import wheel_engine as W
        B = W.Board()
        for name, ins, outs, fn in self.mod.UNITS: B.add(name, engine=W.EngineWheel(name, list(ins), list(outs), fn))
        return B

    def lights(self, c, d):
        B = c['B']; B.values = dict(d); o = B.spin()['outputs']
        return {f'{n.split()[0]}:{k[6:]}': NAME[float(x)] for n, out in o.items() for k, x in out.items() if k.startswith('light_')}, o

    def ctx(self, key):
        key = tuple(key)
        if key in self._cache: return self._cache[key]
        B = self.board(); d = dict(self.mod.DIALS(key)); L, o = self.lights(dict(B=B), d); V = dict(B.spin()['values'])
        units = {n.split()[0]: n for n in B.order}; prod = {}
        for n in B.order:
            for x in B._io(n)[1]: prod.setdefault(x, n.split()[0])
        where = {k: ROLE_MAP.get(v, v) for k, v in getattr(self.mod, 'ROLES', {}).items()}
        c = dict(g=None, d=d, B=B, V=V, L=L, units=units, prod=prod, where=where, gs=key[0], W0=key[1], pack=self)
        self._cache[key] = c; return c

def load(name):
    if os.path.exists(name): spec = importlib.util.spec_from_file_location(os.path.splitext(os.path.basename(name))[0], name); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    else: m = importlib.import_module('packs.' + name)
    return Pack(m)
