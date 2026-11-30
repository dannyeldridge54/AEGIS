"""C146 the gap map: every open gap as a work item (open / working / closed / blocked), tied to its goalpost and gate, plus PREPARED cups -
the gaps each item is expected to open once it closes (anticipated, dormant until their parent closes). Nothing is in an order; items are worked as they can be.
python gapmap.py [candidate]            -> gapmap_<cand>.json + summary
python gapmap.py [candidate] set ID status [note]   (status: open | working | closed | blocked)"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gaps as GP
# what closing each goalpost is expected to open (prepared cups)
PREPARED = {
 'G56': ['dP3 quiver spectrum and anomalies on a723d5aa1c7b:x2', 'LVS closure with a723 chi (72) and its room (136)', 'D7 placement for 24 + mirror D7s within room 136',
         'unification for the SM-like quiver at dP3 (G33)', 'U(1) mass matrix on a723 (which combination is hypercharge)'],
 'G48': ['quartic coefficient Phi/Lambda from a blow-up VEV: is it dynamically small?', 'CKM from the quartic terms (no longer identity)', 'proton decay from the new operators'],
 'G49': ['lepton Yukawas from 37 states', 'neutrino Dirac masses and the inverse seesaw with D7 leptons', 'PMNS from the D7 sector'],
 'G42': ['inflaton potential on the host', 'n_s and running from that inflaton', 'reheating re-derived (kappa from the inflaton couplings)'],
 'G43': ['leptogenesis at the derived T_rh', 'gravitino production at T_rh'],
 'G50': ['room left after both walls; does 24 + mirror still fit?'], 'G51': ['dark D7 placement', 'dark Higgs and the dark electroweak scale'],
 'G54': ['moduli masses vs BBN', 'fifth-force range from the lightest modulus', 'cosmological moduli problem at the derived T_rh'],
 'G35': ['CMB TT/TE/EE likelihood', 'CMB lensing amplitude vs S8 lenses'], 'G22': ['dark-atom transfer function in CAMB-like code', 'Lyman-alpha small-scale power'],
 'G45': ['vacuum energy on the host (uplift)', 'coincidence problem'], 'G24': ['one asymmetry for both walls (kappa = 5.36)', 'sphaleron conversion at T_rh'],
 'G37': ['MCMC chains and convergence', 'Bayesian evidence vs LCDM'],
}
def build(cand='quiver_mirror'):
    fn = os.path.join(HERE, f'gapmap_{cand}.json'); old = json.load(open(fn)) if os.path.exists(fn) else {}
    items = {}
    for g in GP.build(cand) + [dict(id=f'D{i:03d}', source=x['source'], gap=x['gap'], kind=x['kind'], closes=x['closes']) for i, x in enumerate(GP.deep(cand)) if x['kind'] != 'info']:
        key = g['gap']; prev = old.get('items', {}).get(key, {})
        gp = g['gap'].split()[0] if g['source'] == 'D goalpost' else None
        items[key] = dict(source=g['source'], kind=g['kind'], closes=g['closes'], goalpost=gp, status=prev.get('status', 'open'), note=prev.get('note', ''),
                          prepared=PREPARED.get(gp, []) if gp else [])
    # C158: every OPEN referee gate is a live item; when its conditions are met the gate closes and the item closes with it (automatic)
    gf = os.path.join(HERE, f'gates_{cand}.json')
    if os.path.exists(gf):
        for lens, card in json.load(open(gf)).items():
            if card.get('gate') == 'OPEN':
                key = f'[gate] {lens}'; prev = old.get('items', {}).get(key, {})
                items[key] = dict(source='referee gate', kind='gate', closes='; '.join(card.get('cups', [])), goalpost=None, status='open', note=prev.get('note', ''), prepared=[])
    # C162: every container is an item; it closes by itself when its derivation lands inside the window
    cf = os.path.join(HERE, 'cloud_runs', f'CONTAINERS_{cand}.json')
    if os.path.exists(cf):
        for kk, cv in json.load(open(cf)).items():
            if cv.get('status') not in ('tied', 'n/a'):
                key = f'[container] {kk}'; prev = old.get('items', {}).get(key, {})
                items[key] = dict(source='container', kind='derivation', closes=f"derive {cv['derived_string']} into {cv['window']} ({cv['status']})", goalpost=None, status='open', note=prev.get('note', ''), prepared=[])
    # gaps that vanished since last time are closed by the wheel itself
    for key, prev in old.get('items', {}).items():
        if key not in items and prev.get('status') != 'closed': items[key] = dict(prev, status='closed', note=(prev.get('note', '') + ' | closed by the wheel ' + time.strftime('%Y-%m-%d %H:%M')).strip(' |'))
        elif key not in items: items[key] = prev
    # prepared cups of closed goalposts become live items (the gaps that closing them opened)
    for key, v in list(items.items()):
        gp = v.get('goalpost') or (old.get('items', {}).get(key, {}).get('goalpost'))
        if v.get('status') == 'closed' and gp in PREPARED:
            for cup in PREPARED[gp]:
                ck = f'[{gp} opened] {cup}'
                if ck not in items: items[ck] = dict(source='prepared cup', kind='derivation', closes=cup, goalpost=None, status=old.get('items', {}).get(ck, {}).get('status', 'open'), note=f'opened when {gp} closed', prepared=[])
    m = dict(candidate=cand, t=time.strftime('%Y-%m-%d %H:%M'), items=items); json.dump(m, open(fn, 'w'), indent=1); return m
def set_status(cand, key_or_id, status, note=''):
    fn = os.path.join(HERE, f'gapmap_{cand}.json'); m = json.load(open(fn))
    for k, v in m['items'].items():
        if k == key_or_id or v.get('goalpost') == key_or_id: v['status'] = status; v['note'] = note
    json.dump(m, open(fn, 'w'), indent=1)
if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror'
    if len(sys.argv) > 3 and sys.argv[2] == 'set': set_status(cand, sys.argv[3], sys.argv[4], ' '.join(sys.argv[5:]));
    m = build(cand); from collections import Counter
    st = Counter(v['status'] for v in m['items'].values()); prep = sum(len(v['prepared']) for v in m['items'].values() if v['status'] != 'closed')
    print(f"GAP MAP {cand}: {dict(st)}   prepared cups waiting behind open goalposts: {prep}")
