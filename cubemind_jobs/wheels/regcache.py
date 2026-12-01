"""C230 speed: one shared, mtime-checked copy of data_registry.json (modules parsed it on every lens call). Read-only by convention."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); _C = [None, None]
def load():
    fn = os.path.join(HERE, 'data_registry.json'); m = os.path.getmtime(fn)
    if _C[0] != m: _C[1] = json.load(open(fn)); _C[0] = m
    return _C[1]
SLOTS = {'DES_SN': dict(active=None, options=['DESI_w0wa_DESDovekie', 'DESI_w0wa_DESY5'], what='DES supernova sample in U18/U62 (C287): Dovekie recalibration (default) or DES-SN5YR', src='C287')}   # sieve data rails: slot name -> dict(active=<registry key>, options=[...], what=, src=)
def slot(name, default):
    """the registry key a data slot reads now (sieve.rails 'data' rail); the default when no rail is set"""
    s = SLOTS.get(name); return s['active'] if s and s.get('active') else default
