import json, math, sys, time, urllib.request, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from cubemind_app.core import tools
from cubemind_app.core.store import Store
from cubemind_app.core.engine import Engine
from cubemind_app.core.oncall import OnCall, call
from cubemind_app.core.toolkit import Toolkit
from cubemind_app.service import guard
from cubemind_app.launcher import App, DEFAULT_CONFIG

PACK = Path(__file__).resolve().parents[1] / 'core' / 'field_pack.json'

# ---- numbers
def test_function_known_value():           # E(rho,3/2) = 8.89274510040 (FIVE_RING design, gate S1)
    assert abs(tools.E32(0.5, math.sqrt(3) / 2) - 8.89274510040) < 1e-9
def test_every_tool_passes_on_its_sweep():
    for name, t in tools.TOOLS.items():
        for k in range(4): assert tools.run(name, t['sweep'](k))[2] == 'PASS', (name, k)
def test_void_when_fitter_and_tester_disagree():
    tools.TOOLS['_bad'] = {'fit': lambda: 1.0, 'test': lambda: 2.0, 'tol': 1e-6, 'sweep': lambda k: {}}
    try: assert tools.run('_bad', {})[2] == 'VOID'
    finally: tools.TOOLS.pop('_bad')

# ---- engine: runs itself, no model, survives a bad job
def test_engine_runs_itself_and_skips_bad_jobs(tmp_path):
    st = Store(tmp_path / 'a.sqlite'); e = Engine(st, None)
    st.add_job('no_such_tool', {}, source='test'); st.add_job('koide', {'me': 0.51099895, 'mmu': 105.6583755, 'mtau': 1776.93}, source='test')
    assert e.step() and e.step()
    assert not e.step()                      # queue empty -> it plans its own next sweep
    for _ in range(len(tools.TOOLS)): assert e.step()
    c = st.job_counts(); assert c.get('error') == 1 and c.get('PASS') == 1 + len(tools.TOOLS)
def test_user_jobs_go_before_auto_jobs(tmp_path):
    st = Store(tmp_path / 'a.sqlite'); st.add_job('koide', {}, source='auto'); j = st.add_job('zero_at_knots', {'knot': 'i'}, source='phone')
    assert st.next_job()['id'] == j
def test_crash_recovery_requeues(tmp_path):
    st = Store(tmp_path / 'a.sqlite'); st.add_job('zero_at_knots', {'knot': 'i'}); st.next_job(); st.requeue_running()
    assert st.next_job() is not None

# ---- on-call models: outside the loop, unloaded after use, failures recorded
def test_oncall_uses_role_model_and_unloads(tmp_path):
    seen = {}
    def post(url, body, timeout): seen.update(body, url=url); return {'response': 'hello'}
    st = Store(tmp_path / 'a.sqlite'); oc = OnCall(st, post=post); a = st.add_ask('language', 'say hello'); assert oc.step()
    r = st.asks()[0]; assert r['status'] == 'done' and r['answer'] == 'hello' and seen['keep_alive'] == 0 and seen['url'].startswith('http://127.0.0.1')
def test_oncall_failure_is_recorded_not_fatal(tmp_path):
    def post(url, body, timeout): raise OSError('connection refused')
    st = Store(tmp_path / 'a.sqlite'); oc = OnCall(st, post=post); st.add_ask('language', 'x'); st.add_ask('image', 'a cube'); oc.step(); oc.step()
    assert [a['status'] for a in st.asks()] == ['unavailable', 'unavailable']
def test_oncall_refuses_services_off_this_computer():
    try: call({'kind': 'http', 'url': 'http://example.com/gen'}, 'x', post=lambda *a: {}); assert False
    except RuntimeError as e: assert 'this computer' in str(e)

# ---- guard
def test_bind_rules():
    assert guard.bind_allowed('127.0.0.1') and guard.bind_allowed('100.101.102.103')
    for bad in ('0.0.0.0', '192.168.1.5', '8.8.8.8', '::', 'nonsense'): assert not guard.bind_allowed(bad)
def test_host_header_rules():
    assert guard.host_allowed('localhost:8765', ['localhost']) and guard.host_allowed('PC.tail1234.ts.net', ['pc.tail1234.ts.net'])
    assert not guard.host_allowed('evil.example:8765', ['localhost']) and not guard.host_allowed(None, ['localhost'])
def test_tokens_hashed_and_revocable(tmp_path):
    d = guard.Devices(tmp_path / 'd.json'); t = d.add('phone')
    assert t not in (tmp_path / 'd.json').read_text() and d.who(t) == 'phone' and d.who('wrong') is None
    assert guard.Devices(tmp_path / 'd.json').who(t) == 'phone' and d.revoke('phone') and d.who(t) is None
def test_forwarded_requests_need_a_token(tmp_path):
    d = guard.Devices(tmp_path / 'd.json'); hosts = ['localhost', '127.0.0.1', 'pc.tail1234.ts.net']
    assert guard.authorise('127.0.0.1', 'localhost:8765', ['Host'], None, d, hosts)[0]
    assert not guard.authorise('127.0.0.1', 'pc.tail1234.ts.net', ['Host'], None, d, hosts)[0]            # came through the tailnet name
    assert not guard.authorise('127.0.0.1', 'localhost:8765', ['Host', 'X-Forwarded-For'], None, d, hosts)[0]
    t = d.add('phone'); assert guard.authorise('100.64.1.2', 'pc.tail1234.ts.net', ['Host'], t, d, hosts)[:2] == (True, 'phone')

# ---- toolkit
def test_toolkit_loads_and_orders():
    k = Toolkit(PACK); s = k.summary(); assert s['items'] >= 50 and s['with_tool'] >= 8
    pre = k.prerequisites('inf.r'); assert pre.index('fn.e32') < pre.index('pot.form') < pre.index('pot.plateau')
def test_toolkit_blocks_building_on_failed_steps():
    k = Toolkit(PACK); ok, bad = k.usable('inf.r'); assert not ok and 'hold.plateau' in bad and 'pot.form' in bad
    assert k.usable('fn.invariance')[0]
def test_toolkit_rechecks_every_item_that_has_a_tool():
    res = Toolkit(PACK).check_all(); assert len(res) >= 4 and all(r['verdict'] == 'PASS' for r in res)
def test_toolkit_quiz_and_grade():
    k = Toolkit(PACK); qs = k.quiz(50, seed=1); assert len(qs) >= 30
    for q in qs:
        it = k.get(q['id']); right = it['status'] if q['kind'] == 'standing' else it['value']
        assert k.grade(q, right) and not k.grade(q, 'DERIVED-ISH' if q['kind'] == 'standing' else it['value'] * 3 + 1)
def test_toolkit_lesson_names_what_is_not_solid():
    t = Toolkit(PACK).lesson('inf.r'); assert 'CONDITIONAL' in t and 'FAIL' in t and 'Source:' in t
def test_toolkit_rejects_circular_packs(tmp_path):
    p = tmp_path / 'p.json'; p.write_text(json.dumps({'items': [{'id': 'a', 'section': 's', 'title': 'a', 'statement': '', 'status': 'OPEN', 'needs': ['b']},
                                                                 {'id': 'b', 'section': 's', 'title': 'b', 'statement': '', 'status': 'OPEN', 'needs': ['a']}]}))
    try: Toolkit(p); assert False
    except ValueError: pass

# ---- the whole program, end to end on this machine
def _req(port, path, body=None, token=None, host=None):
    h = {'Content-Type': 'application/json'}
    if token: h['Authorization'] = 'Bearer ' + token
    if host: h['Host'] = host
    r = urllib.request.Request(f'http://127.0.0.1:{port}{path}', data=json.dumps(body).encode() if body is not None else None, headers=h)
    try:
        with urllib.request.urlopen(r, timeout=10) as f: return f.status, f.read()
    except urllib.error.HTTPError as e: return e.code, e.read()

def test_end_to_end(tmp_path):
    cfg = dict(DEFAULT_CONFIG, open_browser=False, allowed_hosts=['localhost', '127.0.0.1', 'pc.tail1234.ts.net'])
    app = App(tmp_path, cfg, post=lambda url, body, timeout: {'response': 'four'}); port = app.serve()
    try:
        assert _req(port, '/')[0] == 200 and b'CubeMind' in _req(port, '/')[1]
        assert _req(port, '/api/status', host='evil.example')[0] in (401, 403)
        assert _req(port, '/api/status', host='pc.tail1234.ts.net')[0] == 401               # phone without a token
        tok = app.devices.add('phone'); code, body = _req(port, '/api/status', token=tok, host='pc.tail1234.ts.net')
        assert code == 200 and json.loads(body)['who'] == 'phone' and json.loads(body)['toolkit']['items'] >= 20
        assert _req(port, '/api/job', {'tool': 'rm -rf', 'args': {}})[0] == 400
        assert _req(port, '/api/job', {'tool': 'zero_at_knots', 'args': {'knot': 'rho'}})[0] == 200
        assert _req(port, '/api/ask', {'role': 'language', 'prompt': 'what is two plus two'})[0] == 200
        aid = app.store.add_approval('install', 'pip install sympy'); assert not app.store.is_approved(aid)
        assert json.loads(_req(port, '/api/approve', {'id': aid, 'yes': True}, token=tok, host='pc.tail1234.ts.net')[1])['changed'] and app.store.is_approved(aid)
        assert not json.loads(_req(port, '/api/approve', {'id': aid, 'yes': False})[1])['changed']   # a decision cannot be flipped
        t0 = time.time()
        while time.time() - t0 < 20:
            st = json.loads(_req(port, '/api/status')[1]); asks = json.loads(_req(port, '/api/asks')[1])['asks']
            if st['counts'].get('PASS', 0) >= 5 and asks and asks[0]['status'] == 'done': break
            time.sleep(0.3)
        assert st['counts'].get('PASS', 0) >= 5 and asks[0]['answer'] == 'four'
        assert app.ledger.stats() is not None
    finally: app.stop()

def test_supervisor_restarts_a_dead_loop(tmp_path):
    app = App(tmp_path, dict(DEFAULT_CONFIG, open_browser=False))
    try:
        app.engine.stop_flag.set(); app.engine.join(5); assert not app.engine.is_alive()
        app.watch_once(); assert app.engine.is_alive() and app.restarts['engine'] == 1 and app.health()['loop'] == 'running'
    finally: app.stop()

def test_refuses_public_listen(tmp_path):
    app = App(tmp_path, dict(DEFAULT_CONFIG, open_browser=False, listen=['0.0.0.0']))
    try:
        try: app.serve(); assert False
        except ValueError as e: assert 'refusing' in str(e)
    finally: app.stop()

# ---- chat with look-up first, learning questions, trajectory, private-network sign-in
def test_chat_prompt_carries_records_status_and_rules(tmp_path):
    seen = {}
    def post(url, body, timeout): seen.update(body); return {'response': 'r is conditional'}
    st = Store(tmp_path / 'a.sqlite'); oc = OnCall(st, post=post, toolkit=Toolkit(PACK), status=lambda: {'loop': 'running'}, get=lambda u: {'models': []})
    st.add_ask('language', 'what is the tensor ratio r and can I build on it?'); oc.step()
    p = seen['prompt']; assert 'RECORDS:' in p and 'Tensor-to-scalar ratio' in p and 'CONDITIONAL' in p and 'STATUS NOW' in p and 'never from memory' in p
    st.add_ask('language', 'and the plateau?'); oc.step(); assert 'EARLIER' in seen['prompt']

def test_learning_question_is_asked_graded_and_kept_out_of_chat(tmp_path):
    k = Toolkit(PACK); st = Store(tmp_path / 'a.sqlite'); e = Engine(st, None, toolkit=k, learn_every_min=1, autoplan=False)
    e.housekeeping(); a = st.asks()[0]; q = json.loads(a['meta'])['quiz']; it = k.get(q['id'])
    right = str(it['status'] if q['kind'] == 'standing' else it['value'])
    oc = OnCall(st, post=lambda u, b, t: {'response': 'I think the answer is\n' + right}, toolkit=k, get=lambda u: {'models': []}); oc.step()
    s = st.score_summary(); assert sum(r['n'] for r in s) == 1 and sum(r['good'] for r in s) == 1
    assert st.asks(chat_only=True) == [] and e.store.open_quiz() == 0
    e.housekeeping(); assert len(st.asks()) == 1          # not yet time for the next one

def test_trajectory_line_written(tmp_path):
    st = Store(tmp_path / 'a.sqlite'); e = Engine(st, None, toolkit=Toolkit(PACK)); e.step()
    for _ in range(6): e.step()
    e._last_traj = 0; e.housekeeping(); t = st.trajectory()
    assert len(t) == 1 and t[0]['items'] >= 20 and t[0]['checks'] >= 4 and t[0]['pass_share'] == 1.0

def test_model_check_reports_missing_and_unreachable(tmp_path):
    st = Store(tmp_path / 'a.sqlite')
    oc = OnCall(st, get=lambda u: {'models': [{'name': 'qwen3:14b'}]}); m = oc.check_models()
    assert m['reachable'] and 'language' in m['present'] and 'coder' in m['missing']
    def down(u): raise OSError('refused')
    assert OnCall(st, get=down).check_models()['reachable'] is False

def test_private_network_sign_in(tmp_path):
    d = guard.Devices(tmp_path / 'd.json'); hosts = ['localhost', 'pc.tail1234.ts.net']; ok = ['danny@example.com']
    A = lambda ip, hm: guard.authorise(ip, 'pc.tail1234.ts.net', list(hm), None, d, hosts, header_map=hm, allowed_logins=ok)
    assert A('127.0.0.1', {'tailscale-user-login': 'Danny@Example.com'})[:2] == (True, 'danny@example.com')
    assert not A('127.0.0.1', {'tailscale-user-login': 'someone@else.com'})[0]          # not on the list
    assert not A('100.64.1.2', {'tailscale-user-login': 'danny@example.com'})[0]        # header not from this computer's forwarder
    assert not guard.authorise('127.0.0.1', 'pc.tail1234.ts.net', [], None, d, hosts, header_map={'tailscale-user-login': 'danny@example.com'}, allowed_logins=[])[0]

def test_plan_view_and_settings_reload(tmp_path):
    cfg = dict(DEFAULT_CONFIG, open_browser=False); (tmp_path / 'config.json').write_text(json.dumps(cfg))
    app = App(tmp_path, None, post=lambda u, b, t: {'response': 'ok'}); port = app.serve()
    try:
        d = json.loads(_req(port, '/api/plan')[1])
        assert len(d['steps']) >= 10 and d['goal'] and any(o['status'] == 'FAIL' for o in d['open_items']) and 'language' in d['roles']
        assert _req(port, '/api/status', host='pc.tail9.ts.net')[0] in (401, 403)
        new = dict(cfg, allowed_hosts=['localhost', '127.0.0.1', 'pc.tail9.ts.net'], roles={'language': {'kind': 'ollama', 'model': 'qwen3:8b'}}, learn_every_min=5)
        time.sleep(0.05); (tmp_path / 'config.json').write_text(json.dumps(new)); import os; os.utime(tmp_path / 'config.json', (time.time() + 5, time.time() + 5))
        assert app.reload_settings() and app.oncall.roles['language']['model'] == 'qwen3:8b' and app.engine.learn_every == 300
        assert _req(port, '/api/status', host='pc.tail9.ts.net')[0] == 401        # host now known; still needs a token or sign-in
        assert json.loads(_req(port, '/api/plan')[1])['roles']['language'] == 'qwen3:8b'
    finally: app.stop()

def test_home_screen_files_are_served_without_data(tmp_path):
    app = App(tmp_path, dict(DEFAULT_CONFIG, open_browser=False)); port = app.serve()
    try:
        c, b = _req(port, '/manifest.webmanifest'); assert c == 200 and json.loads(b)['display'] == 'standalone'
        c, b = _req(port, '/icon.svg'); assert c == 200 and b.startswith(b'<svg')
        assert b'manifest.webmanifest' in _req(port, '/')[1]
        assert _req(port, '/manifest.webmanifest', host='evil.example')[0] == 403
    finally: app.stop()

def test_learning_goes_where_progress_is(tmp_path):
    k = Toolkit(PACK); st = Store(tmp_path / 'a.sqlite'); e = Engine(st, None, toolkit=k, learn_every_min=1, autoplan=False)
    first = {k.get(e.choose_question(i)['id'])['section'] for i in range(40)}
    assert len(first) >= 5                                  # unseen subsets are explored first
    for sec in k.sections():                                # flat history everywhere ...
        for _ in range(12): st.add_score('x', sec, 'standing', 1, 'm')
    for _ in range(6): st.add_score('x', 'forces', 'standing', 0, 'm')   # ... except a subset that just got worse
    p = st.section_progress(); assert p['forces']['progress'] < 0 and p['geometry']['progress'] == 0
    picks = [k.get(e.choose_question(1000 + i)['id'])['section'] for i in range(300)]
    assert picks.count('forces') > 3 * (300 / len(k.sections())) * 0.5   # chosen far more often than an even share

def test_install_runs_only_after_yes_and_only_once(tmp_path):
    from cubemind_app.core.actions import Actions, propose_install
    st = Store(tmp_path / 'a.sqlite'); ran = []
    act = Actions(st, runner=lambda p: (ran.append(p), (0, 'ok'))[1])
    try: propose_install(st, 'evil-package', 'x'); assert False
    except ValueError: pass
    aid = propose_install(st, 'sympy', 'check derivations'); bid = propose_install(st, 'networkx', 'web')
    assert not act.step() and ran == []                              # nothing approved yet
    st.decide(bid, False, 'phone'); assert not act.step() and ran == []   # declined never runs
    st.decide(aid, True, 'phone'); assert act.step() and ran == ['sympy']
    assert not act.step() and ran == ['sympy']                       # runs once
    r = [x for x in st.approvals_with_outcome() if x['id'] == aid][0]; assert r['outcome'] == 'done'

def test_quiz_alternates_memory_and_open_record(tmp_path):
    k = Toolkit(PACK); st = Store(tmp_path / 'a.sqlite'); e = Engine(st, None, toolkit=k, learn_every_min=1, autoplan=False)
    oc = OnCall(st, post=lambda u, b, t: {'response': 'COMPUTED'}, toolkit=k, get=lambda u: {'models': []})
    modes = set()
    for i in range(4):
        e._last_learn = 0; e.housekeeping(); a = st.asks()[0]; m = json.loads(a['meta'])['mode']; modes.add(m)
        assert ('RECORD:' in a['prompt']) == (m == 'open'); oc.step()
        import time as _t; _t.sleep(0.01)
    assert sum(v['n'] for v in st.mode_summary().values()) == 4

def test_formula_finder_recovers_known_form_and_rejects_bad_fit():
    import math
    from cubemind_app.core import discover
    r = discover.discover('E32 far out (x = 0)')
    assert r['accepted'] and {r['a'], r['b']} == {1.5, -0.5}
    c = {r['a']: r['c1'], r['b']: r['c2']}
    assert abs(c[1.5] - 2 * 1.2020569031595942) < 1e-5 and abs(c[-0.5] - 4 * math.pi ** 2 / 6) < 1e-4
    assert not discover.discover('potential far out (x = 0)')['accepted']     # two powers cannot carry the higher terms: rejected, not forced

def test_tuner_keeps_only_safe_faster_settings(tmp_path):
    from cubemind_app.core import tuner
    st = Store(tmp_path / 'a.sqlite'); before = dict(tools.SETTINGS)
    try:
        tu = tuner.Tuner(st); assert tu.reference_ok
        tu.step(); vs = st.versions(50); assert vs and all(v['testers_pass'] and v['matches_reference'] for v in vs if v['kept'])
        tools.SETTINGS.update({'E32_nmax': 2})                       # a setting far too coarse ...
        ok, out, _ = tuner._measure()
        bad = any(abs(out[k] - r) > 1e-9 * max(1, abs(r)) for k, r in tu.reference.items())
        assert bad                                                   # ... is caught by the frozen reference
    finally:
        tools.SETTINGS.clear(); tools.SETTINGS.update(before)

def test_pictures_are_drawn_from_numbers():
    from cubemind_app.core import pictures
    s = pictures.field_svg(); assert s.startswith('<svg') and s.count('<rect') > 100 and 'rho' in s
    t = pictures.trajectory_svg([{'day': '2026-11-28', 'checks': 10, 'pass_share': 0.9}, {'day': '2026-11-29', 'checks': 12, 'pass_share': 1.0}])
    assert '<polyline' in t

def test_prompt_sets_context_and_keeps_mistake_notebook(tmp_path):
    from cubemind_app.core import oncall
    from cubemind_app.core.toolkit import Toolkit
    tk = Toolkit(PACK); st = Store(tmp_path / 'a.sqlite'); sent = {}
    o = oncall.OnCall(st, toolkit=tk, status=lambda: {})
    hits = tk.search('plateau coefficient', 3); assert hits
    st.add_score(hits[0], tk.get(hits[0])['section'], 'number', False, 'm')
    p = o.build_prompt('plateau coefficient'); assert 'CAREFUL' in p and hits[0] in p and p.rstrip().endswith('do not know.')
    oncall.call({'kind': 'ollama', 'model': 'x'}, 'hi', post=lambda u, b, t: sent.update(b) or {'response': 'ok'})
    assert sent['options']['num_ctx'] == 8192

def test_pattern_first_catalog(tmp_path):
    from cubemind_app.core.toolkit import Toolkit
    from cubemind_app.core.geometry import Catalog, address
    from cubemind_app.core import oncall
    tk = Toolkit(PACK); st = Store(tmp_path / 'a.sqlite'); c = Catalog(tk, st)
    assert st.catalog_count() == len(tk.items) and st.log_catalog(c.rows) == 0          # logged once; unchanged items not re-logged
    hits, a, toks = c.pattern_first('how do we build the container to hold the volume')
    assert a['layer'] == 'container' and hits and all(h.startswith('hold.') for h in hits)
    assert address('the knot rho')['anchor'] == 'rho'
    o = oncall.OnCall(st, toolkit=tk, status=lambda: {}); o.catalog = c
    p = o.build_prompt('lens on inflation tilt'); assert p.startswith(oncall.RULES) and 'OUR PATTERN FIRST' in p and o.last_lookup['hits'][0].startswith('inf.')

def test_backup_copies_records_key_and_keeps_seven(tmp_path):
    from cubemind_app.core import backup
    home = tmp_path / 'h'; home.mkdir(); st = Store(home / 'cubemind.sqlite'); st.add_job('koide', {})
    (home / 'owner.key').write_text('k'); dest = tmp_path / 'b'
    for d in range(9): (dest / f'2026-01-0{d + 1}' if d < 9 else dest).mkdir(parents=True, exist_ok=True)
    r = backup.run(home, dest); day = Path(r['folder'])
    assert (day / 'owner.key').read_text() == 'k' and 'cubemind.sqlite' in r['copied']
    import sqlite3; assert sqlite3.connect(str(day / 'cubemind.sqlite')).execute('select count(*) from jobs').fetchone()[0] == 1
    assert len([p for p in dest.iterdir() if p.is_dir()]) == 7
    assert 'free_gb' in backup.disk(home)

def test_research_job_lock_first_one_run_fixed_rule(tmp_path):
    import hashlib
    from cubemind_app.core import research
    st = Store(tmp_path / 'a.sqlite'); f = tmp_path / 'job'; f.mkdir()
    (f / 'PREREG.md').write_text('pass if x within 1 of 3'); sha = hashlib.sha256((f / 'PREREG.md').read_bytes()).hexdigest()
    (f / 'run.py').write_text('import json; print("working"); print(json.dumps({"x": 3.2, "deep": {"y": 5}}))')
    job = {'name': 't1', 'lock_sha256': sha, 'timeout_min': 1, 'pass': [{'key': 'x', 'op': '<=', 'value': 4}, {'key': 'deep.y', 'op': '==', 'value': 5}]}
    (f / 'job.json').write_text(json.dumps(job))
    research.run_job(f, st); r = st.research(5); assert r[0]['verdict'] == 'PASS'
    assert research.run_job(f, st) is None and st.research_attempts('t1') == 1          # never rerun
    job['rerun'] = 1; (f / 'job.json').write_text(json.dumps(job)); research.run_job(f, st)
    assert st.research(1)[0]['verdict'] == 'REFUSED'                                     # rerun without DEVIATIONS
    g = tmp_path / 'job2'; g.mkdir(); (g / 'PREREG.md').write_text('changed'); (g / 'run.py').write_text('print(1)')
    (g / 'job.json').write_text(json.dumps(dict(job, name='t2', rerun=0))); research.run_job(g, st)
    assert st.research(1)[0]['verdict'] == 'REFUSED'                                     # lock changed
    assert research.judge({'x': 9}, job['pass'])[0] == 'FAIL'                            # missing key fails, never skipped

def test_chat_numbers_traced_to_records():
    from cubemind_app.core.oncall import check_numbers
    src = 'Plateau coefficient 7.2983 (DERIVED). r = 0.0035. In 2026 there were 3 knots.'
    assert check_numbers('It is 7.298, and r is 0.0035, as of 2026; 3 knots.', src)['ok']
    c = check_numbers('It is 7.4512 and n_s is 0.9649.', src); assert not c['ok'] and '7.4512' in c['unsupported'] and '0.9649' in c['unsupported']

def test_outer_miner_files_leads_on_open_items(tmp_path):
    from cubemind_app.core.toolkit import Toolkit
    from cubemind_app.core.geometry import Catalog
    from cubemind_app.core import outer
    tk = Toolkit(PACK); st = Store(tmp_path / 'a.sqlite'); c = Catalog(tk, st); urls = []
    feed = ('<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2611.00001v1</id><title>Racetrack stabilisation of the volume modulus</title>'
            '<summary>We hold the volume with a racetrack and a plateau potential; dark energy carrier late thread.</summary><published>2026-11-20T00:00:00Z</published></entry></feed>')
    m = outer.Miner(st, tk, c, get=lambda u: urls.append(u) or feed)
    for _ in range(len(m.open_items())): m.step()
    assert urls and 'export.arxiv.org' in urls[0] and m.open_items() and st.papers()

def test_reused_engine_parts():
    from cubemind_app.core import referee
    ufe = [n for n in tools.TOOLS if n.startswith('ufe_')]; assert len(ufe) == 7
    assert all(tools.run(n, tools.TOOLS[n]['sweep'](3))[2] == 'PASS' for n in ufe)
    good = tools.TOOLS['ufe_growth']; bad = dict(good, fit=lambda **a: good['fit'](**a) * 1.05)   # a wrong formula is caught
    tools.TOOLS['_bad'] = bad
    try: assert tools.run('_bad', good['sweep'](1))[2] == 'VOID'
    finally: del tools.TOOLS['_bad']
    assert all(v[0] for v in referee.c7_benchmarks().values())
    assert not referee.c5_lint('This proves the theory.')[0]
