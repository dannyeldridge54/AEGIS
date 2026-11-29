"""One SQLite file for the whole app: jobs (numeric work), asks (on-call model requests), approvals (things waiting for Danny's yes)."""
import json, sqlite3, threading, time
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY, tool TEXT NOT NULL, args TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
  created REAL NOT NULL, finished REAL, fit REAL, test REAL, verdict TEXT, record TEXT, error TEXT, source TEXT DEFAULT 'auto');
CREATE TABLE IF NOT EXISTS asks(id INTEGER PRIMARY KEY, role TEXT NOT NULL, prompt TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
  created REAL NOT NULL, finished REAL, answer TEXT, model TEXT, error TEXT, meta TEXT);
CREATE TABLE IF NOT EXISTS scores(id INTEGER PRIMARY KEY, created REAL NOT NULL, item TEXT NOT NULL, section TEXT, kind TEXT, correct INTEGER NOT NULL, model TEXT, mode TEXT DEFAULT 'closed');
CREATE TABLE IF NOT EXISTS research(id INTEGER PRIMARY KEY, created REAL NOT NULL, name TEXT NOT NULL, attempt INTEGER NOT NULL, verdict TEXT NOT NULL, why TEXT, result TEXT, checks TEXT);
CREATE TABLE IF NOT EXISTS papers(id INTEGER PRIMARY KEY, created REAL NOT NULL, item TEXT NOT NULL, arxiv TEXT NOT NULL, title TEXT, published TEXT, summary TEXT, address TEXT, geo INTEGER, tok INTEGER, UNIQUE(item, arxiv));
CREATE TABLE IF NOT EXISTS catalog(item TEXT PRIMARY KEY, sha TEXT NOT NULL, address TEXT NOT NULL, tokens TEXT NOT NULL, logged REAL NOT NULL);
CREATE TABLE IF NOT EXISTS trajectory(day TEXT PRIMARY KEY, created REAL NOT NULL, line TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS approvals(id INTEGER PRIMARY KEY, kind TEXT NOT NULL, detail TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'waiting',
  created REAL NOT NULL, decided REAL, decided_by TEXT);
CREATE TABLE IF NOT EXISTS action_log(approval INTEGER PRIMARY KEY, created REAL NOT NULL, outcome TEXT NOT NULL, output TEXT);
CREATE TABLE IF NOT EXISTS discoveries(id INTEGER PRIMARY KEY, created REAL NOT NULL, target TEXT, formula TEXT, held_err REAL, train_err REAL, accepted INTEGER, known TEXT);
CREATE TABLE IF NOT EXISTS versions(id INTEGER PRIMARY KEY, created REAL NOT NULL, settings TEXT NOT NULL, seconds REAL, seconds_before REAL, testers_pass INTEGER, matches_reference INTEGER, kept INTEGER);
CREATE INDEX IF NOT EXISTS j_s ON jobs(status); CREATE INDEX IF NOT EXISTS a_s ON asks(status);
"""

class Store:
    def __init__(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(str(path), check_same_thread=False, isolation_level=None)
        self._db.row_factory = sqlite3.Row
        self._lock = threading.Lock()
        with self._lock:
            self._db.execute('PRAGMA journal_mode=WAL'); self._db.executescript(SCHEMA)
            cols = {r[1] for r in self._db.execute('PRAGMA table_info(scores)')}
            if 'mode' not in cols: self._db.execute("ALTER TABLE scores ADD COLUMN mode TEXT DEFAULT 'closed'")
            if 'checked' not in {r[1] for r in self._db.execute('PRAGMA table_info(asks)')}: self._db.execute('ALTER TABLE asks ADD COLUMN checked TEXT')

    def _x(self, sql, args=()):
        with self._lock: return self._db.execute(sql, args)
    def _rows(self, sql, args=()):
        with self._lock: return [dict(r) for r in self._db.execute(sql, args).fetchall()]

    # jobs
    def add_job(self, tool, args, source='auto'):
        return self._x('INSERT INTO jobs(tool,args,created,source) VALUES(?,?,?,?)', (tool, json.dumps(args, sort_keys=True), time.time(), source)).lastrowid
    def next_job(self):
        with self._lock:
            r = self._db.execute("SELECT * FROM jobs WHERE status='queued' ORDER BY (source='auto'), id LIMIT 1").fetchone()
            if r is None: return None
            self._db.execute("UPDATE jobs SET status='running' WHERE id=?", (r['id'],)); return dict(r)
    def finish_job(self, jid, **kw):
        kw['finished'] = time.time(); kw.setdefault('status', 'done')
        self._x('UPDATE jobs SET ' + ','.join(k + '=?' for k in kw) + ' WHERE id=?', (*kw.values(), jid))
    def requeue_running(self):  # after a crash: nothing is lost, running jobs go back in the queue
        self._x("UPDATE jobs SET status='queued' WHERE status='running'"); self._x("UPDATE asks SET status='queued' WHERE status='running'")
    def jobs(self, limit=30): return self._rows('SELECT * FROM jobs ORDER BY id DESC LIMIT ?', (limit,))
    def job_counts(self):
        c = {r['k']: r['n'] for r in self._rows("SELECT COALESCE(verdict,status) k, COUNT(*) n FROM jobs GROUP BY k")}
        return c

    # asks (on-call models, never part of the numeric loop)
    def add_ask(self, role, prompt, meta=None):
        return self._x('INSERT INTO asks(role,prompt,created,meta) VALUES(?,?,?,?)', (role, prompt, time.time(), json.dumps(meta) if meta else None)).lastrowid
    def next_ask(self):
        with self._lock:
            r = self._db.execute("SELECT * FROM asks WHERE status='queued' ORDER BY id LIMIT 1").fetchone()
            if r is None: return None
            self._db.execute("UPDATE asks SET status='running' WHERE id=?", (r['id'],)); return dict(r)
    def finish_ask(self, aid, **kw):
        kw['finished'] = time.time(); kw.setdefault('status', 'done')
        self._x('UPDATE asks SET ' + ','.join(k + '=?' for k in kw) + ' WHERE id=?', (*kw.values(), aid))
    def asks(self, limit=20, chat_only=False):
        return self._rows('SELECT * FROM asks ' + ('WHERE meta IS NULL ' if chat_only else '') + 'ORDER BY id DESC LIMIT ?', (limit,))
    def recent_turns(self, n=3):
        r = self._rows("SELECT prompt, answer FROM asks WHERE meta IS NULL AND status='done' AND role='language' ORDER BY id DESC LIMIT ?", (n,)); return r[::-1]
    def open_quiz(self): return self._rows("SELECT COUNT(*) n FROM asks WHERE meta IS NOT NULL AND status IN ('queued','running')")[0]['n']

    # scores (how the on-call model does on the toolkit's quizzes) and the daily trajectory line
    def add_score(self, item, section, kind, correct, model, mode='closed'):
        self._x('INSERT INTO scores(created,item,section,kind,correct,model,mode) VALUES(?,?,?,?,?,?,?)', (time.time(), item, section, kind, int(bool(correct)), model, mode))
    def add_research(self, name, attempt, verdict, why, result, checks):
        return self._x('INSERT INTO research(created,name,attempt,verdict,why,result,checks) VALUES(?,?,?,?,?,?,?)',
                       (time.time(), name, attempt, verdict, why, json.dumps(result, default=str), json.dumps(checks, default=str))).lastrowid
    def research_attempts(self, name): return self._rows('SELECT COUNT(*) n FROM research WHERE name=?', (name,))[0]['n']
    def research(self, n=10):
        return [dict(r, checks=json.loads(r['checks'] or '[]')) for r in self._rows('SELECT id,created,name,attempt,verdict,why,checks FROM research ORDER BY id DESC LIMIT ?', (n,))]
    def add_paper(self, item, p, addr, geo, tok):
        self._x('INSERT OR IGNORE INTO papers(created,item,arxiv,title,published,summary,address,geo,tok) VALUES(?,?,?,?,?,?,?,?,?)',
                (time.time(), item, p['arxiv'], p['title'], p['published'], p['summary'], json.dumps(addr), geo, tok))
    def papers(self, n=12): return self._rows('SELECT item,arxiv,title,published,geo,tok,created FROM papers ORDER BY id DESC LIMIT ?', (n,))
    def log_catalog(self, rows):
        """Hash + geometry + token log of every toolkit item; a row is rewritten only when the item's content hash changed."""
        old = {r['item']: r['sha'] for r in self._rows('SELECT item, sha FROM catalog')}; n = 0
        for i, r in rows.items():
            if old.get(i) != r['sha']:
                self._x('INSERT OR REPLACE INTO catalog(item,sha,address,tokens,logged) VALUES(?,?,?,?,?)', (i, r['sha'], json.dumps(r['address']), json.dumps(r['tokens']), time.time())); n += 1
        return n
    def catalog_count(self): return self._rows('SELECT COUNT(*) n FROM catalog')[0]['n']
    def missed(self, items):
        """Of these toolkit items, which did the model get wrong the last time it was quizzed on them?"""
        out = []
        for i in items:
            r = self._rows('SELECT correct FROM scores WHERE item=? ORDER BY id DESC LIMIT 1', (i,))
            if r and not r[0]['correct']: out.append(i)
        return out
    def mode_summary(self):
        return {r['mode']: {'n': r['n'], 'good': r['good'] or 0} for r in self._rows('SELECT mode, COUNT(*) n, SUM(correct) AS good FROM scores GROUP BY mode')}
    def score_summary(self):
        return self._rows('SELECT section, COUNT(*) n, SUM(correct) AS good FROM scores GROUP BY section ORDER BY section')
    def section_progress(self, window=6):
        """Per subset: recent success rate, the one before it, and their difference (learning progress)."""
        out = {}
        for r in self._rows('SELECT section, correct FROM scores ORDER BY id'):
            out.setdefault(r['section'], []).append(r['correct'])
        res = {}
        for sec, xs in out.items():
            new, old = xs[-window:], xs[-2 * window:-window]
            a = sum(new) / len(new); b = (sum(old) / len(old)) if old else None
            res[sec] = {'n': len(xs), 'recent': round(a, 3), 'before': None if b is None else round(b, 3), 'progress': None if b is None else round(a - b, 3)}
        return res
    def add_discovery(self, r):
        self._x('INSERT INTO discoveries(created,target,formula,held_err,train_err,accepted,known) VALUES(?,?,?,?,?,?,?)',
                (time.time(), r['target'], r['formula'], r['held_err'], r['train_err'], int(r['accepted']), r['known']))
    def discoveries(self, limit=10): return self._rows('SELECT * FROM discoveries ORDER BY id DESC LIMIT ?', (limit,))
    def add_version(self, settings, secs, secs_before, testers_pass, match, kept):
        self._x('INSERT INTO versions(created,settings,seconds,seconds_before,testers_pass,matches_reference,kept) VALUES(?,?,?,?,?,?,?)',
                (time.time(), settings, secs, secs_before, int(testers_pass), int(match), int(kept)))
    def version_tried(self, settings): return bool(self._rows('SELECT 1 FROM versions WHERE settings=?', (settings,)))
    def versions(self, limit=12): return self._rows('SELECT * FROM versions ORDER BY id DESC LIMIT ?', (limit,))
    def set_trajectory(self, day, line):
        self._x('INSERT INTO trajectory(day,created,line) VALUES(?,?,?) ON CONFLICT(day) DO UPDATE SET created=excluded.created, line=excluded.line', (day, time.time(), json.dumps(line)))
    def trajectory(self, limit=14):
        return [dict(day=r['day'], **json.loads(r['line'])) for r in self._rows('SELECT * FROM trajectory ORDER BY day DESC LIMIT ?', (limit,))]
    def job_stats(self, since):
        r = self._rows("SELECT COUNT(*) n, SUM(verdict='PASS') p, AVG(finished-created) t FROM jobs WHERE finished>=? AND verdict IS NOT NULL", (since,))[0]
        return {'checks': r['n'] or 0, 'pass_share': round((r['p'] or 0) / r['n'], 4) if r['n'] else None, 'mean_seconds': round(r['t'], 4) if r['t'] is not None else None}

    # approvals
    def add_approval(self, kind, detail): return self._x('INSERT INTO approvals(kind,detail,created) VALUES(?,?,?)', (kind, detail, time.time())).lastrowid
    def decide(self, aid, yes, who):
        cur = self._x("UPDATE approvals SET status=?, decided=?, decided_by=? WHERE id=? AND status='waiting'",
                      ('approved' if yes else 'declined', time.time(), who, aid))
        return cur.rowcount == 1
    def approvals(self, limit=50): return self._rows('SELECT * FROM approvals ORDER BY (status!="waiting"), id DESC LIMIT ?', (limit,))
    def action_done(self, aid): return bool(self._rows('SELECT 1 FROM action_log WHERE approval=?', (aid,)))
    def record_action(self, aid, outcome, output):
        self._x('INSERT OR IGNORE INTO action_log(approval,created,outcome,output) VALUES(?,?,?,?)', (aid, time.time(), outcome, (output or '')[-3000:]))
    def approvals_with_outcome(self, limit=50):
        rows = self.approvals(limit); log = {r['approval']: r for r in self._rows('SELECT * FROM action_log')}
        for r in rows:
            l = log.get(r['id']); r['outcome'] = l['outcome'] if l else None; r['output'] = l['output'][-600:] if l else None
        return rows
    def is_approved(self, aid):
        r = self._rows('SELECT status FROM approvals WHERE id=?', (aid,)); return bool(r) and r[0]['status'] == 'approved'
