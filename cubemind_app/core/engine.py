"""The numbers loop. It runs by itself: take a job, compute with the fitter, check with the tester, stamp the result in the ledger.
No language model is ever called here. When the queue is empty it sets itself the next sweep point of each tool."""
import json, threading, time, traceback
from . import tools

class Engine(threading.Thread):
    def __init__(self, store, ledger=None, idle=2.0, autoplan=True, toolkit=None, learn_every_min=0):
        super().__init__(daemon=True, name='engine')
        self.store, self.ledger, self.idle, self.autoplan = store, ledger, idle, autoplan
        self.stop_flag = threading.Event(); self.beat = time.time(); self._k = 0; self.done = 0; self._ledger_lock = threading.Lock()
        self.toolkit, self.learn_every, self._last_learn, self._last_traj = toolkit, learn_every_min * 60, 0.0, 0.0
        self._last_disc, self._disc_k, self._last_tune = 0.0, 0, 0.0

    def housekeeping(self):
        """Every ten minutes: today's trajectory line. Every learn_every minutes (if set): one learning question for the on-call model."""
        now = time.time()
        if now - self._last_traj > 600:
            self._last_traj = now; day = time.strftime('%Y-%m-%d'); line = self.store.job_stats(now - 86400)
            if self.toolkit is not None:
                k = self.toolkit.summary(); line.update(items=k['items'], with_tool=k['with_tool'])
            sc = self.store.score_summary(); n = sum(r['n'] for r in sc)
            line['quiz_share'] = round(sum(r['good'] or 0 for r in sc) / n, 3) if n else None; line['quiz_n'] = n
            self.store.set_trajectory(day, line)
        if now - self._last_tune > 6 * 3600:          # four times a day: try to make its own tools faster, judged by the testers
            self._last_tune = now
            try:
                from .tuner import Tuner
                Tuner(self.store).step()
            except Exception: pass
        if now - self._last_disc > 3600:              # once an hour: look for a formula in its own numbers, judged on held-out points
            self._last_disc = now
            try:
                from . import discover
                names = sorted(discover.TARGETS); r = discover.discover(names[self._disc_k % len(names)]); self._disc_k += 1
                self.store.add_discovery(r)
                if self.ledger is not None:
                    with self._ledger_lock: self.ledger.stamp('discovery', inputs={'target': r['target']}, outputs=r, tags={'accepted': str(r['accepted']), 'producer': 'engine'})
            except Exception: pass
        if self.learn_every and self.toolkit is not None and now - self._last_learn > self.learn_every and self.store.open_quiz() == 0:
            self._last_learn = now; q = self.choose_question(int(now))
            tail = ' Answer with the number only.' if q['kind'] == 'number' else ' Answer with the one word only.'
            mode = 'open' if (int(now) // max(int(self.learn_every), 1)) % 2 else 'closed'      # alternate: from memory / with the record in hand
            prompt = q['question'] + tail
            if mode == 'open': prompt = 'RECORD:\n' + self.toolkit.lesson(q['id']) + '\n\nUsing only the record above. ' + prompt
            self.store.add_ask('language', prompt, meta={'quiz': q, 'mode': mode})

    def choose_question(self, seed):
        """Go where progress is: subsets never asked come first; then subsets weighted by |learning progress| plus a floor,
        with one question in five chosen uniformly at random (exploration)."""
        import random
        rnd = random.Random(seed); secs = self.toolkit.sections(); prog = self.store.section_progress()
        unseen = [s for s in secs if s not in prog]
        if unseen: sec = rnd.choice(unseen)
        elif rnd.random() < 0.2: sec = rnd.choice(secs)
        else:
            w = [abs(prog[s]['progress'] or 0) + 0.05 + (1 - prog[s]['recent']) * 0.1 for s in secs]
            sec = rnd.choices(secs, weights=w)[0]
        qs = self.toolkit.quiz(50, section=sec, seed=seed)
        return qs[0] if qs else self.toolkit.quiz(1, seed=seed)[0]

    def step(self):
        """One job. Returns True if a job was done."""
        self.beat = time.time(); self.housekeeping()
        job = self.store.next_job()
        if job is None:
            if not self.autoplan: return False
            for name, t in tools.TOOLS.items(): self.store.add_job(name, t['sweep'](self._k))
            self._k += 1; return False
        try:
            args = json.loads(job['args'])
            if job['tool'] not in tools.TOOLS: raise KeyError('unknown tool ' + job['tool'])
            fit, test, verdict = tools.run(job['tool'], args)
            rec = None
            if self.ledger is not None:
                with self._ledger_lock: rec = self.ledger.stamp('check', inputs={'tool': job['tool'], 'args': args}, outputs={'fit': fit, 'test': test, 'verdict': verdict},
                                        tags={'tool': job['tool'], 'verdict': verdict, 'producer': 'engine'})
            self.store.finish_job(job['id'], fit=fit, test=test, verdict=verdict, record=rec)
        except Exception as e:   # a bad job is recorded and skipped; the loop keeps going
            self.store.finish_job(job['id'], status='error', error=(str(e) + ' | ' + traceback.format_exc(limit=1))[:500])
        self.done += 1; return True

    def run(self):
        while not self.stop_flag.is_set():
            if not self.step(): self.stop_flag.wait(self.idle)
