"""C170 NEEDS: what the engine says it still needs, read from its own outputs (gates, containers, gap map, lungs, teething) - written every turn.
python needs.py [cand ...] -> cloud_runs/NEEDS_<cand>.md"""
import json, os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
def J(p):
    p = os.path.join(HERE, p); return json.load(open(p)) if os.path.exists(p) else {}
def run(cand):
    G = J(f'gates_{cand}.json'); C = J(f'cloud_runs/CONTAINERS_{cand}.json'); M = J(f'gapmap_{cand}.json').get('items', {}); Lg = J(f'cloud_runs/C166_lungs_{cand}.json'); T = J('cloud_runs/TEETH.json').get(cand, {})
    out = [f'# What the engine says it needs — `{cand}`', '']
    slit = collections.Counter(s for v in G.values() for s in v['open_slits'])
    der = collections.Counter(x for v in G.values() if '4 derived' in v['open_slits'] for cup in v['cups'] if cup.startswith('derive') for x in eval(cup[7:]))
    out += [f"## Gates: {sum(v['gate'] == 'CLOSED' for v in G.values())}/{len(G)} closed", f"- open slits by check: {dict(slit)}",
            f"- inputs still to DERIVE (lenses waiting on each): {dict(der.most_common())}",
            f"- lenses not IN (the physics walls): {sorted(k for k, v in G.items() if v['light'] != 'IN')}", '']
    st = collections.Counter(v['status'] for v in C.values())
    out += [f"## Containers (fit windows a derivation must land in): {dict(st)}",
            *[f"- {k}: window {tuple(float('%.4g' % x) for x in v['window']) if v.get('window') else None} -> derive {v['derived_string']} ({v['goalpost']})" for k, v in C.items() if v['status'] == 'open'],
            *[f"- {k}: EMPTY - no value works; a different mechanism is needed ({v['goalpost']})" for k, v in C.items() if v['status'] == 'empty'], '']
    if Lg:
        cont = {k: v for L_ in Lg.get('layers', {}).values() for k, v in L_['containers'].items()}
        out += ['## Breath', f"- not solid both ways (two homes or leaning): {[k for k, v in cont.items() if not v.get('solid', True)]}",
                f"- couplings between rings (joint breath): {[x['container'] for x in Lg.get('joint', {}).get('cross_ring', [])]}",
                f"- containers pressed against their box edge (box may be too small): {[k for k, v in cont.items() if v.get('region') and v['region']['n_cells'] and (v['window'][0] <= LGB(k)[0] or v['window'][1] >= LGB(k)[1])]}", '']
    st2 = collections.Counter(v.get('status') for v in M.values())
    out += [f"## Gap map: {dict(st2)}", f"## Teething: {'all PASS' if T and all(v['PASS'] for v in T.values()) else {k: v['detail'] for k, v in T.items() if not v['PASS']}}"]
    open(os.path.join(HERE, 'cloud_runs', f'NEEDS_{cand}.md'), 'w').write('\n'.join(out)); return out
def LGB(k):
    sys.path.insert(0, HERE); import wheel as WH; B = dict(WH.CFG['knob_boxes']); return B.get(k, (-1e300, 1e300))
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_onehost', 'quiver_mirror']): print('\n'.join(run(c))); print()
