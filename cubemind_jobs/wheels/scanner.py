"""Scanner loom with catcher cups (Danny, 30 Nov): find every gap, catch what each unknown is tied to, and measure how far it can move.
  CUPS      found automatically, never listed by hand: every dial that is not measured or computed (master, assumption, inherited, target),
            every lens that is not IN, registry data no lens reads, strings no lens reads, lenses fed only by assumptions, lenses in no lane.
            Each cup is a small catcher wheel holding one unknown.
  SWEEP IN  left -> right through the scan lanes (strings/geometry -> inflation -> ... -> BBN/CMB/late): the field is built up lane by lane and the
            counts are read as it stabilises; the first lane that lights OUT is where the build breaks.
  SONAR     every cup pulses its unknown (x3 and /3, or a switch flip): the wave is recorded on every wheel (lights that flip, outputs that move > 1%).
            Those are the strings feeding the cup.
  SWEEP OUT right -> left, each cup breathes its unknown across +-3 decades (or both switch states). The reservoir is the band where the
            whole-field score stays at its best: what the data says the unknown must be, and which lens walls it in on each side.
  REACH     each cup reaches back along its strings to the geometry facts and threads that share its wheels: where a calculation would have to come from.
python scanner.py <candidate>  -> cloud_runs/SCAN_<candidate>.json"""
import json, os, sys, math, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH
SC = {'IN': 0, 'EDGE': 4, 'OUT': 16}
MASTER_STRINGS = ('r', 'W0', 'g_s', 'T_rh', 'p', 'theta_a', 'N_e', 'dD_p', 'vD_ratio', 'thread_amp', 'dark_mismatch', 'nu1_cubic_Ms', 'kappa_decay')
CONTINUOUS = {'dark_mismatch', 'kappa_decay', 'dD_nu', 'p', 'r'}   # C156: dials whose value 1.0 is a number, not a switch (pulse x3 and /3)
def spin(cand, over=None, force=None):
    g, d, der, src, where, F = FD.wire(cand, over=over)
    if force: d.update(force)
    L, o = WH._lights(g, d); na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
    return {k: v for k, v in L.items() if k not in na}, o, d, where, F, g
def dedupe(L):
    """C143: one datum, one vote - keep the worst light of each group in wheel_config 'dedupe'."""
    L = dict(L)
    for grp in WH.CFG.get('dedupe', {}).values():
        have = [k for k in grp if k in L]
        if len(have) > 1:
            worst = max(have, key=lambda k: SC[L[k]])
            for k in have:
                if k != worst: L.pop(k)
    for grp in WH.CFG.get('alternatives', {}).values():   # C203: alternative mechanisms for ONE observable - the best one stands for it (one vote)
        have = [k for k in grp if k in L]
        if len(have) > 1:
            best = min(have, key=lambda k: SC[L[k]])
            for k in have:
                if k != best: L.pop(k)
    return L
def score(L): L = dedupe(L); return sum(SC[v] for v in L.values()) + (10**6 if any(k.startswith('CRASH') for k in L) else 0)
def unit_io(g):
    io = {}
    for n in g['B'].order: io[n.split()[0]] = g['B']._io(n)
    return io
def cups(cand):
    L, o, d, where, F, g = spin(cand); io = unit_io(g); lanes = WH.CFG.get('scan_lanes', {})
    na_units = set()
    app = {k.split(':')[0] for k in L}
    reads = {}
    for u, (ins, outs) in io.items():
        for i in ins: reads.setdefault(i, set()).add(u)
    unknown = {k: r for k, r in where.items() if not k.startswith('master:') and r in ('master', 'assumption', 'inherited', 'target', 'knob') and reads.get(k, set()) & app}
    for k in WH.CFG.get('knob_boxes', {}): unknown[k] = 'knob'   # C161: every knob is a cup
    for k in F['master']:
        if k in MASTER_STRINGS and F['master'].get(k) is not None and k not in F.get('locked', {}): unknown[k] = WH.CFG.get('dial_roles', {}).get(k, {}).get('role', 'master') if WH.CFG.get('dial_roles', {}).get(k, {}).get('role') in ('assumption', 'inherited') else 'master'   # C156: assumption masters feeding strings keep their role
    open_lenses = {k: v for k, v in L.items() if v != 'IN'}
    # registry data no lens reads (search the board, the wheel modules and their support scripts for the key)
    R = json.load(open(os.path.join(HERE, 'data_registry.json')))
    code = ''.join(open(f).read() for f in glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(HERE, 'cloud_runs', '*.py')) if 'scanner.py' not in f and '_pre_' not in f and 'gaps.py' not in f)
    code = code.replace("'%s'" % 'x', '')
    _toks = set(re.split(r"['\"]", code))   # C252 (referee on C248): every segment between two consecutive quote characters - exactly the set the old per-key regex ['"]key['"] could match (findall paired quotes and missed keys after a stray apostrophe)
    def caught(k):
        if k in _toks: return 'registry'
        v = R[k][0]
        if isinstance(v, (int, float)) and any(t in code for t in {repr(v), ('%g' % v)}): return 'hard-coded copy'
        return None
    retired = set(WH.CFG.get('registry_retired', [])) | set(WH.CFG.get('context_registry', {}))   # C189: context data (tau_reio) is read as context, not by a lens
    uncaught = [k for k in R if caught(k) is None and k not in retired]; hardcoded = [k for k in R if caught(k) == 'hard-coded copy' and k not in retired]
    # strings no lens reads
    der = FD.strings(F['master'], FD._SRC[cand], F['source']['type'])
    unread = [k for k in der if not reads.get(k, set()) & app and k not in WH.CFG.get('reported_strings', [])]   # C160: reported strings are shown in the write-up
    floating = [u for u in app if io[u][0] and all(where.get(i) in ('assumption', 'inherited') for i in io[u][0])]
    placed = {u for us in lanes.values() for u in us}; unplaced = sorted(u for u in io if u not in placed)
    return dict(unknown=unknown, open_lenses=open_lenses, uncaught_data=uncaught, hardcoded_data=hardcoded, unread_strings=unread, floating_lenses=sorted(floating), unplaced_units=unplaced)
def sweep_in(cand):
    L, o, d, where, F, g = spin(cand); out = []; seen = set()
    for lane, us in WH.CFG.get('scan_lanes', {}).items():
        seen |= set(us); sub = {k: v for k, v in L.items() if k.split(':')[0] in seen}
        out.append(dict(lane=lane, counts=WH._count(sub), new_OUT=[k for k, v in sub.items() if v == 'OUT' and k.split(':')[0] in us]))
    return out
def _set(cand, k, v):
    try: return spin(cand, over={k: v}) if (k in MASTER_STRINGS or k.startswith('knob_')) else spin(cand, force={k: v})
    except Exception as e:      # the pulse left a wheel's domain: record it as a wall, not a crash of the scan
        return {'CRASH:' + type(e).__name__: 'OUT'}, {}, {}, {}, None, None
def sonar(cand, k):
    L0, o0, d0, *_ = spin(cand); v0 = d0.get(k, WH.CFG['candidates'][cand]['field']['master'].get(k, 0.0))
    if (v0 in (0.0, 1.0) and k not in CONTINUOUS) or k in ('mu_sign',): pulses = [1.0 - v0 if v0 in (0.0, 1.0) else -v0]
    else: pulses = [v0*3, v0/3] if v0 else [1.0, -1.0]
    flips, moved = set(), set()
    for p in pulses:
        L, o, *_ = _set(cand, k, p)
        flips |= {kk for kk in L if L[kk] != L0.get(kk)}
        for u in o:
            for kk, x in o[u].items():
                x0 = o0.get(u, {}).get(kk)
                if isinstance(x, (int, float)) and isinstance(x0, (int, float)) and not kk.startswith('light_') and x0 == x0 and x == x:
                    if abs(x - x0) > 0.01*max(abs(x0), 1e-300): moved.add(u.split()[0])
    return dict(v0=v0, flips=sorted(flips), wave=sorted(moved))
def sweep_out(cand, k, v0):
    if v0 in (0.0, 1.0) and k not in CONTINUOUS: grid = [0.0, 0.5, 1.0]
    elif v0 > 0: grid = [v0*10**(e/4) for e in range(-12, 13)]
    else: grid = [v0*x for x in (-1, 0.5, 1, 2)]
    pts = []
    for v in grid:
        L, *_ = _set(cand, k, v); pts.append((v, score(L), L))
    best = min(s for _, s, _ in pts); band = [v for v, s, _ in pts if s == best]
    lo, hi = min(band), max(band)
    # the walls: lenses that light up just outside the band
    def wall(v):
        L = next(L for vv, s, L in pts if vv == v); Lb = next(L for vv, s, L in pts if s == best)
        return sorted(kk for kk in L if SC[L[kk]] > SC[Lb.get(kk, 'IN')])
    i_lo = [v for v, _, _ in pts].index(lo); i_hi = [v for v, _, _ in pts].index(hi)
    return dict(best_score=best, reservoir=(lo, hi), at_locked=next(s for v, s, _ in pts if v == v0) if v0 in grid else None,
                wall_low=wall(pts[i_lo - 1][0]) if i_lo > 0 else ['scan edge'], wall_high=wall(pts[i_hi + 1][0]) if i_hi + 1 < len(pts) else ['scan edge'])
def reach(cand, k, wave):
    _, _, d, where, F, g = spin(cand); io = unit_io(g)
    conn = set()
    for u in wave:
        if u in io: conn |= set(io[u][0])
    return dict(geometry=sorted(c for c in conn if where.get(c) == 'geometry'), strings=sorted(c for c in conn if where.get(c) == 'string'),
                registry=sorted(c for c in conn if where.get(c) == 'registry'))
def run(cand):
    C = cups(cand); rep = dict(candidate=cand, gaps={k: v for k, v in C.items() if k != 'unknown'}, sweep_in=sweep_in(cand), cups={})
    print(f'SCAN {cand}')
    print('  sweep in (left -> right):'); [print(f"    {x['lane']:24s} {x['counts']}  new OUT {x['new_OUT']}") for x in rep['sweep_in']]
    for k, role in sorted(C['unknown'].items(), key=lambda t: t[1]):
        s = sonar(cand, k); o = sweep_out(cand, k, s['v0']); r = reach(cand, k, s['wave'])
        rep['cups'][k] = dict(role=role, **s, **o, reach=r)
    # report: cups that catch something
    print('  cups (unknown -> sonar flips | reservoir | walls):')
    for k, c in sorted(rep['cups'].items(), key=lambda t: (-len(t[1]['flips']), t[0])):
        tag = 'FREE (nothing catches it)' if not c['flips'] and not c['wave'] else ''
        print(f"    {c['role']:10s} {k:20s} v0 {c['v0']:.3g}  flips {len(c['flips'])} wave {len(c['wave'])}  reservoir {c['reservoir'][0]:.3g}..{c['reservoir'][1]:.3g}  "
              f"low wall {c['wall_low'][:3]} high wall {c['wall_high'][:3]} {tag}")
    g = rep['gaps']
    print('  open lenses:', len(g['open_lenses']), '| uncaught data (no lens tests it):', g['uncaught_data'], '| data copied into code, not read live:', g['hardcoded_data'], '| unread strings:', g['unread_strings'])
    print('  floating lenses (fed only by assumptions/inherited):', g['floating_lenses'], '| units in no lane:', g['unplaced_units'])
    json.dump(rep, open(os.path.join(HERE, 'cloud_runs', f'SCAN_{cand}.json'), 'w'), indent=1, default=str)
    return rep
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_field']): run(c)
