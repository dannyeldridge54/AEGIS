"""Our pattern first: every record gets a geometric address and a token signature; recall uses both (no model).

address(text)    where a thing sits on the UFE map: ring, anchor, shape, weight, orbifold, epoch, layer, side
                 (the code-only rules of the earlier node, tools/cubemind_node/node1.py AUTO_RULES, plus the container layer)
tokens(text)     what it says: the field words in it, from a vocabulary built from the field pack itself
Catalog          every toolkit item: sha-256 of its content + address + token signature; logged when the content changes
pattern_first(q) the closest catalog items to a question by shared address markers AND shared tokens - looked up
                 BEFORE anything new is tried, so a lens or a container attempt starts from what we already have.
"""
import hashlib, json, re

RULES = dict(
    ring=[('R1', r'serapis|eisenstein|z2\s*[x×]\s*z2|t\^?6\s*/'), ('R2', r'\bweave\b|yfork|z6-?ii|\bz6\b'),
          ('R3', r'late thread|dark energy|\bdesi\b|\bw0\b|quintessence'), ('R4', r'leptogenesis|baryogenesis|dark matter|standard model|neutrino|\bquarks?\b|koide'),
          ('R5', r'swampland|\btcc\b|distance conjecture|microscope|\bbbn\b|\bbridges?\b')],
    anchor=[('rho', r'\brho\b|ρ|e\^\{?i\s*\\?pi\s*/\s*3|hexagonal|three-fold'), ('i', r'\btau\s*=\s*i\b|τ\s*=\s*i\b|square lattice|two-fold|\bknot i\b'),
            ('cusp', r'\bcusp|large volume|decompactif|far out|plateau'), ('bound', r'upper limit|lower limit|\bbounds?\b|constraints?\b')],
    weight=[('2', r'weight[- ]?2\b|\be_?2\(|e₂'), ('3/2', r'weight[- ]?3/2|e_?\{?3/2|e₃⸝₂|e\(s,\s*3/2\)|e32')],
    orbifold=[('Z2xZ2', r'z2\s*[x×]\s*z2'), ('Z6-II', r'z6-?ii')],
    epoch=[('quantum', r'compactif|\bmoduli\b|orbifold|orientifold|calabi'), ('inflation', r'inflation|spectral index|\bn_s\b|tensor-to-scalar|\btilt\b'),
           ('reheating', r'reheat|kination'), ('bbn', r'\bbbn\b|nucleosynthesis|deuterium'), ('recombination', r'\bcmb\b|recombination'),
           ('structure', r'sigma_?8|σ8|galax|structure formation|weak lensing'), ('late', r'dark energy|\bdesi\b|\bw0\b|hubble tension|\bh0\b|late')],
    layer=[('container', r'container|\bhold|holding|volume|racetrack|stabili[sz]|\bcopy\b|hump|basin|handover|hand-over'),
           ('torus', r'modular|eisenstein|\btorus|lattice|knots?\b'), ('pyramid', r'potential|vacuum|hessian|stability'), ('turnover', r'turnover|turning point'),
           ('cube', r'orbifold|orientifold|moduli|calabi'), ('fold', r'\bfold|\bweave\b'), ('dilaton', r'dilaton|string coupling'),
           ('forces', r'gauge|standard model|yukawa|alpha_?s|proton|unif'), ('cosmology', r'inflation|\bcmb\b|reheat|\bbbn\b'),
           ('late universe', r'dark energy|\bdesi\b|late universe|hubble')])
_RX = {k: [(v, re.compile(p, re.I)) for v, p in rules] for k, rules in RULES.items()}
KEYS = tuple(RULES) + ('shape', 'side')

def address(text):
    """Markers by word count (ties go to the earlier value). Same rules every time, no model."""
    mk = {}
    for k, rules in _RX.items():
        best, bh = None, 0
        for v, rx in rules:
            h = min(len(rx.findall(text)), 5)
            if h > bh: best, bh = v, h
        if best: mk[k] = best
    mk['shape'] = {'rho': 'hexagonal', 'i': 'square', 'cusp': 'stretched'}.get(mk.get('anchor'), 'general')
    mk['side'] = 'left' if mk.get('epoch') in ('inflation', 'reheating', 'bbn', 'recombination') else 'right' if mk.get('epoch') in ('structure', 'late') else 'centre'
    return mk

STOP = set('the and for with from that this are was were its into than then over under only also each which what when where how does not but has have had '
           'our out can may one two all any per via about there their them they you your who why use used using made make more most less some such very'.split())
def _words(text): return [w for w in re.split(r'[^a-z0-9_]+', text.lower()) if len(w) > 2 and w not in STOP]

def item_text(it): return ' '.join(str(it.get(k, '')) for k in ('id', 'section', 'title', 'statement', 'status', 'source'))

class Catalog:
    """The toolkit as a catalog: where each item sits (geometry) and what it says (tokens)."""
    def __init__(self, toolkit, store=None):
        self.tk = toolkit; self.vocab = set(); self.rows = {}
        for it in toolkit.items.values(): self.vocab.update(_words(item_text(it)))
        for i, it in toolkit.items.items():
            t = item_text(it)
            self.rows[i] = {'sha': hashlib.sha256(json.dumps(it, sort_keys=True).encode()).hexdigest(),
                            'address': address(t), 'tokens': sorted(set(_words(t)))}
        if store is not None: store.log_catalog(self.rows)          # hash + geometry + token log, written when content changes
    def tokens(self, text): return sorted({w for w in _words(text) if w in self.vocab})
    def pattern_first(self, text, k=4):
        """Closest items: 2 points per shared address marker (shape/side count half), 1 per shared token. Ties: fewer prerequisites first."""
        a, toks = address(text), set(self.tokens(text)); scored = []
        for i, r in self.rows.items():
            geo = 0
            for key, v in a.items():
                if r['address'].get(key) != v: continue
                if key in ('shape', 'side'): geo += 0 if v in ('general', 'centre') else 1
                else: geo += 2
            tok = len(toks & set(r['tokens']))
            if tok or geo >= 4: scored.append((geo + tok, tok, -len(self.tk.items[i].get('needs', [])), i))
        return [s[-1] for s in sorted(scored, reverse=True)[:k]], a, sorted(toks)
