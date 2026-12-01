"""UFE inventory (2026-12-01): everything the UFE contains, read from the code and data, never from memory.
Layered passes until null: each pass follows references found in the previous one (unit inputs -> producers, unit code -> modules and
registry keys, preregs -> units, goalposts -> lights), and stops when a pass adds nothing new.
python inventory.py [cand] -> cloud_runs/UFE_INVENTORY.json + UFE_INVENTORY.md (summary, every orphan and loose end listed)"""
import json, os, re, sys, glob, hashlib, ast
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', 'dannyeldridge54', 'aegis')) if not os.path.isdir(os.path.join(HERE, '..', '..', 'field_tests')) else os.path.abspath(os.path.join(HERE, '..', '..'))
RULES = os.path.join(REPO, 'field_tests', 'rules')
os.environ.setdefault('WHEEL_NORECORD', '1')
import wheel as WH, field as FD, gates as GT

def unit_sources():
    t = open(os.path.join(HERE, 'live_board.py')).read(); out = {}
    for m in re.finditer(r'\ndef (u\w+)\(', t):
        j = t.find('\ndef ', m.end()); out[m.group(1)] = t[m.start():j if j > 0 else len(t)]
    return out

def build(cand):
    g, d, *_ = FD.wire(cand); B = g['B']; L, o = WH._lights(g, d); CFG = WH.CFG
    R = json.load(open(os.path.join(HERE, 'data_registry.json')))
    src = unit_sources(); allpy = {os.path.basename(f)[:-3]: open(f).read() for f in glob.glob(os.path.join(HERE, '*.py')) if '_pre_' not in f}
    inv = dict(units={}, dials={}, strings={}, data={}, modules={}, controls={}, preregs={}, goalposts={}, candidates={}, engine={}, passes=[])
    # ---- pass 0: the board's own units
    for n in B.order:
        w = B.wheels[n]; uid = n.split()[0]
        ins, outs = B._io(n) if w is not None else ([], [])
        fn = getattr(w, 'fn', None)
        if fn is not None and getattr(fn, '__name__', '') == 'run' and fn.__defaults__ and len(fn.__defaults__) >= 3: fn = fn.__defaults__[2]   # wheel_memory.instrument wrapper: the real unit function
        fname = getattr(fn, '__name__', None); mod = getattr(fn, '__module__', None)
        code = src.get(fname, '') if fname in src else (allpy.get(mod, '') if mod in allpy else '')
        inv['units'][uid] = dict(title=n, status=B.status.get(n), inputs=ins, outputs=outs, lights=[k for k in outs if k.startswith('light_')],
                                 lit={k: v for k, v in L.items() if k.split(':')[0] == uid}, fn=fname, module=mod if mod not in (None, 'lb', '__main__') else 'live_board',
                                 epoch=None, lock=GT.LOCK.get(uid), control=GT.CONTROL.get(uid), algebra=uid in GT.ALGEBRA, internal=uid in GT.INTERNAL,
                                 knob_unit=uid in CFG.get('knob_units', []), code_hash=hashlib.sha1(code.encode()).hexdigest()[:10], equation=None if w is None or getattr(w, 'fn', None) else str(getattr(w, '_f', '')))
    ep = re.search(r"\nepochs = (\{.*?\})", open(os.path.join(HERE, 'live_board.py')).read(), re.S)
    if ep:
        try:
            E_ = ast.literal_eval(ep.group(1))
            for u, e in E_.items():
                if u in inv['units']: inv['units'][u]['epoch'] = e
        except Exception: pass
    # ---- dials: board DIALS + candidate master + roles + knob boxes
    roles = CFG.get('dial_roles', {}); boxes = CFG.get('knob_boxes', {}); master = CFG['candidates'][cand]['field']['master']
    for k, (v, why) in g['DIALS'].items():
        inv['dials'][k] = dict(default=v, why=why, value=d.get(k, v), role=roles.get(k, {}).get('role'), box=boxes.get(k), in_master=k in master, knob=k.startswith('knob_'))
    for k, bx in boxes.items():
        if k not in inv['dials']: inv['dials'][k] = dict(default=None, why='knob box (wheel_config knob_boxes)', value=d.get(k), role='knob', box=bx, in_master=k in master, knob=True)
    for k in master:
        if k not in inv['dials']: inv['dials'][k] = dict(default=None, why='candidate master', value=master[k], role=roles.get(k, {}).get('role', 'master'), box=boxes.get(k), in_master=True, knob=k.startswith('knob_'))
    # ---- field strings (derived by field.py)
    for k, v in d.items():
        if k not in inv['dials']: inv['strings'][k] = dict(value=v if isinstance(v, (int, float, str)) else str(v)[:60])
    # ---- data
    ctx = CFG.get('context_registry', {}); retired = set(CFG.get('registry_retired', []))
    for k, v in R.items():
        readers = sorted(u for u, x in inv['units'].items() if re.search(r"['\"]" + re.escape(k) + r"['\"]", src.get(x['fn'] or '', '') + (allpy.get(x['module'], '') if x['module'] != 'live_board' else '')))
        inv['data'][k] = dict(value=v[0] if isinstance(v, list) else v, sigma=v[1] if isinstance(v, list) and len(v) > 1 else None, source=v[2] if isinstance(v, list) and len(v) > 2 else None,
                              date=v[3] if isinstance(v, list) and len(v) > 3 else None, readers=readers, context=k in ctx, retired=k in retired)
    # ---- controls
    import controls as CT
    for nm in [x for x in dir(CT) if x.startswith('c_')]:
        inv['controls'][nm] = dict(units=sorted(u for u, x in inv['units'].items() if x['control'] and nm in str(x['control'])))
    # ---- preregs
    for f in sorted(glob.glob(os.path.join(RULES, 'PREREG_C*.md'))):
        b = os.path.basename(f); m = re.match(r'PREREG_(C\d+)', b)
        if not m or b.endswith(('_DEVIATIONS.md', '_RESULT.md')): continue
        cid = m.group(1); rec = inv['preregs'].setdefault(cid, dict(files=[], sha=False, deviations=False, result=False, units=[]))
        rec['files'].append(b); rec['sha'] |= os.path.exists(f + '.sha256')
        rec['deviations'] |= bool(glob.glob(os.path.join(RULES, f'PREREG_{cid}*DEVIATIONS.md')))
        rec['result'] |= bool(glob.glob(os.path.join(RULES, f'PREREG_{cid}*RESULT*.md')))
    for u, x in inv['units'].items():
        for cid in re.findall(r'C\d+', str(x['lock'] or '')):
            if cid in inv['preregs']: inv['preregs'][cid]['units'].append(u)
    # ---- goalposts
    for gp in json.load(open(os.path.join(HERE, 'goalposts.json')))['goalposts']:
        inv['goalposts'][gp['id']] = dict(name=gp['name'], lights=gp.get('lights_lead') or gp.get('lights', []), closed_by=gp.get('closed_by'), kind=gp.get('kind'), next=gp.get('next'),
                                          lit={l: L.get(l) for l in gp.get('lights', [])})
    # ---- candidates
    for c, v in CFG['candidates'].items():
        F_ = v.get('field', {}); inv['candidates'][c] = dict(live='field' in v, master=F_.get('master'), source=F_.get('source'), locked=F_.get('locked'), na=F_.get('na'), model=v.get('model'))
    # ---- engine tools (every non-physics module)
    for m in ('wheel', 'wheel_engine', 'field', 'lungs', 'fitall', 'composer', 'metronome', 'pinch', 'chord_joint', 'breathe_all', 'squeeze', 'containers', 'teeth', 'regress', 'gates', 'controls',
              'scanner', 'gaps', 'gapmap', 'dupes', 'auto', 'machine_lock', 'swallow_guard', 'regcache', 'senses', 'needs', 'gaptable', 'post'):
        if m in allpy: inv['engine'][m] = dict(lines=allpy[m].count('\n'), doc=(ast.get_docstring(ast.parse(allpy[m])) or '').split('\n')[0][:160])
    # ---- physics code graph: from the board and field roots, follow every import into the wheels dir, the repo and the repo tools it puts on the path, until null
    SD = [HERE, REPO, os.path.join(REPO, 'tools', 'seed'), os.path.join(REPO, 'tools', 'serapis_calc'), os.path.join(REPO, 'tools', 'rings'), os.path.join(REPO, 'tools', 'janus_calc')]
    def resolve(name):
        parts = name.split('.')
        for d0 in SD:
            p = os.path.join(d0, *parts)
            if os.path.isfile(p + '.py'): return p + '.py'
            if os.path.isfile(os.path.join(p, '__init__.py')): return os.path.join(p, '__init__.py')
        return None
    IMP = re.compile(r"(?:^|;)\s*(?:from\s+([\w.]+)\s+import\s+([\w, ]+)|import\s+([\w.]+))|__import__\('([\w.]+)'\)|open\((?:os\.path\.join\(\w+, *)?'([\w./]+\.py)'", re.M)
    graph = {}; frontier = [os.path.join(HERE, 'live_board.py'), os.path.join(HERE, 'field.py')] + [resolve(m) for m in list(inv['modules'])]; gp = 0
    while frontier:
        gp += 1; nxt = []
        for f in frontier:
            if not f or f in graph: continue
            try: code = open(f).read()
            except Exception: continue
            deps = set()
            for m in IMP.finditer(code):
                frm, names, imp, dyn, rfile = m.groups(); cands = []
                if frm: cands = [frm] + [frm + '.' + x.split()[0] for x in names.split(',') if x.strip()]
                elif imp: cands = [imp]
                elif dyn: cands = [dyn]
                elif rfile:
                    for b_ in (os.path.dirname(f), REPO, HERE, os.path.join(REPO, 'tools', 'rings')):
                        p_ = os.path.normpath(os.path.join(b_, rfile))
                        if os.path.isfile(p_): deps.add(p_); break
                for c_ in cands:
                    r_ = resolve(c_)
                    if r_ and r_ != f: deps.add(r_)
            graph[f] = sorted(deps); nxt += [x for x in deps if x not in graph]
        inv['passes'].append(dict(n=f'code-graph {gp}', new=len(set(nxt)))); frontier = sorted(set(nxt))
    rel = lambda p: os.path.relpath(p, REPO)
    inv['code_graph'] = {rel(f): dict(lines=open(f).read().count('\n'), imports=[rel(x) for x in v], engine_tool=os.path.basename(f)[:-3] in inv['engine']) for f, v in graph.items()}
    # ---- layered passes: follow references until nothing new
    seen = set(); new = None; p = 0
    produced = {o_ for x in inv['units'].values() for o_ in x['outputs']} | set(inv['dials']) | set(inv['strings']) | set(getattr(B, '_values0', B.values))
    while new != 0:
        p += 1; found = set()
        for u, x in inv['units'].items():
            code = src.get(x['fn'] or '', '')
            for mod in set(re.findall(r"__import__\('(\w+)'\)", code)) | ({x['module']} if x['module'] not in ('live_board', None) else set()):
                if mod in allpy and mod not in inv['modules']: found.add(('module', mod)); inv['modules'][mod] = dict(units=[], lines=allpy[mod].count('\n'))
                if mod in inv['modules'] and u not in inv['modules'][mod]['units']: inv['modules'][mod]['units'].append(u)
        for mod in list(inv['modules']):   # modules imported by modules
            for sub in set(re.findall(r"^\s*import (\w+)|__import__\('(\w+)'\)", allpy.get(mod, ''), re.M)):
                s_ = [s for s in sub if s][0] if any(sub) else None
                if s_ in allpy and s_ not in inv['modules'] and s_ not in inv['engine']: found.add(('module', s_)); inv['modules'][s_] = dict(units=[], lines=allpy[s_].count('\n'), via=mod)
        for mod, x in inv['modules'].items():   # registry keys read inside helper modules credit the units that call them
            for k in inv['data']:
                if re.search(r"['\"]" + re.escape(k) + r"['\"]", allpy.get(mod, '')):
                    for u in x['units']:
                        if u not in inv['data'][k]['readers']: inv['data'][k]['readers'].append(u); found.add(('read', k, u))
        inv['passes'].append(dict(n=p, new=len(found - seen))); new = len(found - seen); seen |= found
        if p > 20: break
    for k, x in inv['data'].items():
        if not x['readers']: x['read_elsewhere'] = sorted(m for m, c in allpy.items() if m not in ('inventory', 'scanner', 'gaps') and re.search(r"['\"]" + re.escape(k) + r"['\"]", c))
    # ---- lights: at rest and at the fitted state of record (the composer's score), with n/a, dedupe and the knobs that hold each
    import lungs as LG, gaptable as GTB
    try: st = json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json'))).get('state') or {}
    except Exception: st = {}
    sc, Lf = LG.score(cand, st); F = CFG['candidates'][cand]['field']
    na = set(CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
    dd = {l: grp for grp, ls in CFG.get('dedupe', {}).items() for l in ls}
    inv['lights'] = {k: dict(rest=v, fitted=Lf.get(k, 'n/a' if k in na else ('dedupe' if k in dd else None)), na=k in na, dedupe=dd.get(k), kind=GTB.kind_of(k)[0], held_by=GTB.kind_of(k)[1],
                             retired=k.split(':')[0] in CFG.get('retired_units', {}), reference=k.startswith('U65')) for k, v in L.items()}
    inv['score_fitted'] = sc; inv['fitted_state_size'] = len(st)
    import sectors as SEC
    for k, x in inv['lights'].items(): x['sector'] = SEC.sector_of(k)
    inv['sectors'] = {s: dict(name=nm, lights=sorted(k for k, x in inv['lights'].items() if x['sector'] == s),
                              not_in=sorted(k for k, x in inv['lights'].items() if x['sector'] == s and x['fitted'] not in ('IN', 'n/a', 'dedupe', None)),
                              knob_held=sorted(k for k, x in inv['lights'].items() if x['sector'] == s and x['held_by'] and x['rest'] != 'IN' and x['fitted'] == 'IN'),
                              na=sorted(k for k, x in inv['lights'].items() if x['sector'] == s and x['na'])) for s, nm in SEC.SECTORS.items()}
    # ---- unit dependency graph (producer -> consumer via a shared name) and per-unit cost (one uncached call at the fitted dials)
    import time as _t
    over, force = LG.setting(st); g2, d2, *_ = FD.wire(cand, over=over); d2.update(force or {})
    B2 = g2['B']; B2.values = dict(getattr(B2, '_values0', B2.values)); B2.set(**d2); cwd = os.getcwd(); os.chdir(REPO)
    try: sp = B2.spin(); vals = sp['values']
    finally: os.chdir(cwd)
    prod = {}
    for u, x in inv['units'].items():
        for o_ in x['outputs']: prod.setdefault(o_, u)
    inv['edges'] = sorted({(prod[i], u, i) for u, x in inv['units'].items() for i in x['inputs'] if i in prod and prod[i] != u})
    os.chdir(REPO)
    try:
        for n_ in B2.order:
            w = B2.wheels[n_]; u = n_.split()[0]; fn = getattr(w, 'fn', None)
            if fn is None: continue
            if getattr(fn, '__name__', '') == 'run' and fn.__defaults__ and len(fn.__defaults__) >= 3: fn = fn.__defaults__[2]
            ins = inv['units'][u]['inputs']
            if not all(i in vals for i in ins): inv['units'][u]['seconds'] = None; continue
            t0 = _t.perf_counter()
            try: fn(**{i: vals[i] for i in ins}); inv['units'][u]['seconds'] = round(_t.perf_counter() - t0, 5)
            except Exception as e: inv['units'][u]['seconds'] = 'ERR ' + type(e).__name__
    finally: os.chdir(cwd)
    # ---- documents and the geometry library (UFE content kept outside the board)
    inv['documents'] = sorted(os.path.relpath(p, REPO) for p in glob.glob(os.path.join(HERE, '*.md')) + glob.glob(os.path.join(REPO, 'papers', '*.md'))[:400] + glob.glob(os.path.join(REPO, 'theory', 'pending_docs', '*.md')))
    rc = os.path.join(HERE, 'cloud_runs', 'ring_cache'); inv['geometry_library'] = dict(ring_cache_files=len(os.listdir(rc)) if os.path.isdir(rc) else 0)
    # ---- loose ends (what the null check must drive to zero or explain)
    lo = inv['loose'] = {}
    lo['unproduced_inputs'] = sorted({f'{u}:{i}' for u, x in inv['units'].items() for i in x['inputs'] if i not in produced})
    lo['lights_without_lock'] = sorted(u for u, x in inv['units'].items() if x['lights'] and not x['lock'] and not x['knob_unit'] and u not in getattr(GT, 'LEGACY', {}))
    lo['legacy_exploratory_units'] = sorted(u for u, x in inv['units'].items() if x['lights'] and not x['lock'] and u in getattr(GT, 'LEGACY', {}))
    lo['lights_without_control'] = sorted(u for u, x in inv['units'].items() if x['lights'] and not x['control'] and not x['knob_unit'] and u not in getattr(GT, 'LEGACY', {}))
    lo['data_unread'] = sorted(k for k, x in inv['data'].items() if not x['readers'] and not x.get('read_elsewhere') and not x['context'] and not x['retired'])
    lo['data_read_only_outside_units'] = sorted(f"{k}<-{x['read_elsewhere']}" for k, x in inv['data'].items() if not x['readers'] and x.get('read_elsewhere') and not x.get('context'))
    lo['data_undated'] = sorted(k for k, x in inv['data'].items() if not x['date'] and not x['retired'])
    lo['dials_no_role'] = sorted(k for k, x in inv['dials'].items() if not x['role'] and not x['knob'] and x['in_master'])
    lo['knobs_no_box'] = sorted(k for k, x in inv['dials'].items() if x['knob'] and x['box'] is None)
    lo['preregs_no_sha'] = sorted(c for c, x in inv['preregs'].items() if not x['sha'] and c not in CFG.get('prereg_exceptions', {}))
    lo['goalposts_open'] = sorted(k for k, x in inv['goalposts'].items() if not str(x['next']).lower().startswith('done'))
    lo['lights_not_IN_fitted'] = sorted(f"{k}={x['fitted']}" for k, x in inv['lights'].items() if x['fitted'] not in ('IN', 'n/a', 'dedupe', None) and not x['reference'])
    lo['lights_held_by_knobs'] = sorted(k for k, x in inv['lights'].items() if x['held_by'] and x['rest'] != 'IN' and x['fitted'] == 'IN')
    lo['lights_unclassified_kind'] = sorted(k for k, x in inv['lights'].items() if x['kind'] == 'unclassified' and x['rest'] != 'IN' and not x['na'])
    lo['lights_not_scored_fitted'] = sorted(k for k, x in inv['lights'].items() if x['fitted'] is None)
    lo['lights_no_sector'] = sorted(k for k, x in inv['lights'].items() if not x['sector'])
    lo['unit_errors_at_fit'] = sorted(f"{u}:{x.get('seconds')}" for u, x in inv['units'].items() if str(x.get('seconds', '')).startswith('ERR'))
    lo['units_unspun'] = sorted(n.split()[0] for n in B.order if B.wheels[n] is not None and n.split()[0] not in {k.split(':')[0] for k in L} and inv['units'][n.split()[0]]['lights'])
    return inv

def summary(inv, cand):
    S = lambda k: len(inv[k]); lo = inv['loose']
    lines = [f'# UFE inventory - {cand} (generated by inventory.py from code and data)', '',
             f"units {S('units')} | lights {sum(len(x['lights']) for x in inv['units'].values())} | dials {S('dials')} (knobs {sum(x['knob'] for x in inv['dials'].values())}) | field strings {S('strings')} | data {S('data')} | helper modules {S('modules')} | controls {S('controls')} | preregs {S('preregs')} | goalposts {S('goalposts')} | candidates {S('candidates')} | engine tools {S('engine')}",
             f"reference passes until null: {[p['new'] for p in inv['passes']]} | fitted score {inv.get('score_fitted')} (state of {inv.get('fitted_state_size')} dials)", '', '## Loose ends']
    for k, v in lo.items(): lines.append(f'- **{k}** ({len(v)}): ' + ', '.join(map(str, v[:80])) + (' ...' if len(v) > 80 else ''))
    lines += ['', '## Sectors (centre outward)']
    for s, x in inv['sectors'].items(): lines.append(f"- **{s} {x['name']}**: {len(x['lights'])} lights; not IN at the fit {x['not_in'] or '-'}; held only by knobs {len(x['knob_held'])} {x['knob_held'] or ''}; n/a {len(x['na'])}")
    tm = sorted(((x.get('seconds') or 0, u) for u, x in inv['units'].items() if isinstance(x.get('seconds'), float)), reverse=True)
    lines += ['', f"## Cost: one uncached spin of every unit = {sum(s for s, _ in tm):.2f} s; slowest: " + ', '.join(f'{u} {s:.3f}s' for s, u in tm[:12]), f"dependency edges: {len(inv['edges'])}; documents {len(inv['documents'])}; ring cache {inv['geometry_library']}"]
    lines += ['', '## Units by epoch']
    for e in sorted({x['epoch'] for x in inv['units'].values()}, key=lambda z: (z is None, z)):
        us = [u for u, x in inv['units'].items() if x['epoch'] == e]; lines.append(f'- epoch {e}: ' + ', '.join(f"{u}({'/'.join(set(x['lit'].values())) or '-'})" for u, x in inv['units'].items() if x['epoch'] == e))
    lines += ['', '## Helper modules (physics code outside the board)'] + [f"- {m}: {x['lines']} lines, used by {x['units']}" for m, x in sorted(inv['modules'].items())]
    lines += ['', f"## Physics code graph ({len(inv['code_graph'])} files, {sum(x['lines'] for x in inv['code_graph'].values())} lines, reached from live_board.py + field.py)"] + [f"- {f} ({x['lines']})" for f, x in sorted(inv['code_graph'].items())]
    lines += ['', '## Engine tools'] + [f"- {m} ({x['lines']} lines): {x['doc']}" for m, x in inv['engine'].items()]
    return '\n'.join(lines) + '\n'

if __name__ == '__main__':
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_onehost_lbu'
    inv = build(cand)
    json.dump(inv, open(os.path.join(HERE, 'cloud_runs', 'UFE_INVENTORY.json'), 'w'), indent=1, default=str)
    open(os.path.join(HERE, 'UFE_INVENTORY.md'), 'w').write(summary(inv, cand)); print(summary(inv, cand)[:6000])
