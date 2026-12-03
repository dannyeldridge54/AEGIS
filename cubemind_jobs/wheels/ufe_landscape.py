"""C429 landscape report (pattern plan A1/A5/A6/A7): a fast reach over vacua x dark scale x tier, then separability, co-flip blocks, cliffs and flat axes."""
import os, sys, json, math, collections, itertools
import numpy as np
os.environ.setdefault('WHEEL_NORECORD', '1')
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
def d_LANDSCAPE(ctx, rs=(1.0, 10.0, 100.0, 1000.0, 3000.0), tier='NATURAL', return_rows=False):
    import ufe_engine as UE, field as FD, ufe_derive_dk as K, ufe_steer as ST, ufe_tiers as TI
    vacs = ST.grab_vacua(); _, _, content = K.reach_grab(); conts = [content[(3, 4.0)], content[(2, 1.0)]]
    base = {k: v for k, v in TI.TIERS[tier].items() if k not in ('W0', 'g_s', 'W0_from', 'vD_ratio', 'dD_p_set', 'xi_D')}
    cwd = os.getcwd(); os.chdir(UE.ROOT); rows = []
    try:
        for v in vacs:
            for c in conts:
                for r in rs:
                    t = K.ties(v, c, r)
                    if not t: continue
                    L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(base, W0=v['W0'], g_s=v['g_s'], W0_from='flux', vD_ratio=r, dD_p_set=t['dD_p'], xi_D=t['xi_D']))['L']
                    rows.append(dict(vk=(round(v['W0'], 6), round(v['g_s'], 6)), g_s=v['g_s'], N=v['N'], Vol=t['Vol'], dk=(c['n_c'], c['n_f'], r), outs=frozenset(k for k, x in L.items() if x == 'OUT')))
    finally: os.chdir(cwd)
    if return_rows: return rows
    O = np.array([len(x['outs']) for x in rows], float)
    vm = collections.defaultdict(list); dm = collections.defaultdict(list)
    for x, o in zip(rows, O): vm[x['vk']].append(o); dm[x['dk']].append(o)
    pred = np.array([np.mean(vm[x['vk']]) + np.mean(dm[x['dk']]) - O.mean() for x in rows]); resid = float(np.sqrt(np.mean((O - pred) ** 2)))
    lights = sorted(set().union(*[x['outs'] for x in rows]))
    side = {}
    for Lt in lights:
        gv = collections.defaultdict(set); gd = collections.defaultdict(set)
        for x in rows: gv[x['dk']].add(Lt in x['outs']); gd[x['vk']].add(Lt in x['outs'])
        a = any(len(s) > 1 for s in gv.values()); b = any(len(s) > 1 for s in gd.values())
        side[Lt] = 'both' if a and b else ('vacuum' if a else ('dark' if b else 'fixed'))
    vec = {Lt: tuple(Lt in x['outs'] for x in rows) for Lt in lights}; blocks = collections.defaultdict(list)
    for Lt, vv in vec.items(): blocks[vv].append(Lt)
    blocks = [sorted(b) for b in blocks.values() if len(b) > 1]
    byvol = sorted(((x['Vol'], len(x['outs'])) for x in rows)); cliffs = []
    vs = sorted({round(x['Vol']) for x in rows}); best_by_vol = {V: min(len(x['outs']) for x in rows if round(x['Vol']) == V) for V in vs}
    for a, b in zip(vs, vs[1:]):
        if abs(best_by_vol[b] - best_by_vol[a]) >= 3: cliffs.append(dict(between_Vol=(a, b), OUT=(best_by_vol[a], best_by_vol[b])))
    flat = {'dark content': float(np.std([np.mean(v) for k, v in dm.items()])), 'vacuum': float(np.std([np.mean(v) for v in vm.values()]))}
    best = min(rows, key=lambda x: len(x['outs']))
    return dict(status='ESTIMATE', values=dict(points=len(rows), vacua=len(vm), separability_residual=resid, light_side=side, coflip_blocks=blocks, volume_cliffs=cliffs,
                axis_spread=flat, best=dict(OUT=len(best['outs']), g_s=best['g_s'], N=best['N'], dark=best['dk'], outs=sorted(best['outs']))),
                note=f'{len(rows)} points ({len(vm)} vacua x dark scale, tier {tier}): separability residual {resid:.2f} (0 = sides do not touch); light sides '
                     + str(dict(collections.Counter(side.values()))) + f'; {len(blocks)} co-flip blocks; {len(cliffs)} volume cliffs; best {len(best["outs"])} OUT at g_s {best["g_s"]:.4f}')
STAGES = [('LANDSCAPE', 'landscape report: separability, co-flip blocks, cliffs (fast reach)', d_LANDSCAPE)]
if __name__ == '__main__':
    r = d_LANDSCAPE({}); print('LANDSCAPE', r['note']); print('blocks:', r['values']['coflip_blocks'][:6]); print('cliffs:', r['values']['volume_cliffs'][:6]); print('best:', r['values']['best'])
