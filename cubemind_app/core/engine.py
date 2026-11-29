"""The numbers loop. It runs by itself: take a job, compute with the fitter, check with the tester, stamp the result in the ledger.
No language model is ever called here. When the queue is empty it sets itself the next sweep point of each tool."""
import json, threading, time, traceback
from . import tools

class Engine(threading.Thread):
    def __init__(self, store, ledger=None, idle=2.0, autoplan=True):
        super().__init__(daemon=True, name='engine')
        self.store, self.ledger, self.idle, self.autoplan = store, ledger, idle, autoplan
        self.stop_flag = threading.Event(); self.beat = time.time(); self._k = 0; self.done = 0; self._ledger_lock = threading.Lock()

    def step(self):
        """One job. Returns True if a job was done."""
        self.beat = time.time()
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
