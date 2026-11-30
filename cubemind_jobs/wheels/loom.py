"""The Loom — the whole wheel set run as one weaving machine (Danny, 30 Nov: 'the best embroidery / upholstery machine that can do it all').

  WARP   threads run the full length: the shared quantities every layer must agree on (Vol, M_s, chi, W0, m32, H_inf, M_PS, g_s, r, tau_B ...).
         loom.py warp lists which units read / write each thread (the strings between wheels).
  WEFT   passes cross the warp: each LAYER of dimensions is a module that measures the same warp threads from its own side:
         10D/string (scale, g_s) -> 6D geometry (the fold: room, tadpole, curves, fluxes) -> 4D particles (families, Higgs, SUSY) ->
         time (inflation -> reheating -> BBN -> CMB -> late universe) -> sky/lab data.
  HEDDLES   lift which layers are active on a pass (config layers).
  SHUTTLE   runs out -> centre -> back (wheel.py cycle), flipping at the centre.
  BEATER    packs each pass tight: the multi-anchor fix at ONE point (gps.py).
  TENSION   rollers read how tight every warp thread is (wheel.py breathe: coherence + resonance radii).
  HOOP      embroidery on one goalpost: seeds at corners / ends / centre on just that goalpost's dials (wheel.py seeds).
  JACQUARD  the pattern card that drives it all: goalposts.json + wheel_config.json.
  UPHOLSTERY the finished stretch: the full board for the candidate with every light, saved as the fabric report.

  python loom.py weave <candidate>   runs the whole program in order and writes cloud_runs/LOOM_<candidate>.json
  python loom.py warp                prints the warp: each shared thread and the units on it
"""
import json, os, sys, io, contextlib, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wheel as WH

def warp():
    g = WH._board(); B = g['B']; thr = {}
    for n in B.order:
        ins, outs = B._io(n)
        for i in ins: thr.setdefault(i, {'read': [], 'write': []})['read'].append(n.split()[0])
        for o in outs: thr.setdefault(o, {'read': [], 'write': []})['write'].append(n.split()[0])
    shared = {k: v for k, v in thr.items() if len(set(v['read'])) >= 3}
    for k, v in sorted(shared.items(), key=lambda kv: -len(set(kv[1]['read']))):
        print(f"  {k:22s} read by {len(set(v['read'])):2d}: {' '.join(sorted(set(v['read'])))[:110]}" + (f"   written by {', '.join(sorted(set(v['write'])))}" if v['write'] else ''))
    return shared

def weave(cand):
    rep = dict(candidate=cand, t=time.strftime('%Y-%m-%d %H:%M'))
    def cap(fn, *a):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): r = fn(*a)
        return r, buf.getvalue()
    print('1/6 jacquard: goalposts'); r, txt = cap(WH.goalposts, cand); rep['goalposts'] = txt
    print('2/6 heddles: layers'); r, txt = cap(WH.layers, cand); rep['layers'] = txt
    print('3/6 shuttle: cycle out -> centre flip -> back'); r, txt = cap(WH.cycle, cand); rep['cycle'] = txt
    print('4/6 tension: breathe'); r, txt = cap(WH.breathe, cand); rep['breathe'] = txt
    print('5/6 hoop: seeds on the open goalposts'); r, txt = cap(WH.seeds, cand); rep['seeds'] = txt
    print('6/6 upholstery: full board'); r, txt = cap(WH.board, cand); rep['board'] = txt
    json.dump(rep, open(os.path.join(HERE, 'cloud_runs', f'LOOM_{cand}.json'), 'w'), indent=1)
    for k in ('goalposts', 'board'): print(rep[k][:1500])
    return rep

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'warp'
    if cmd == 'warp': warp()
    elif cmd == 'weave': weave(sys.argv[2] if len(sys.argv) > 2 else None)
