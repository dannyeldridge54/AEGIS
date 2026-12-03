"""C445 CUBEFOLD (PREREG_C445_CUBEFOLD): the 9-cell cube. Split the failing set (epoch x sector), split big cells again by unit,
fold each cell (single + pair presses to null), then fold back in (merge, resolve cross-cell conflicts, joint press).
Engine: `python wheel.py cubefold` (last stage of `foldall full`). Requirement state only; never a derivation."""
import os, sys, json, math, time, re, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL, foldall as FA, pairpress as PP
OUT = os.path.join(HERE, 'cloud_runs/C445_cubefold.json')
EPOCHS = ('HIGH', 'MID', 'LOW'); SECTORS = ('VISIBLE', 'DARK', 'VACUUM')
DARK_RX = re.compile(r'^(dD_|xi_D|LamD|eps_D|kappa_D|dark_|theta2_D|lamHD|knob_etaD|knob_mgD)')
VIS_SET = {'m_t', 'm_h', 'alpha_s_in', 'alphaEM_inv_MZ', 'tanb_in', 'fermion_model', 'sin2w_pred', 'a23_split', 'hyperD7_dev', 'lepton_circulant'}
VIS_RX = re.compile(r'^(mu_|knob_eps|knob_q|knob_ckm|knob_pmns)')

def epoch(unit):
    if FL.DOMAIN is not None:
        E = FL.DOMAIN.EPOCHS.get(unit)
        return 'MID' if E is None else ('HIGH' if E >= 1e9 else ('LOW' if E <= 1e-3 else 'MID'))
    E = json.load(open(os.path.join(HERE, 'wheel_config.json'))).get('epoch_T_GeV', {}).get(unit)
    if E is None: return 'MID'
    return 'HIGH' if E >= 1e9 else ('LOW' if E <= 1e-3 else 'MID')

def sector(c, unit):
    if FL.DOMAIN is not None and unit in FL.DOMAIN.SECTORS: return FL.DOMAIN.SECTORS[unit]
    n = c['units'].get(unit); ins = c['B']._io(n)[0] if n else []
    if any(DARK_RX.match(i) for i in ins): return 'DARK'
    if any(i in VIS_SET or VIS_RX.match(i) for i in ins): return 'VISIBLE'
    return 'VACUUM'

def cube(c, lights):
    C = {(e, s): [] for e in EPOCHS for s in SECTORS}
    for k in sorted(lights):
        u = k.split(':')[0]; C[(epoch(u), sector(c, u))].append(k)
    return C

def split(cell):
    units = sorted({k.split(':')[0] for k in cell}, key=lambda u: (len(u), u))
    if len(units) <= 9: groups = [[k for k in cell if k.split(':')[0] == u] for u in units]
    else:
        per = math.ceil(len(units)/9); groups = [[k for k in cell if k.split(':')[0] in units[i:i + per]] for i in range(0, len(units), per)]
    return [g for g in groups if g]

def cell_fold(focus, cycles=4):
    focus = set(focus); state = {}; IN0 = {k for k, v in FL.ctx(*FL.LEAD)['L'].items() if v == 'IN'}; log = []
    for cyc in range(cycles):
        moved = False
        L, V = FA.spin_state(state); Lf = {k: L[k] for k in focus}
        for kind, cands in (('single', FA.candidates(state, Lf, V)), ('pair', PP.pair_moves(state, Lf, V))):
            scored = []
            for m in cands:
                ov = {m['input']: m['value']} if kind == 'single' else m['inputs']
                Lt, _ = FA.spin_state(dict(state, **ov))
                if Lt is None: continue
                scored.append((len(FA.bad(Lt) & focus), len(FA.bad(Lt)), ov))
            scored.sort(key=lambda t: (t[0], t[1]))
            for cb, tb, ov in scored:
                Lc, _ = FA.spin_state(state); Lt, _ = FA.spin_state(dict(state, **ov))
                if Lt is None: continue
                if len(FA.bad(Lt) & focus) < len(FA.bad(Lc) & focus) and not (IN0 & (FA.bad(Lt) - FA.bad(Lc))):
                    state = dict(state, **ov); moved = True; log.append(dict(kind=kind, move=ov, cell_bad=len(FA.bad(Lt) & focus)))
        if not moved: break
    L, _ = FA.spin_state(state)
    return dict(state=state, log=log, cell_bad_after=sorted(FA.bad(L) & focus), board_bad_after=len(FA.bad(L)))

def merge(states):
    merged, conflicts = {}, {}
    for st in states:
        for k, v in st.items():
            if k in merged and abs(merged[k] - v) > 1e-12*max(1, abs(v)): conflicts.setdefault(k, {merged[k]}).add(v)
            else: merged[k] = v
    for k, vals in conflicts.items():
        best = min(vals, key=lambda v: len(FA.bad(FA.spin_state(dict(merged, **{k: v}))[0] or {})) if FA.spin_state(dict(merged, **{k: v}))[0] else 999)
        merged[k] = best
    return merged, {k: sorted(v) for k, v in conflicts.items()}

def counts(C): return {f'{e}/{s}': len(C[(e, s)]) for e in EPOCHS for s in SECTORS}

def run():
    t0 = time.time(); c = FL.ctx(*FL.LEAD); lead_bad = sorted(FA.bad(c['L'])); C = cube(c, lead_bad)
    T = dict(T1=sorted(sum(C.values(), [])) == lead_bad)
    L2, _ = FA.spin_state(merge([{}, {}])[0]); T['T2'] = L2 == c['L']
    cells = {}
    for (e, s), lights in C.items():
        if not lights: continue
        key = f'{e}/{s}'; parts = split(lights) if len(lights) > 6 else [lights]
        sub = []
        for g in parts:
            r = cell_fold(g); r['lights'] = g; sub.append(r)
        cells[key] = dict(lights=lights, split=len(parts) > 1, parts=sub)
    states = [p['state'] for v in cells.values() for p in v['parts']]
    IN0 = {k for k, v in c['L'].items() if v == 'IN'}
    T['T3'] = all(not (IN0 & FA.bad(FA.spin_state(st)[0])) for st in states if st)
    merged, conf = merge(states); Lm, _ = FA.spin_state(merged); before_joint = sorted(FA.bad(Lm))
    joint, Lj, hist = PP.cycle(merged, cycles=4); resid = sorted(FA.bad(Lj))
    try: glob = json.load(open(PP.OUT))['final_bad']
    except Exception: glob = None
    R = dict(teeth=T, cube_before=counts(C), cells=cells, merged_state=merged, cross_cell_conflicts=conf, merged_bad=len(before_joint),
             joint_state=joint, residue=resid, cube_after=counts(cube(c, resid)), global_pairpress_bad=glob, final_bad=len(resid), lead_bad=len(lead_bad),
             seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def grid9(cnt):
    rows = ['| epoch \\ sector | ' + ' | '.join(SECTORS) + ' |', '|---|---|---|---|']
    for e in EPOCHS: rows.append(f'| {e} | ' + ' | '.join(str(cnt[f'{e}/{s}']) for s in SECTORS) + ' |')
    return rows

def report(R=None, md='CUBE_FOLD.md'):
    R = R or json.load(open(OUT))
    L = ["# Cube fold (C445): the failing set as a 9-cell cube, split, folded, folded back\n", f"Teeth {R['teeth']}; {R['seconds']} s. Requirement state only.\n",
         f"Lead failing {R['lead_bad']} -> merged cells {R['merged_bad']} -> after the joint fold-back {R['final_bad']} (global pair press: {R['global_pairpress_bad']}).\n", "## Cube before"] + grid9(R['cube_before']) + ["\n## Cube after"] + grid9(R['cube_after'])
    L.append("\n## Cells")
    for k, v in R['cells'].items():
        L.append(f"- **{k}** ({len(v['lights'])} lights{', split by unit into ' + str(len(v['parts'])) if v['split'] else ''}):")
        for p in v['parts']:
            L.append(f"  - {', '.join(p['lights'])}: moves {p['state'] or 'none'} -> still failing {p['cell_bad_after'] or 'none'}")
    L.append(f"\n## Cross-cell conflicts (same input, different values): {R['cross_cell_conflicts'] or 'none'}")
    L.append(f"\n## Joint state after fold-back\n" + '\n'.join(f"- {k}: {v:.4g}" for k, v in R['joint_state'].items()))
    L.append(f"\n## Residue ({len(R['residue'])}): {', '.join(R['residue'])}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    if sys.argv[1:] == ['report']: print(report())
    else: R = run(); print(R['teeth']); print(report(R))
