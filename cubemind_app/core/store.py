"""One SQLite file for the whole app: jobs (numeric work), asks (on-call model requests), approvals (things waiting for Danny's yes)."""
import json, sqlite3, threading, time
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY, tool TEXT NOT NULL, args TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
  created REAL NOT NULL, finished REAL, fit REAL, test REAL, verdict TEXT, record TEXT, error TEXT, source TEXT DEFAULT 'auto');
CREATE TABLE IF NOT EXISTS asks(id INTEGER PRIMARY KEY, role TEXT NOT NULL, prompt TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued',
  created REAL NOT NULL, finished REAL, answer TEXT, model TEXT, error TEXT);
CREATE TABLE IF NOT EXISTS approvals(id INTEGER PRIMARY KEY, kind TEXT NOT NULL, detail TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'waiting',
  created REAL NOT NULL, decided REAL, decided_by TEXT);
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
    def add_ask(self, role, prompt): return self._x('INSERT INTO asks(role,prompt,created) VALUES(?,?,?)', (role, prompt, time.time())).lastrowid
    def next_ask(self):
        with self._lock:
            r = self._db.execute("SELECT * FROM asks WHERE status='queued' ORDER BY id LIMIT 1").fetchone()
            if r is None: return None
            self._db.execute("UPDATE asks SET status='running' WHERE id=?", (r['id'],)); return dict(r)
    def finish_ask(self, aid, **kw):
        kw['finished'] = time.time(); kw.setdefault('status', 'done')
        self._x('UPDATE asks SET ' + ','.join(k + '=?' for k in kw) + ' WHERE id=?', (*kw.values(), aid))
    def asks(self, limit=20): return self._rows('SELECT * FROM asks ORDER BY id DESC LIMIT ?', (limit,))

    # approvals
    def add_approval(self, kind, detail): return self._x('INSERT INTO approvals(kind,detail,created) VALUES(?,?,?)', (kind, detail, time.time())).lastrowid
    def decide(self, aid, yes, who):
        cur = self._x("UPDATE approvals SET status=?, decided=?, decided_by=? WHERE id=? AND status='waiting'",
                      ('approved' if yes else 'declined', time.time(), who, aid))
        return cur.rowcount == 1
    def approvals(self, limit=50): return self._rows('SELECT * FROM approvals ORDER BY (status!="waiting"), id DESC LIMIT ?', (limit,))
    def is_approved(self, aid):
        r = self._rows('SELECT status FROM approvals WHERE id=?', (aid,)); return bool(r) and r[0]['status'] == 'approved'
