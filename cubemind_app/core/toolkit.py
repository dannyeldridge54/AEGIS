"""The Field Toolkit: ONE object that holds the whole field and its subsets as saved items.
Each item: what it says, its standing (DERIVED / COMPUTED / FITTED / INPUT / ASSUMED / CONDITIONAL / OPEN / FAIL), its number if it has one,
the tool that checks it if there is one, what it needs first (prerequisites), and where it came from.
A model can USE it (look up, follow prerequisites), LEARN from it (quiz), and be TESTED against it (grade). Code can re-check every item
that has a tool. Nothing may build on an item that is not usable."""
import json, random
from pathlib import Path
from . import tools

SOLID = {'DERIVED', 'COMPUTED'}                 # may be built on
SOFT = {'FITTED', 'INPUT', 'CONDITIONAL'}       # may be used, must be named as such
BLOCKED = {'ASSUMED', 'OPEN', 'FAIL'}           # may not be built on without saying so

class Toolkit:
    def __init__(self, pack_path):
        self.path = Path(pack_path); d = json.loads(self.path.read_text(encoding='utf-8'))
        self.meta = d.get('meta', {}); self.items = {it['id']: it for it in d['items']}
        for it in self.items.values():
            for n in it.get('needs', []):
                if n not in self.items: raise ValueError(f"{it['id']} needs unknown item {n}")
        self._order()                              # raises on a circular prerequisite

    def _order(self):
        seen, out, stack = set(), [], set()
        def visit(i):
            if i in seen: return
            if i in stack: raise ValueError('circular prerequisite at ' + i)
            stack.add(i)
            for n in self.items[i].get('needs', []): visit(n)
            stack.discard(i); seen.add(i); out.append(i)
        for i in self.items: visit(i)
        return out

    def get(self, i): return self.items[i]
    def sections(self): return sorted({it['section'] for it in self.items.values()})
    def subset(self, section): return [it for it in self.items.values() if it['section'] == section]
    def prerequisites(self, i):
        """Everything item i rests on, in the order it must be established."""
        want, out = set(), []
        def visit(j):
            for n in self.items[j].get('needs', []):
                if n not in want: want.add(n); visit(n); out.append(n)
        visit(i); return out
    def usable(self, i):
        """(may_build_on, reasons). False if the item or anything under it is ASSUMED, OPEN or FAIL."""
        bad = [j for j in self.prerequisites(i) + [i] if self.items[j]['status'] in BLOCKED]
        return (not bad), bad
    def check(self, i):
        """Re-compute an item with its tool. Returns None if it has no tool."""
        t = self.items[i].get('tool')
        if not t: return None
        fit, test, verdict = tools.run(t['name'], t.get('args', {}))
        return {'id': i, 'fit': fit, 'test': test, 'verdict': verdict}
    def check_all(self): return [r for r in (self.check(i) for i in self.items) if r]
    def summary(self):
        by, sec = {}, {}
        for it in self.items.values():
            by[it['status']] = by.get(it['status'], 0) + 1; sec[it['section']] = sec.get(it['section'], 0) + 1
        return {'name': self.meta.get('name'), 'version': self.meta.get('version'), 'items': len(self.items), 'by_status': by, 'by_section': sec,
                'with_tool': sum(1 for it in self.items.values() if it.get('tool'))}
    def search(self, text, k=3):
        """The k items whose words best match the text (plain word overlap; no model)."""
        words = {w for w in ''.join(c.lower() if c.isalnum() else ' ' for c in text).split() if len(w) > 2}
        scored = []
        for it in self.items.values():
            hay = (it['title'] + ' ' + it['statement'] + ' ' + it['section'] + ' ' + it['id']).lower()
            n = sum(1 for w in words if w in hay)
            if n: scored.append((n, it['id']))
        return [i for _, i in sorted(scored, reverse=True)[:k]]
    def export(self): return {'meta': self.meta, 'items': list(self.items.values())}

    # learning and testing
    def quiz(self, n=10, section=None, seed=None):
        """Questions with known answers: numbers (graded by tolerance) and standings (graded exactly)."""
        rnd = random.Random(seed); pool = [it for it in self.items.values() if section in (None, it['section'])]
        qs = []
        for it in pool:
            if isinstance(it.get('value'), (int, float)):
                qs.append({'id': it['id'], 'kind': 'number', 'question': f"Give the value: {it['title']}" + (f" (in {it['unit']})" if it.get('unit') else '')})
            qs.append({'id': it['id'], 'kind': 'standing', 'question': f"What is the standing of: {it['title']}? One of DERIVED, COMPUTED, FITTED, INPUT, ASSUMED, CONDITIONAL, OPEN, FAIL."})
        rnd.shuffle(qs); return qs[:n]
    def grade(self, q, answer):
        it = self.items[q['id']]
        if q['kind'] == 'standing': return str(answer).strip().upper() == it['status']
        try: a = float(answer)
        except (TypeError, ValueError): return False
        v = float(it['value']); tol = it.get('tol', 1e-3)
        return abs(a - v) <= tol * max(1.0, abs(v))
    def lesson(self, i):
        """A short text a language model can be given: the item, its standing, and what it rests on."""
        it = self.items[i]; ok, bad = self.usable(i)
        lines = [f"{it['title']} — {it['status']}.", it['statement']]
        if 'value' in it: lines.append(f"Value: {it['value']}" + (f" {it['unit']}" if it.get('unit') else ''))
        pre = self.prerequisites(i)
        if pre: lines.append('Rests on: ' + '; '.join(self.items[j]['title'] for j in pre) + '.')
        if not ok: lines.append('Do not build on this without saying so: ' + ', '.join(f"{self.items[j]['title']} is {self.items[j]['status']}" for j in bad) + '.')
        lines.append('Source: ' + it.get('source', 'not recorded') + '.'); return '\n'.join(lines)
