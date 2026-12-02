"""Wheel infrastructure: build and cache fold rings (one per fold / O7 / phase) so the fold board can spin them.
   python build_rings.py phases <hash:O7> [...]   -> every distinct phase (fine regular star triangulation) of each fold
   python build_rings.py index <part> <NP>         -> phase 0 of every quasi-smooth O7 flip in cy_index_v2 with orbifold clusters (local cycles)"""
import json, os, sys, pickle, signal, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CR = os.path.join(HERE, 'cloud_runs'); sys.path.insert(0, HERE); os.chdir(CR)
from fold_wheel import FoldWheel
exec(open('c67_inputs.py').read().split("if __name__")[0])
IDX = json.load(open('c90_index.json'))
H21M_RECORD = {'a723d5aa1c7b:x2': 42}   # C392: exact parity count 36 poly (c67's numeric 35 was off by one) + 6 twisted (C387); Lefschetz chi_fix 96 (sieve.toric) agrees
class TO(Exception): pass
def _h(a, b): raise TO()
signal.signal(signal.SIGALRM, _h)
os.makedirs('ring_cache', exist_ok=True)
def build(h, O7, phase=0, jac=False, h21m=None):
    e = IDX[h]; inp = inputs(e['weights'], e['d'], int(O7[1:]), jac=jac)
    if not inp['nontoric_check']: return None, 'nontoric mismatch'
    pair = {r: (tuple((2*i, 2*i + 1) for i in range(kk//2)) if inp['pairing'][r] == 'swap' else ()) for r, kk in inp['clusters'].items()}
    hm = (H21M_RECORD.get(f'{h}:{O7}') or inp.get('h21_minus')) if h21m is None else h21m
    W = FoldWheel(inp['coords'], o7_ray=inp['o7_ray'], clusters=inp['clusters'], pair=pair, h11_minus=inp['h11_minus'], h21_minus=hm, phase=phase)
    g = W.guardrails()
    if g['light_guardrails'] != 0.0: return None, 'guardrails'
    room = W.room()['room']; st = {k: v for k, v in W.__dict__.items() if k != 'cy'}
    tag = f'{h}_{O7}' + (f'_p{phase}' if phase else '')
    pickle.dump(dict(state=st, hash=h, O7=O7 + (f'p{phase}' if phase else ''), room=room, clusters=inp['clusters'], pairing=inp['pairing'], phase=phase), open(f'ring_cache/{tag}.pkl', 'wb'))
    return W, 'ok'
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'phases':
        for key in sys.argv[2:]:
            h, O7 = key.split(':'); base = pickle.load(open(f'ring_cache/{h}_{O7}.pkl', 'rb')); h21m = base['state']['bulk']/0.39 - 1
            for p in range(1, 12):
                signal.alarm(600)
                try: W, why = build(h, O7, p, h21m=h21m); print(key, 'phase', p, why, 'of', getattr(W, 'n_phases', '?'), flush=True)
                except ValueError as ex: print(key, 'phase', p, 'none:', ex, flush=True); break
                except TO: print(key, 'phase', p, 'timeout', flush=True)
                except Exception as ex: print(key, 'phase', p, 'error', repr(ex)[:80], flush=True)
                signal.alarm(0)
    elif mode == 'new':   # the generated folds (C90) that passed the triangle screen
        import glob
        keys = sorted({f"{r['hash']}:{r['O7']}" for f in glob.glob('C90tri_[01].json') for r in json.load(open(f)) if r.get('stop') == 'PASS'})
        for key in keys:
            h, O7 = key.split(':')
            if os.path.exists(f'ring_cache/{h}_{O7}.pkl'): continue
            signal.alarm(900)
            try: W, why = build(h, O7, 0, jac=True); print(key, why, flush=True)
            except Exception as ex: print(key, 'error', repr(ex)[:80], flush=True)
            signal.alarm(0)
    elif mode == 'index':
        part, NP = int(sys.argv[2]), int(sys.argv[3]); G = {}; exec(open('c14_orientifold.py').read().split("out = {'validation'")[0], G)
        import itertools
        todo = sorted([h for h, e in IDX.items() if not h.startswith('w') and e.get('hodge') and e['hodge'][0] <= 45], key=lambda h: IDX[h]['hodge'][0])[part::NP]
        for h in todo:
            e = IDX[h]; w, d = e['weights'], e['d']
            mons = [m for m in itertools.product(*[range(d//wi + 1) for wi in w]) if sum(a*b for a, b in zip(m, w)) == d]
            for k in [k for k in range(5) if G['quasi_smooth']([m for m in mons if m[k] % 2 == 0])[0]]:
                if os.path.exists(f'ring_cache/{h}_x{k}.pkl'): continue
                signal.alarm(900)
                try: W, why = build(h, f'x{k}', 0, jac=True); print(h, f'x{k}', why, flush=True)
                except TO: print(h, f'x{k}', 'timeout', flush=True)
                except Exception as ex: print(h, f'x{k}', 'error', repr(ex)[:80], flush=True)
                signal.alarm(0)
