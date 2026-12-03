"""C450 CLOSURE (PREREG_C450_CLOSURE): every lead-failing light gets one labelled closure route; composed on one board.
Routes in order: MOVE, SLOT, PATCH, then MECHANISM, DATA-TENSION, NEW-PHYSICS. Engine: `python wheel.py closure`. Nothing here is derived."""
import os, sys, json, math, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL, foldall as FA, patchfold as PF, nodeslot as NS
OUT = os.path.join(HERE, 'cloud_runs/C450_closure.json')
ACCEPTED_PATCHES = ['patches/patch_dark.py']

def board(state, patch):
    """requirement-state moves (dial / producer overrides) + unit patches, one spin"""
    c = FL.ctx(*FL.LEAD); B = c['B']; saved = PF.apply(c, patch) if patch else {}
    try: L, _ = FA.spin_state(state)
    finally: PF.restore(c, saved)
    return L

def merge_patches(*ps):
    out = {}
    for p in ps:
        for u, w in p.items():
            out[u] = (lambda w1, w2: (lambda fn: w2(w1(fn))))(out[u], w) if u in out else w
    return out

def load_json(p, key=None):
    fn = os.path.join(HERE, p)
    if not os.path.exists(fn): return None
    d = json.load(open(fn)); return d.get(key) if key else d

def run():
    t0 = time.time(); c = FL.ctx(*FL.LEAD); lead_bad = sorted(FA.bad(c['L'])); IN0 = {k for k, v in c['L'].items() if v == 'IN'}
    state = load_json('cloud_runs/C440_pairpress.json', 'state') or {}
    slots = load_json('cloud_runs/C449_nodeslot.json') or {}; kept = set(slots.get('joint_kept', []))
    slot_list = [r for k, r in (slots.get('slots') or {}).items() if k in kept and r.get('status') == 'NODE-SLOT-FIX']
    patches = {os.path.basename(p): PF.load(os.path.join(HERE, p)) for p in ACCEPTED_PATCHES if os.path.exists(os.path.join(HERE, p))}
    # stepwise: moves only, + patches, + slots (to attribute routes)
    L_mv = board(state, {}); P_all = merge_patches(*[m.PATCH for m in patches.values()]) if patches else {}
    L_pt = board(state, P_all); S_all = NS.combine(slot_list) if slot_list else {}
    comp = merge_patches(P_all, S_all) if S_all else P_all; L_all = board(state, comp)
    log = []
    while L_all and (IN0 & FA.bad(L_all)) and slot_list:   # fold back: drop slots that break lead-IN lights
        worst = max(slot_list, key=lambda s: len(PF.score(NS.slot_patch(s['unit'], s['input'], s['factor']), {s['unit']}).get('broke') or []))
        log.append(dict(dropped_slot=worst['light'], broke=sorted(IN0 & FA.bad(L_all)))); slot_list.remove(worst)
        S_all = NS.combine(slot_list) if slot_list else {}; comp = merge_patches(P_all, S_all) if S_all else P_all; L_all = board(state, comp)
    FLR = load_json('cloud_runs/C437_foldloop.json', 'lights') or {}; EFT = (load_json('cloud_runs/C441_eft.json', 'UFE') or {}).get('lights', {})
    ING = load_json('cloud_runs/C442_simplifold.json', 'read_ingredients') or []
    ing_of = {l: i + 1 for i, g in enumerate(ING) for l in g['lights']}
    rows = {}
    for k in lead_bad:
        if L_mv.get(k) == 'IN': route, lab = 'MOVE', 'REQUIREMENT'
        elif L_pt.get(k) == 'IN' and L_mv.get(k) != 'IN': route, lab = 'PATCH', 'CONDITIONAL-WITH-KNOB'
        elif L_all.get(k) == 'IN': route, lab = 'SLOT', 'KNOB (factor in the node formula, until derived)'
        elif FLR.get(k, {}).get('status') == 'MECHANISM-SWITCH': route, lab = 'MECHANISM', 'switch to derive'
        elif (EFT.get(k) or {}).get('cls') == 'TENSION': route, lab = 'DATA-TENSION', f"{(EFT[k].get('sigma') or 0):.1f} sigma, no move touches it"
        else: route, lab = 'NEW-PHYSICS', f"ingredient #{ing_of.get(k, '?')} (C442)"
        rows[k] = dict(route=route, label=lab, final=L_all.get(k))
    from collections import Counter
    R = dict(lead_bad=len(lead_bad), closed_on_board=sorted(k for k in lead_bad if L_all.get(k) == 'IN'), still_failing=sorted(FA.bad(L_all) & set(lead_bad)),
             broke_lead_IN=sorted(IN0 & FA.bad(L_all)), routes=dict(Counter(r['route'] for r in rows.values())), ledger=rows, state=state,
             patches=list(patches), slots=[dict(light=s['light'], input=s['input'], factor=s['factor']) for s in slot_list], foldback=log, seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='CLOSURE.md'):
    R = R or json.load(open(OUT))
    L = ["# Closure ledger (C450): every gap with one labelled route\n", f"Lead failing {R['lead_bad']} -> closed on the composed board {len(R['closed_on_board'])}; still failing {len(R['still_failing'])}; lead-IN lights broken {R['broke_lead_IN'] or 'none'}.",
         f"Routes: {R['routes']}. Moves {len(R['state'])}, patches {R['patches']}, slots {len(R['slots'])}. Nothing here is derived: MOVE/SLOT are requirements, PATCH carries its knob.\n",
         "| light | route | label | on the composed board |", "|---|---|---|---|"]
    order = {'MOVE': 0, 'PATCH': 1, 'SLOT': 2, 'MECHANISM': 3, 'DATA-TENSION': 4, 'NEW-PHYSICS': 5}
    for k, r in sorted(R['ledger'].items(), key=lambda kv: (order[kv[1]['route']], kv[0])): L.append(f"| {k} | {r['route']} | {r['label']} | {r['final']} |")
    L.append("\n## Requirement-state moves\n" + '\n'.join(f"- {k} = {v:.4g}" for k, v in R['state'].items()))
    L.append("\n## Node slots kept\n" + ('\n'.join(f"- {s['light']}: {s['input']} x{s['factor']:.3g}" for s in R['slots']) or '- none'))
    L.append(f"\nFold-back: {R['foldback'] or 'clean'}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    R = run(); print(report(R))
