"""C169 duplicate-physics check: for every knob K and every dial/knob D, turn K on at its container centre and pulse D (x3, /3 or +-quarter box);
if D moves nothing while K is on but moves something while K is off, D is SUPERSEDED by K (the same physics twice - only one may breathe jointly).
python dupes.py [cand] -> cloud_runs/DUPES_<cand>.json"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lungs as LG, scanner as S
def pulses(k, c, B):
    lin = LG.is_lin(k, B); return [c + (B[1] - B[0])/4, c - (B[1] - B[0])/4] if lin else [c*3, c/3]
def run(cand):
    lg = {}
    for L_ in json.load(open(os.path.join(HERE, 'cloud_runs', f'C166_lungs_{cand}.json')))['layers'].values(): lg.update(L_['containers'])
    B = LG.boxes(cand); cen = {k: v['centre'] for k, v in lg.items() if v.get('centre') is not None}
    import wheel as WH, compass_field as CF
    M = WH.CFG['candidates'][cand]['field']['master']; cen.update({k: M[k] for k in CF.BOX if M.get(k) is not None and k not in cen})   # every master dial too
    if 'dark_proton' not in cen: cen['dark_proton'] = 1e4
    knobs = [k for k in cen if k.startswith('knob_')] + ['dark_proton']; others = [k for k in cen]; found = []
    def moves(base, k):
        s0, L0 = LG.score(cand, base); out = set()
        for x in pulses(k, cen[k], B[k]):
            x = min(max(x, B[k][0]), B[k][1]); s, L = LG.score(cand, {**base, k: x}); out |= {kk for kk in set(L) | set(L0) if L.get(kk) != L0.get(kk)}
        return out
    BG = {'knob_zGM': cen.get('knob_zGM', 7.0)}   # C199: the volume-modulus axion radiation (z = 1 when off) saturates U48 and hides every N_eff move - hold z at its fit
    for D in others:
        if D in BG: continue
        off = moves(dict(BG), D)
        if not off: continue
        for K in knobs:
            if K == D: continue
            on = moves({**BG, K: cen[K]}, D)
            if not on: found.append(dict(superseded=D, by=K, moves_when_off=sorted(off)[:4]))
    control = any(f['superseded'] == 'xi_D' and f['by'] == 'knob_branch' for f in found)   # positive control: the known pair must be found
    json.dump(dict(found=found, control_PASS=control), open(os.path.join(HERE, 'cloud_runs', f'DUPES_{cand}.json'), 'w'), indent=1); return found, control
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_onehost', 'quiver_mirror']): f, ok = run(c); print(c, 'control', 'PASS' if ok else 'FAIL', [(x['superseded'], x['by']) for x in f])
