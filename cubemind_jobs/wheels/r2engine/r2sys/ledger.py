"""The one source of truth: tasks, results, cache, events in a single SQLite file (WAL). Every part goes through here."""
import sqlite3, json, time, os, pickle, hashlib
SCHEMA = """
create table if not exists tasks(id text primary key, kind text, params text, lock text, priority real default 0, state text default 'queued',
  worker text, t_claim real, tries integer default 0, t_add real);
create table if not exists results(task_id text primary key, kind text, ok integer, gate text, data text, seconds real, t real);
create table if not exists cache(key text primary key, blob blob);
create table if not exists events(t real, who text, what text);
create index if not exists ix_q on tasks(state, priority desc, t_add);
"""
class Ledger:
    def __init__(self, path):
        self.path = path; self.c = sqlite3.connect(path, timeout=60, isolation_level=None)
        self.c.execute('pragma journal_mode=wal'); self.c.execute('pragma synchronous=normal'); self.c.executescript(SCHEMA)
    def event(self, who, what): self.c.execute('insert into events values(?,?,?)', (time.time(), who, what))
    def add(self, tid, kind, params, lock, priority=0.0):
        cur = self.c.execute('insert or ignore into tasks(id,kind,params,lock,priority,t_add) values(?,?,?,?,?,?)',
                             (tid, kind, json.dumps(params, sort_keys=True), lock, priority, time.time()))
        return cur.rowcount == 1
    def claim(self, worker, kinds):
        """atomic: take the best queued task of an enabled kind; returns (id, kind, params, lock) or None"""
        q = ','.join('?' * len(kinds))
        for _ in range(5):
            row = self.c.execute(f"select id from tasks where state='queued' and kind in ({q}) order by priority desc, t_add limit 1", kinds).fetchone()
            if not row: return None
            cur = self.c.execute("update tasks set state='claimed', worker=?, t_claim=?, tries=tries+1 where id=? and state='queued'", (worker, time.time(), row[0]))
            if cur.rowcount == 1:
                r = self.c.execute('select id, kind, params, lock from tasks where id=?', (row[0],)).fetchone()
                return r[0], r[1], json.loads(r[2]), r[3]
        return None
    def finish(self, tid, kind, ok, gate, data, seconds):
        self.c.execute('insert or replace into results values(?,?,?,?,?,?,?)', (tid, kind, int(ok), gate, json.dumps(data, default=str), seconds, time.time()))
        self.c.execute('update tasks set state=? where id=?', ('done' if ok else ('rejected' if gate != 'run' else 'failed'), tid))
    def release_stale(self, older_than_s):
        return self.c.execute("update tasks set state='queued', worker=null where state='claimed' and t_claim < ?", (time.time() - older_than_s,)).rowcount
    def counts(self):
        return dict(self.c.execute('select state, count(*) from tasks group by state').fetchall())
    def results(self, since=0.0):
        return [dict(task_id=a, kind=b, ok=c, gate=d, data=json.loads(e), seconds=f, t=g) for a, b, c, d, e, f, g in
                self.c.execute('select * from results where t > ? order by t', (since,))]
    def queued(self):
        return [(a, b, json.loads(c)) for a, b, c in self.c.execute("select id, kind, params from tasks where state='queued'")]
    def set_priority(self, tid, p): self.c.execute("update tasks set priority=? where id=? and state='queued'", (p, tid))
    def cache_get(self, key):
        r = self.c.execute('select blob from cache where key=?', (key,)).fetchone(); return pickle.loads(r[0]) if r else None
    def cache_put(self, key, obj): self.c.execute('insert or replace into cache values(?,?)', (key, pickle.dumps(obj)))
def key(*parts): return hashlib.sha256(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()[:24]
