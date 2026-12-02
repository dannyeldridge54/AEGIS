"""THE SIEVE - warm evaluation core (SIEVE_DESIGN module 3).
One process, the board built once, every unit re-compiled with recording comparisons (residuals.py), a per-unit memo keyed by its inputs,
so a dial move re-runs only the units whose inputs changed (incremental by construction). Scoring follows lungs.score exactly
(applies/na, the U65 reference lens, dedupe = worst of a group, alternatives = best of a group); parity() checks it light by light."""
import os, sys, json, time, math, re
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
os.environ.setdefault('WHEEL_NORECORD', '1')
import wheel as WH, field as FD, lungs as LG, scanner as SC, gates as GT
from sieve import residuals as RS
REPO = WH.REPO if hasattr(WH, 'REPO') else os.path.abspath(os.path.join(HERE, '..', 'dannyeldridge54', 'aegis'))
SCORE = {'IN': 0, 'EDGE': 1, 'OUT': 2}
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}

def _board_sources():
    t = open(os.path.join(HERE, 'live_board.py')).read(); out = {}
    for m in re.finditer(r'\ndef (\w+)\(', t):
        j = t.find('\ndef ', m.end()); seg = t[m.start() + 1:j if j > 0 else len(t)]
        k = seg.find('\n# ----'); out[m.group(1)] = seg if k < 0 else seg[:k]
    return out

class Core:
    def __init__(self):
        self.g = WH._board(); self.B = self.g['B']
        if not hasattr(self.B, '_values0'): self.B._values0 = dict(self.B.values)
        self.tables = dict(ifx={}, abs_of={}); self.fns = {}; self.memo = {}; self.stats = dict(calls=0, hits=0, seconds=0.0)
        self.unit_of = {}; self.override = {}; self._ctx = ''; self._uctx = {}; self.wire = {}; self.glob = {}; self.oscale = {}; self._dcache = {}; self._instrument()   # C344: wire/glob hooks (stepper probes through the full evaluate, rails included); dials cached per state   # _uctx: per-unit memo context (C344 speed-up: only overridden units miss the memo)
    def _instrument(self):
        """re-compile, with recording comparisons, every top-level function of live_board.py (into the board namespace) and of each helper module the units use"""
        import ast, importlib, textwrap
        G = dict(_SV_cmp=RS._cmp, _SV_abs=RS._abs, _SV_ifx=RS._ifx, _SV_with=RS._with, _SV_withk=RS._withk); self.skipped = []
        def inst_defs(src, glb, mod):
            glb.update(G); tree = ast.parse(src)
            for node in tree.body:
                if not isinstance(node, ast.FunctionDef): continue
                t = dict(ifx={}, abs_of={}); T = RS._T(f'{mod}.{node.name}', t)
                try:
                    one = ast.Module(body=[T.visit(node)], type_ignores=[]); ast.fix_missing_locations(one)
                    fname = f'<sieve:{mod}>'
                    import linecache; linecache.cache[fname] = (len(src), None, [l + '\n' for l in src.splitlines()], fname)   # inspect.getsource on a recording copy returns the ORIGINAL text (code fingerprints and disk caches stay valid)
                    exec(compile(one, fname, 'exec'), glb)
                    self.tables['ifx'].update(t['ifx']); self.tables['abs_of'].update(t['abs_of']); self.tables.setdefault('links', {}).update(t.get('links', {}))
                except Exception as e: self.skipped.append(f'{mod}.{node.name}: {type(e).__name__} {e}')
        bs = _board_sources()
        inst_defs('\n'.join(textwrap.dedent(s) for s in bs.values()), self.g, 'lb')
        mods = set()
        for n in self.B.order:
            fn = getattr(self.B.wheels[n], 'fn', None)
            if fn is None: continue
            if getattr(fn, '__name__', '') == 'run' and fn.__defaults__ and len(fn.__defaults__) >= 3: fn = fn.__defaults__[2]
            m = getattr(fn, '__module__', None)
            if m and m not in ('lb', '__main__', 'wheel_memory') and fn.__code__.co_filename != '<string>': mods.add(m)
        for m in sorted(mods | {'particles', 'breath', 'portal', 'sound', 'darkmirror', 'moduli_dr', 'scalar_lens', 'interlace', 'chronometer', 'blowup', 'thread', 'boltz', 'adgen'}):
            try: M = importlib.import_module(m); inst_defs(open(M.__file__).read(), M.__dict__, m)
            except Exception as e: self.skipped.append(f'{m}: {type(e).__name__} {e}')
        for n in self.B.order:
            w = self.B.wheels[n]; fn = getattr(w, 'fn', None)
            if fn is None: continue
            if getattr(fn, '__name__', '') == 'run' and fn.__defaults__ and len(fn.__defaults__) >= 3: fn = fn.__defaults__[2]
            self.unit_of[n] = n.split()[0]
            if fn.__code__.co_filename == '<string>': new = self.g.get(fn.__name__, fn)
            else:
                M = sys.modules.get(fn.__module__); new = getattr(M, fn.__name__, fn) if M else fn
            self.fns[n] = new if callable(new) else fn
    # ---------------- one evaluation
    def dials(self, cand, state):
        over, force = LG.setting(state or {})
        g, d, der, src, where, F = FD.wire(cand, over=over)
        if force: d.update(force)
        return d, F
    def spin(self, d):
        vals = dict(self.B._values0); vals.update(d); done = {}; recs = {}
        pending = [n for n in self.B.order if self.B.wheels[n] is not None]; cwd = os.getcwd(); os.chdir(REPO)
        try:
            for _ in range(len(pending) + 1):
                for x in self.B.wires:
                    if x['src'] in done and x['out'] in done[x['src']]: vals[x['inp']] = done[x['src']][x['out']]
                prog = False
                for n in list(pending):
                    ins, outs = self.B._io(n)
                    if all(i in vals for i in ins):
                        if n in self.fns:
                            key = (n, self._ctx, self._uctx.get(n.split()[0], ''), tuple(repr(vals[i]) for i in ins)); self.stats['calls'] += 1
                            hit = self.memo.get(key)
                            if hit is None:
                                t0 = time.perf_counter(); RS.start()
                                try: res = self.override.get(n.split()[0], self.fns[n])(**{i: vals[i] for i in ins})
                                except Exception as e: res = {'CRASH': type(e).__name__}
                                hit = (dict(res), RS.records()); self.memo[key] = hit; self.stats['seconds'] += time.perf_counter() - t0
                            else: self.stats['hits'] += 1
                            res, rc = hit; recs[n] = rc
                        else:
                            w = self.B.wheels[n]; import wheel_engine as W; res = {outs[0] if outs else n: float(W.spin(w, {i: vals[i] for i in ins}))}
                        if self.oscale: res = {k: (v*self.oscale[k] if k in self.oscale and isinstance(v, (int, float)) and not isinstance(v, bool) and not k.startswith(('light_', 'pull_', 'margin_')) else v) for k, v in res.items()}   # C355: any computed value scaled at its source
                        done[n] = res
                        if self.B.switches['auto_strings']: vals.update({k: v for k, v in res.items() if k != 'CRASH'})
                        pending.remove(n); prog = True
                if not prog: break
        finally: os.chdir(cwd)
        return done, recs, vals
    def evaluate(self, cand, state=None, rails=None, scales=None):
        """C355 scales: {name: factor} for ANY number in the engine - a field dial (scaled after the field is built) or any unit output (scaled where it is
        computed, so every reader downstream sees it); factor < 0 flips a sign. The record itself can carry toggles as state keys 'scale:<name>'."""
        st_ = dict(state or {}); sc = dict(scales or {}); sc.update({k[6:]: float(v) for k, v in st_.items() if k.startswith('scale:') and isinstance(v, (int, float))})
        if not sc: return self._evaluate(cand, state, rails)
        g0, o0 = dict(self.glob), dict(self.oscale); d0, _ = self.dials(cand, {k: v for k, v in st_.items() if not k.startswith('scale:')})
        for k, f in sc.items():
            if k in d0: self.glob[k] = self.glob.get(k, 1.0)*f
            else: self.oscale[k] = self.oscale.get(k, 1.0)*f
        try: return self._evaluate(cand, {k: v for k, v in st_.items() if not k.startswith('scale:')}, rails)
        finally: self.glob, self.oscale = g0, o0
    def _epochT(self):
        if not hasattr(self, '_eT'): self._eT = json.load(open(os.path.join(HERE, 'wheel_config.json')))['epoch_T_GeV']
        return self._eT
    def _evaluate(self, cand, state=None, rails=None):
        """rails: {'inflation': 'blowup', 'data:DES_SN': '<registry key>', 'equation:<name>': True, ...} (sieve.rails)"""
        from sieve import rails as RL
        rails = dict(rails or {}); st = dict(state or {})
        for k, v in rails.items():
            if k in RL.MASTER: st[k] = v
        import regcache as RC; slots = getattr(RC, 'SLOTS', {}); saved = {k: v.get('active') for k, v in slots.items()}
        for k, v in rails.items():
            if k.startswith('data:') and k[5:] in slots: slots[k[5:]]['active'] = v
        self.override = {RL.EQUATIONS[k[9:]]['node']: RL.EQUATIONS[k[9:]]['fn'] for k, v in rails.items() if k.startswith('equation:') and v and k[9:] in RL.EQUATIONS and RL.EQUATIONS[k[9:]]['kind'] == 'unit'}
        self._ctx = RL.signature({k: v for k, v in rails.items() if not k in RL.MASTER} | {'slots': {k: v.get('active') for k, v in slots.items()}})
        try:
            dk = (cand, repr(sorted(st.items())))
            if dk not in self._dcache:
                if len(self._dcache) > 64: self._dcache.clear()
                self._dcache[dk] = self.dials(cand, st)
            d, F = dict(self._dcache[dk][0]), self._dcache[dk][1]
            for k_, f_ in self.glob.items():
                if isinstance(d.get(k_), (int, float)): d[k_] = d[k_]*f_
            self.override.update(self.wire)
            if st.get('dark_drift'):   # C363: the dark proton's mass at each dark unit's own epoch, from the coupled field (centre = today, out = earlier)
                import coupled2 as Q2; cfgT = self._epochT()
                sh = Q2.SHAPE_CODE[int(st.get('dd_shape', 0))]; args = (sh, float(st['dd_slope']), float(st['dd_beta']), bool(st.get('dd_growing', 0)))
                for u_ in self.B.order:
                    ins_ = self.B._io(u_)[0]; short = u_.split()[0]
                    if not any(x in ins_ for x in ('dD_p', 'dD_h')) or short in self.override: continue
                    f_ = Q2.drift_factor(*args, cfgT.get(short, 1e-13))
                    if st.get('dd_anchor'): f_ = f_/Q2.drift_factor(*args, 1.0)   # out-in: the record's value is the EARLY (frozen) mass and today's is the drifted one
                    fn_ = self.fns.get(u_)
                    if fn_ is None or abs(f_ - 1) < 1e-12: continue
                    self.override[short] = (lambda fn, f: lambda **kw: fn(**{k: (v*f if k in ('dD_p', 'dD_h') and isinstance(v, (int, float)) else v) for k, v in kw.items()}))(fn_, f_)
                    self._uctx[short] = 'drift:%r:%r' % (args, f_)
            for k, v in rails.items():   # 'string' equation rails re-root a field string before the board spins
                q = RL.EQUATIONS.get(k[9:]) if k.startswith('equation:') and v else None
                if q and q['kind'] == 'string': d[q['target']] = float(q['fn'](**{i: d[i] for i in q['inputs']}))
            done, recs, vals = self.spin(d)
            for k, v in rails.items():   # 'observable' equation rails: a new light read off the spun values
                q = RL.EQUATIONS.get(k[9:]) if k.startswith('equation:') and v else None
                if q and q['kind'] == 'observable':
                    try: done['SV:' + q['name']] = q['score'](float(q['fn'](**{i: vals[i] for i in q['inputs']})))
                    except Exception as ex: done['SV:' + q['name']] = {'CRASH': type(ex).__name__}
        finally:
            for k, v in saved.items(): slots[k]['active'] = v
            self.override = {}; self._ctx = ''; self._uctx = {k: v for k, v in self._uctx.items() if not str(v).startswith('drift:')}   # C363: drift keys never outlive their call
        return self._finish(done, recs, vals, d, F)
    def _finish(self, done, recs, vals, d, F):
        L = {f'{n.split()[0]}:{k[6:]}': NAME.get(x, 'OUT') for n, o in done.items() for k, x in o.items() if k.startswith('light_')}
        done = {n: ({k: v for k, v in o.items() if not k.startswith('light_')} | {'light_' + o['_light']: o['light_' + o['_light']]} if n.startswith('SV:') and '_light' in o else o) for n, o in done.items()}
        crash = [n.split()[0] for n, o in done.items() if 'CRASH' in o]
        na = set(WH.CFG['applies'].get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
        Ls = {k: v for k, v in L.items() if k not in na and not k.startswith('U65')}
        if crash: Ls.update({f'CRASH:{u}': 'OUT' for u in crash})
        Ld = SC.dedupe(Ls); score = SC.score(Ls)
        R = {}
        for n, o in done.items():
            if n.startswith('SV:') and '_res' in o: R[f"{n}:{o['_light']}"] = o['_res']; continue
            u = n.split()[0]; cond = u in GT.INTERNAL
            for k, x in o.items():
                if k.startswith('light_'):
                    r_ = RS.checked(RS.light_residual(k, recs.get(n, {}), self.tables, x, condition=cond), x)
                    if r_['kind'] == 'discrete':
                        cp = RS.companion(k[6:], o, x, cond)
                        if cp is not None: r_ = RS.checked(cp, x)
                    R[f'{u}:{k[6:]}'] = r_
        return dict(lights=L, scored=Ld, score=score, residuals=R, na=sorted(na), crash=crash, values=vals, dials=d)

def parity(cands=('quiver_onehost_lbu', 'quiver_onehost', 'quiver_onehost_bu', 'quiver_mirror')):
    """the gate before anything is replaced: the sieve's lights and score equal lungs.score at each candidate's fitted state of record"""
    C = Core(); out = {}
    for c in cands:
        try: st = json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{c}.json'))).get('state') or {}
        except Exception: st = {}
        s_old, L_old = LG.score(c, st); t0 = time.perf_counter(); e = C.evaluate(c, st); t1 = time.perf_counter() - t0
        diff = sorted(k for k in set(L_old) | set(e['scored']) if L_old.get(k) != e['scored'].get(k))
        # sign control: residual band vs light (pulls exact; bounds/conditions: IN iff margin <= 0)
        bad, kinds = [], {}
        for k, r in e['residuals'].items():
            kinds[r['kind']] = kinds.get(r['kind'], 0) + 1; lv = SCORE[e['lights'][k]]
            b = RS.band_of(r)
            if r['kind'] == 'pull' and b != lv: bad.append(f'{k} pull {r["pull"]:.3g} vs {e["lights"][k]}')
            if r['kind'] in ('bound', 'condition') and ((r['margin'] <= 0) != (lv == 0)): bad.append(f'{k} {r["kind"]} m={r["margin"]:.3g} vs {e["lights"][k]}')
        t0 = time.perf_counter(); C.evaluate(c, st); t2 = time.perf_counter() - t0
        out[c] = dict(score_old=s_old, score_new=e['score'], light_diffs=diff, sign_mismatch=bad, kinds=kinds, seconds_first=round(t1, 3), seconds_repeat=round(t2, 4),
                      discrete=sorted(k for k, r in e['residuals'].items() if r['kind'] == 'discrete'), attribution_fallback=sorted(k for k, r in e['residuals'].items() if r.get('note') == 'attribution'), crash=e['crash'])
    out['PASS'] = all(v['score_old'] == v['score_new'] and not v['light_diffs'] for k, v in out.items() if isinstance(v, dict))
    out['SIGN_PASS'] = all(not v['sign_mismatch'] for k, v in out.items() if isinstance(v, dict))
    return out

if __name__ == '__main__':
    P = parity(); print(json.dumps({k: (dict(v, discrete=len(v['discrete'])) if isinstance(v, dict) else v) for k, v in P.items()}, indent=1, default=str)[:6000])
    json.dump(P, open(os.path.join(HERE, 'cloud_runs', 'SIEVE_PARITY.json'), 'w'), indent=1, default=str)
