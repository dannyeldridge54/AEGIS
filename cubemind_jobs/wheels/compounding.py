"""C171 (PREREG_C171_TWO_ENDED_COMPOUNDING): one compounding law, two ends. Reads the q containers from the lungs, scores rules R1/R2, predicts the dark side if a rule passes."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
RULES = dict(R1=dict(up=1.0, down=1.0, lepton=1.0), R2=dict(up=2/3, down=1/3, lepton=1.0))
def run(cand='quiver_onehost'):
    c = {k: v for L in json.load(open(os.path.join(HERE, 'cloud_runs', f'C166_lungs_{cand}.json')))['layers'].values() for k, v in L['containers'].items()}
    W = {s: tuple(c[f'knob_q_{s}']['window']) for s in ('up', 'down', 'lepton')}; mid = {s: sum(w)/2 for s, w in W.items()}; half = {s: (w[1] - w[0])/2 for s, w in W.items()}
    out = dict(candidate=cand, windows=W, rules={})
    for name, w in RULES.items():
        # best scale: least squares of predicted q = A w_s against the window centres, weighted by window half-widths
        A = sum(mid[s]*w[s]/half[s]**2 for s in W)/sum(w[s]**2/half[s]**2 for s in W); pred = {s: A*w[s] for s in W}
        inside = all(W[s][0] <= pred[s] <= W[s][1] for s in W); near = all(abs(pred[s] - mid[s]) <= 2*half[s] for s in W)
        out['rules'][name] = dict(scale=A, predicted=pred, verdict='PASS' if inside else ('EDGE' if near else 'FAIL'),
                                  misses={s: round((pred[s] - mid[s])/half[s], 1) for s in W})
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'C171_compounding_{cand}.json'), 'w'), indent=1); return out
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_onehost', 'quiver_mirror']):
        r = run(c); print(c, 'containers q:', {s: tuple(round(x, 3) for x in w) for s, w in r['windows'].items()})
        for n, v in r['rules'].items(): print(f"  {n}: {v['verdict']}  predicted {dict((s, round(x, 3)) for s, x in v['predicted'].items())}  misses in half-widths {v['misses']}")
