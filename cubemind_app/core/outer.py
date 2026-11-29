"""Outer miner: looks on arXiv for new papers on our OPEN and ASSUMED items, our pattern first.

Every 2 hours it takes the next open item (round robin), builds a query from that item's own tokens, asks the arXiv API
(standard library only, one request, then a pause, within arXiv's 1-request-per-3-seconds rule) and files up to 5 papers.
Each paper is placed on the UFE map (geometry.address) and scored by how many markers and tokens it shares with the item.
A paper is a LEAD, never evidence: nothing it says enters the toolkit until a locked test or a referee has checked it."""
import re, threading, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from .geometry import address, _words

API = 'https://export.arxiv.org/api/query?'
NS = {'a': 'http://www.w3.org/2005/Atom'}
OPEN = ('OPEN', 'ASSUMED', 'CONDITIONAL', 'FAIL')

DOMAIN = {'container': 'moduli stabilization', 'torus': 'modular invariant', 'pyramid': 'scalar potential', 'cube': 'string compactification',
          'dilaton': 'dilaton', 'forces': 'grand unification', 'cosmology': 'inflation', 'late universe': 'dark energy', 'fold': 'orbifold'}
GENERIC = set('about after against away before being building cannot candidate checked conditions data description exists fewer finite fit '
              'forms inside itself need object postulate predicted relaxes resting room stops term theory behave cycle sector doublet band '
              'carry flat form founding lock law mass mat excess acoustic'.split())

def query_for(item, catalog, n=2):
    """A domain phrase from the item's map layer, plus its rarest title words that are physics words (no D-numbers, no plain English)."""
    freq = {}
    for r in catalog.rows.values():
        for t in r['tokens']: freq[t] = freq.get(t, 0) + 1
    title = [w for w in _words(item['title']) if not any(ch.isdigit() for ch in w) and w not in GENERIC and '_' not in w]
    pick = sorted(set(title), key=lambda t: (freq.get(t, 0), t))[:n]
    dom = DOMAIN.get(catalog.rows[item['id']]['address'].get('layer'))
    terms = ([f'"{dom}"'] if dom else []) + pick
    return ' AND '.join(f'all:{t}' for t in terms), ([dom] if dom else []) + pick

def fetch(q, k=5, get=None):
    url = API + urllib.parse.urlencode({'search_query': q, 'start': 0, 'max_results': k, 'sortBy': 'submittedDate', 'sortOrder': 'descending'})
    if get is None:
        req = urllib.request.Request(url, headers={'User-Agent': 'CubeMind/1 (personal research)'})
        with urllib.request.urlopen(req, timeout=30) as r: xml = r.read().decode('utf-8', 'replace')
    else: xml = get(url)
    out = []
    for e in ET.fromstring(xml).findall('a:entry', NS):
        g = lambda t: re.sub(r'\s+', ' ', (e.findtext('a:' + t, '', NS) or '')).strip()
        out.append({'arxiv': g('id').rsplit('/abs/', 1)[-1], 'title': g('title'), 'summary': g('summary')[:1200], 'published': g('published')[:10]})
    return out

def score(paper, item_row):
    a = address(paper['title'] + ' ' + paper['summary'])
    geo = sum(1 for k, v in a.items() if k not in ('shape', 'side') and item_row['address'].get(k) == v)
    tok = len(set(_words(paper['title'] + ' ' + paper['summary'])) & set(item_row['tokens']))
    return a, geo, tok

class Miner(threading.Thread):
    def __init__(self, store, toolkit, catalog, every_h=2, get=None):
        super().__init__(daemon=True, name='outer'); self.store, self.tk, self.cat, self.every, self.get = store, toolkit, catalog, every_h * 3600, get
        self.stop_flag = threading.Event(); self.k = 0; self.last = None
    def open_items(self): return sorted(i for i, it in self.tk.items.items() if it['status'] in OPEN)
    def step(self):
        items = self.open_items()
        if not items: return None
        it = self.tk.items[items[self.k % len(items)]]; self.k += 1
        q, words = query_for(it, self.cat)
        try:
            papers = fetch(q, get=self.get)
            if not papers and len(words) > 1:                     # too narrow: retry once with fewer words, after arXiv's pause
                time.sleep(3 if self.get is None else 0); words = words[:-1]
                papers = fetch(' AND '.join(f'all:"{t}"' if ' ' in t else f'all:{t}' for t in words), get=self.get)
        except Exception as e:
            self.last = {'item': it['id'], 'query': words, 'error': str(e)[:200], 'when': time.time()}; return self.last
        kept = 0
        for p in papers:
            a, geo, tok = score(p, self.cat.rows[it['id']])
            if tok >= 2: self.store.add_paper(it['id'], p, a, geo, tok); kept += 1
        self.last = {'item': it['id'], 'query': words, 'found': len(papers), 'kept': kept, 'when': time.time()}; return self.last
    def run(self):
        self.stop_flag.wait(300)                                   # let start-up settle
        while not self.stop_flag.is_set():
            try: self.step()
            except Exception: pass
            self.stop_flag.wait(self.every)
