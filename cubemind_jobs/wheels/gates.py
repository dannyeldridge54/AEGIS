"""C144 referee gates: one card per lens, the checks a sceptical physicist would make. A gate CLOSES only when every check passes;
otherwise it stays OPEN as a slit, with a cup naming what it still has to catch.
  1 SOURCED      the data it is scored against is in the registry with source and date (or the lens is an internal-consistency check, marked as such)
  2 LOCKED       a PREREG lock covers the lens (rules and thresholds fixed before scoring)
  3 CONTROLLED   the module that computes it passes a positive control (E21)
  4 DERIVED      (light level, from the scanner's sonar: an unproven input counts only if pulsing it flips THIS light) none of its inputs is an assumption or a carried-over value (chosen master values are allowed only if the compass pinned them by data)
  5 INDEPENDENT  it is not a duplicate vote on a datum another lens already scores (dedupe groups)
  6 LADDER       it uses the uniform 2-sigma / 3-sigma ladder (older lenses use 1 / 2)
  7 LIT          its light is IN
python gates.py [candidate]  -> gates_<cand>.json + summary"""
import json, os, sys, re, inspect, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH, scanner as SC
LOCK = {'U69': 'C288', 'U72': 'C284', 'U68': 'C283', 'U67': 'C285', 'U75': 'C282', 'U66': 'C285', 'U70': 'C279', 'U73': 'C279', 'U74': 'C279', 'U65': 'C224', 'U64': 'C205 (+D1)', 'U63': 'C194', 'U62': 'C189 (fit-data lens, DESI DR2 2503.14738)', 'U61': 'C189 (report lenses; FIRAS/IGMF data in the registry)', 'U60': 'C186', 'U59': 'C184', 'U58': 'C183', 'U57': 'C180 (+D1), plasma light C182', 'U56': 'C176', 'U54': 'C160', 'U53': 'C148 (rule fixed after the dP3 computation)', 'U52': 'C146', 'U42': 'C114', 'U43': 'C115', 'U44': 'C115/C143', 'U46': 'C117', 'U47': 'C118', 'U48': 'C119', 'U49': 'C127', 'U50': 'C128', 'U51': 'C129',
        'U40': 'C109', 'U41': 'C109', 'U39': 'C108', 'U37': 'C105', 'U45': None, 'U28': None, 'U32': None, 'U36': None, 'U38': None, 'U4': 'board v2 (pre-C58)',
        'U24': None, 'U19': None, 'U23': None, 'U25': None, 'U26': None, 'U27': None, 'U29': None, 'U22': None, 'U31': None, 'U12h': None, 'U12t': None, 'U13': None,
        'U13w': None, 'U13w0': None, 'U9w': None, 'U16': None, 'U20': None, 'U6': None, 'U33': None, 'U34': None, 'U35': None, 'U30': None}
CONTROL = {'U69': 'controls.c_indirect', 'U72': 'controls.c_lya', 'U68': 'controls.c_dd', 'U67': 'controls.c_coverage3', 'U75': 'controls.c_coverage2', 'U66': 'controls.c_coverage3', 'U70': 'controls.c_coverage', 'U73': 'controls.c_coverage', 'U74': 'controls.c_coverage', 'U53': 'AIQU k_Y control (11/3, 3/14)', 'U54': 'c_adgen + algebra', 'U52': 'algebra (no engine; checked by inspection)', 'U42': 'fermion.control', 'U43': 'breath/hydrogen (U46)', 'U44': 'c_chronometer + c_breath', 'U46': 'hydrogen + 21 cm', 'U48': 'c_breath', 'U49': 'c_chronometer',
           'U50': 'c_ruler + boltz.control', 'U51': 'c_growth', 'U45': 'c_lvs', 'U25': 'c_embed', 'U26': 'c_embed', 'U27': 'quiver.validate', 'U40': 'c_field',
           'U41': 'c_field', 'U28': 'c_field + scanner monopole wall', 'U32': 'scanner monopole wall', 'U31': 'c_field', 'U4': 'board E21 (0811.2936) + seam',
           'U57': 'darkmirror.sidm_control + ionization_control (C180/D1) + plasma_wall_control (C182)', 'U58': 'sound.drift_control (C183)', 'U59': 'boltz.neff_control (C184)', 'U60': 'moduli_dr.control (C186)', 'U63': 'scalar_lens.control (C194)', 'U64': 'portal.control (C205)', 'U65': 'blowup.control (C208 D1)', 'U24': 'seam', 'U19': 'seam (bbn)', 'U39': 'c_field + c_lvs_barrier (C206)'}
MODULE_DATA = {'U49': 'dataset in chronometer.py (A&A 2024 compilation, cited)', 'U50': 'DESI DR2 table in sound.py (2503.14738, cited) + Planck theta*', 'U58': 'same DESI DR2 table + theta* as U50', 'U59': 'same DESI DR2 table + theta* as U50; CAMB r_drag(N_eff)', 'U61': 'FIRAS (Fixsen 1996), IGMF (2306.05132) in the registry', 'U62': 'DESI DR2 w0wa ellipses in the registry (2503.14738)', 'U63': 'clocks, MICROSCOPE, birefringence in the registry',
               'U19': 'BBN data patched from the registry into hex.Nuclear (C116)', 'U4': 'BBN data patched from the registry (C116); CMB n_s/r/running from the repo engine (cited D-notes)',
               'U42': 'fermion.py reads the registry anchors (C114)', 'U20': 'proton mass ratio (CODATA, in mh/aegis_engine constants)'}
ALGEBRA = {'U65', 'U64', 'U63', 'U62', 'U61', 'U60', 'U56', 'U54', 'U16', 'U20', 'U22', 'U29', 'U34', 'U36', 'U6', 'U9w', 'U23', 'U33', 'U35', 'U30'}   # pure algebra / threshold comparisons, no numerical engine
RETRO = {'U4','U19','U23','U24','U25','U26','U27','U28','U29','U31','U32','U36','U38','U45','U12h','U12t','U13','U13w','U13w0','U9w','U16','U20','U22','U6','U33','U34','U35','U30'}
LADDER_23 = {'U4','U19','U24','U42', 'U43', 'U44', 'U46', 'U47', 'U48', 'U49', 'U50', 'U51'}
INTERNAL = {'U34', 'U6', 'U9w', 'U25', 'U26', 'U27', 'U28', 'U29', 'U31', 'U35', 'U36', 'U37', 'U38', 'U39', 'U45', 'U13', 'U12t', 'U16', 'U22'}   # consistency of the construction itself
def board_source(name):
    """C149: board units are exec'd (no source file for inspect) - cut the function text out of live_board.py by name."""
    t = open(os.path.join(HERE, 'live_board.py')).read(); i = t.find(f'\ndef {name}(')
    if i < 0: return ''
    j = t.find('\ndef ', i + 5); return t[i:j if j > 0 else len(t)]
def regkeys_of(unit_fn, R):
    if isinstance(unit_fn, str): src = unit_fn
    else:
        try: src = inspect.getsource(unit_fn)
        except Exception: src = board_source(getattr(unit_fn, '__name__', ''))
    try: src = src
    except Exception: return []
    toks = set(re.split(r"['\"]", src))   # C252 (referee on C248): segments between consecutive quotes = exactly the old per-key regex's matches
    return [k for k in R if k in toks]
def cards(cand='quiver_mirror'):
    g, d, der, src, where, F = FD.wire(cand); L, o = WH._lights(g, d)
    na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', [])); L = {k: v for k, v in L.items() if k not in na}
    R = json.load(open(os.path.join(HERE, 'data_registry.json'))); io = {n.split()[0]: g['B']._io(n) for n in g['B'].order}
    import particles as PA, breath as BR, chronometer as CHR, sound as SO, interlace as IL
    ext = {'U43': PA, 'U44': PA, 'U46': PA, 'U47': PA, 'U48': BR, 'U49': CHR, 'U50': SO, 'U51': IL}
    fns = {}
    for n in g['B'].order:
        u = n.split()[0]; fns[u] = ext.get(u) or (board_source(u.lower()) or None) or g.get(u.lower()) or getattr(g['B'].wheels[n], 'fn', None)
    comp = None
    fs = sorted(glob.glob(os.path.join(HERE, 'cloud_runs', f'C139_compass_{cand}.json')))
    if fs: comp = json.load(open(fs[-1]))['history'][-1]['walls']
    dd = SC.dedupe(L); out = {}
    global FLIPS, ROLE
    scf = os.path.join(HERE, 'cloud_runs', f'SCAN_{cand}.json'); FLIPS = None; ROLE = {}
    if os.path.exists(scf):
        cu = json.load(open(scf))['cups']; FLIPS = {i: set(v.get('flips', [])) for i, v in cu.items()}; ROLE = {i: v.get('role') for i, v in cu.items()}
    L = {k: v for k, v in L.items() if k.split(':')[0] not in WH.CFG.get('knob_units', [])}   # C161: knob lenses are turned, not gated
    for k, light in L.items():
        u = k.split(':')[0]; ins = io.get(u, ([], []))[0]; fn = fns.get(u)
        rk = regkeys_of(fn, R) if fn else []
        c = {}
        reg_in = [i for i in ins if where.get(i) == 'registry']
        c['1 sourced'] = ('internal check' if u in INTERNAL else ('registry: ' + ', '.join(rk[:4]) if rk else ('registry via dial: ' + ', '.join(reg_in) if reg_in else MODULE_DATA.get(u))))
        c['2 locked'] = LOCK.get(u) or ('C144 retro' if u in RETRO else None)
        c['3 controlled'] = CONTROL.get(u) or ('c_mh (Higgs RG engine)' if u in ('U12h', 'U12t', 'U13', 'U13w', 'U13w0', 'U38') else ('algebra (no engine; checked by inspection)' if u in ALGEBRA else None))
        if FLIPS is not None:
            bad = [i for i, fl in FLIPS.items() if k in fl and ROLE.get(i) in ('assumption', 'inherited')]   # C162 deviation: knobs are OFF in the counted field, so they are not inputs of a counted light
            chosen = [i for i, fl in FLIPS.items() if k in fl and ROLE.get(i) == 'master' and not (comp and i in comp and comp[i]['low'] != ['box edge'] and comp[i]['high'] != ['box edge'])]
        else:
            bad = [i for i in ins if where.get(i) in ('assumption', 'inherited')]
            chosen = [i for i in ins if where.get(i) == 'master' and not (comp and i in comp and comp[i]['low'] != ['box edge'] and comp[i]['high'] != ['box edge'])]
        c['4 derived'] = None if (bad or chosen) else 'all inputs derived or data-pinned'
        c['5 independent'] = 'yes' if k in dd else 'folded (its datum is counted once, by its group)'
        c['6 ladder'] = '2/3 sigma' if u in LADDER_23 else ('one-sided bound (documented)' if u in ('U13', 'U6') else 'n/a - threshold or yes/no lens, no sigma ladder')
        c['7 lit'] = 'IN' if light == 'IN' else None
        open_slits = [n for n, v in c.items() if not v]
        cups = []
        if not c['1 sourced']: cups.append('put its data in the registry with source/date and read it live')
        if not c['2 locked']: cups.append('write the lock for its rules (retro-lock, labelled as such)')
        if not c['3 controlled']: cups.append('a positive control for its module')
        if not c['4 derived']: cups.append(f'derive {sorted(set(bad + chosen))[:5]}')
        if not c['5 independent']: cups.append('duplicate vote - folded into its group')
        if not c['6 ladder']: cups.append('move to the 2/3-sigma ladder (protocol change, rerun)')
        if not c['7 lit']: cups.append(f'it is {light}: the physics gap behind it')
        out[k] = dict(gate='CLOSED' if not open_slits else 'OPEN', checks=c, open_slits=open_slits, cups=cups, light=light)
    return out
if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_mirror'; C = cards(cand)
    json.dump(C, open(os.path.join(HERE, f'gates_{cand}.json'), 'w'), indent=1)   # C160 teething: write BEFORE printing (a closed pipe used to lose the file)
    from collections import Counter
    closed = [k for k, v in C.items() if v['gate'] == 'CLOSED']; slits = Counter(s for v in C.values() for s in v['open_slits'])
    print(f'GATES {cand}: {len(closed)} closed / {len(C)} lenses   open slits by check: {dict(sorted(slits.items()))}')
    print('closed:', closed)
    for k, v in sorted(C.items(), key=lambda kv: len(kv[1]['open_slits'])):
        if v['gate'] == 'OPEN' and len(v['open_slits']) <= 2: print(f'  nearly closed {k}: open {v["open_slits"]} -> {v["cups"]}')

# M2 (plan 16.2, 2026-12-01): units from before the lock regime. LOCK_OLD cites the log's prereg ids; LEGACY lists units born in exploratory entries
# (no prereg). Their lights are scored today, but nothing about them was locked in advance; the inventory lists them separately instead of as loose ends.
LOCK_OLD = {'U22': 'C45 (PREREG 62f3421a, log)', 'U13w': 'C47 (PREREG d83f3477, log)', 'U25': 'C52 (PREREG afb609d1, log)', 'U24': 'C51/C144 (PREREG ca1f50ca; PREREG_C144)',
            'U6': 'C255 (PREREG_C255_U6_REFINED)', 'U9w': 'C231 (PREREG_C231_U9W_WINDOW)', 'U37': 'C105 (PREREG_C105_fold_fibre_inflation)', 'U56': 'C176 (PREREG_C176_EVERYDAY_NUCLEONS)',
            'U28': 'C237 (PREREG_C237_STABILITY_BOUND, the stability bound part)', 'U36': 'C162 (PREREG_C162_KNOBS_EVERY_GAP, the knob containers)'}
LEGACY = {u: 'exploratory origin (' + c + ', no prereg); scored since the C162/C281 rules' for u, c in (('U12h', 'C57/C63'), ('U12t', 'E-rule era'), ('U13', 'E-rule era'), ('U13w0', 'C47 era'),
          ('U16', 'E-rule era'), ('U18', 'D1627/D1636'), ('U19', 'C55'), ('U20', 'C158'), ('U23', 'C49'), ('U26', 'C56'), ('U27', 'C58'), ('U29', 'C71'), ('U30', 'C79'), ('U31', 'C93/C95'),
          ('U32', 'C96'), ('U33', 'C97'), ('U34', 'C98'), ('U35', 'C99'), ('U38', 'C107'), ('U45', 'C116'), ('U47', 'C118'), ('U61', 'C189'), ('U62', 'C189'))}
for _u, _c in LOCK_OLD.items():
    if not LOCK.get(_u): LOCK[_u] = _c

CONTROL.update({'U6': 'controls.c_u6', 'U9w': 'controls.c_u9win', 'U56': 'controls.c_u56', 'U37': 'controls.c_u37', 'U13w': 'controls.c_wino', 'U22': 'controls.c_u22', 'U36': 'controls.c_u36'})   # M2

LOCK['U76'] = 'C294 (PREREG_C294_CMB_SPECTRA)'; CONTROL['U76'] = 'controls.c_cmb_lite'
LOCK['U77'] = 'C314 (PREREG_C314_GW_BACKGROUND)'; CONTROL['U77'] = 'controls.c_gw'
