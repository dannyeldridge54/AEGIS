"""C230 speed: one shared, mtime-checked copy of data_registry.json (modules parsed it on every lens call). Read-only by convention."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); _C = [None, None]
def load():
    fn = os.path.join(HERE, 'data_registry.json'); m = os.path.getmtime(fn)
    if _C[0] != m: _C[1] = json.load(open(fn)); _C[0] = m
    return _C[1]
