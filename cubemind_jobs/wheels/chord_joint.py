"""Joint chord scan: at each (W0, g_s, p) every dial re-fits (flavour powers exactly at that volume, then one joint fit-all round over every knob
the remaining walls point to), then every light is scored. Pass 1 coarse; later passes narrow around the best points."""
import sys, json, time, math, itertools, os
os.environ['WHEEL_NORECORD'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
SP = '/tmp/claude-0/-home-claude/9a136476-2aef-52b8-a03c-c23a98d3f716/scratchpad'
def work(args):
    c, W0, gs, p = args
    os.environ['LB_TRACK'] = f'_ch{os.getpid()}'
    import lungs as LG, gaptable as GT, field as F, fermion as FE
    st = dict(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', ) + f'/C191_fitall_{c}.json'))['state'], W0=W0, g_s=gs, p=p)
    try:
        over, _ = LG.setting(st); Vol = F.wire(c, over=over)[1]['Vol']; a, _w = FE.anchors(); lv = math.log(Vol)
        st.update(knob_q_up=-math.log(a['u_t'])/lv, knob_q_down=-math.log(a['d_b'])/lv, knob_q_lepton=-math.log(a['e_tau'])/lv)   # exact at this volume (knob mode)
        s, L = LG.score(c, st); B = LG.boxes(c)
        Lg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', ) + f'/C166_lungs_{c}.json')); cont = {k: v for L_ in Lg['layers'].values() for k, v in L_['containers'].items()}
        walls = [k for k, x in L.items() if x != 'IN']; knobs = sorted({kn for w in walls for kn in GT.kind_of(w)[1] if kn in B and kn not in ('W0', 'g_s', 'p') and kn not in LG.frozen(c)})
        if knobs:
            res, _, cen = LG.breathe_layer(c, 'chord', knobs, {k: v for k, v in st.items() if k not in knobs}, {k: cont[k] for k in knobs if k in cont}, max_beats=6)
            s2, L2 = LG.score(c, dict(st, **cen))
            if s2 < s: st.update(cen); s, L = s2, L2
        ni = {k: v for k, v in L.items() if v != 'IN'}
        return dict(W0=W0, g_s=gs, p=p, Vol=Vol, score=s, n_not_in=len(ni), n_out=sum(v == 'OUT' for v in ni.values()), not_in=ni, state=st)
    except Exception as e:
        return dict(W0=W0, g_s=gs, p=p, score=10**6, n_not_in=99, n_out=99, not_in={'CRASH': type(e).__name__ + ': ' + str(e)[:80]}, state={})
if __name__ == '__main__':
    from multiprocessing import get_context
    c = sys.argv[1]; tag = sys.argv[2]; W0s = json.loads(sys.argv[3]); gss = json.loads(sys.argv[4]); ps = json.loads(sys.argv[5])
    t = time.time(); pts = [(c, float(a), float(b), float(d)) for a, b, d in itertools.product(W0s, gss, ps)]
    with get_context('spawn').Pool(2) as P: rows = P.map(work, pts, chunksize=1)
    json.dump(rows, open(f'{SP}/chord2_{c}_{tag}.json', 'w'), default=float); rows.sort(key=lambda r: r['score'])
    print('# %s: %d points in %.0fs; zero-OUT points %d' % (tag, len(rows), time.time() - t, sum(r['n_out'] == 0 for r in rows)))
    for r in rows[:10]: print('   W0 %5.2f g_s %.4f p %.3f Vol %.3g  score %4d  not IN %2d OUT %d  %s' % (r['W0'], r['g_s'], r['p'], r.get('Vol', 0), r['score'], r['n_not_in'], r['n_out'], sorted(r['not_in'])))
