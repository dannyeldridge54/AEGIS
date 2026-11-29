"""Fields as plug-in modules arranged in a tree (universe -> epochs -> sectors -> particles). Each field declares its dials, state, potential with exact
derivative, observables and goalposts; layers compose fields; zooming in = descending the tree; applications subscribe to observables."""
from dataclasses import dataclass, field as _f
from typing import Callable, Dict, List, Optional
@dataclass
class Goalpost:
    name: str; test: Callable[[dict], bool]; source: str = ''          # source = the D-note / lock that fixed it
@dataclass
class Field:
    name: str
    parent: Optional[str] = None
    dials: Dict[str, float] = _f(default_factory=dict)
    potential: Optional[Callable] = None        # V(state, dials)
    dpotential: Optional[Callable] = None       # exact dV/dphi
    observables: Dict[str, Callable] = _f(default_factory=dict)
    goalposts: List[Goalpost] = _f(default_factory=list)
    status: str = 'stub'                        # stub / built / validated (validated = reproduced a locked result)
    notes: str = ''
REGISTRY: Dict[str, Field] = {}
def register(f: Field): REGISTRY[f.name] = f; return f
def children(name): return [f for f in REGISTRY.values() if f.parent == name]
def tree(name='universe', depth=0):
    out = ['  '*depth + f"{name} [{REGISTRY[name].status}]" if name in REGISTRY else '  '*depth + name]
    for c in sorted(children(name), key=lambda f: f.name): out += tree(c.name, depth + 1)
    return out
