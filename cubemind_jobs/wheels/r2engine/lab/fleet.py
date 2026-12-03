"""C420 fleet: the whole machine on one job (reach and press).

    card (GPU, FP32)  : REACH - thousands of candidate fluxes at once: power tables, the series as one big matrix product, prefilter step and a
                        coarse batched Newton (FD Jacobian, batched 10x10 solves). FP32 is the 4070's strength; precision is not needed to find seeds.
    RAM               : the conveyor - seed batches queue in memory while the card reaches the next chunk.
    CPU cores (FP64)  : PRESS - every seed polished to 1e-14 at full precision, window filter, order 24 -> 36 escalation, truncation check.
    no card / no cupy : the reach runs on the CPU (numpy, same code), nothing breaks.

The card's answer is never trusted on its own: every vacuum is re-solved and checked in FP64 on the CPU (the press)."""
import os, sys, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
import numpy as np
import e2_vacuum as EV


def ram_gb():
    try:
        if os.name == 'nt':
            import ctypes
            class MS(ctypes.Structure):
                _fields_ = [('dwLength', ctypes.c_ulong), ('dwMemoryLoad', ctypes.c_ulong), ('ullTotalPhys', ctypes.c_ulonglong), ('ullAvailPhys', ctypes.c_ulonglong),
                            ('ullTotalPageFile', ctypes.c_ulonglong), ('ullAvailPageFile', ctypes.c_ulonglong), ('ullTotalVirtual', ctypes.c_ulonglong),
                            ('ullAvailVirtual', ctypes.c_ulonglong), ('sullAvailExtendedVirtual', ctypes.c_ulonglong)]
            m = MS(); m.dwLength = ctypes.sizeof(MS); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
            return round(m.ullTotalPhys / 2 ** 30, 1), round(m.ullAvailPhys / 2 ** 30, 1)
        return round(os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES') / 2 ** 30, 1), round(os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_AVPHYS_PAGES') / 2 ** 30, 1)
    except Exception: return None, None


def detect():
    """what this machine has; the card is used only if cupy loads AND a small matrix product on it matches numpy"""
    tot, free = ram_gb(); info = dict(cores=os.cpu_count(), ram_gb=tot, ram_free_gb=free, gpu=None)
    if os.environ.get('UFE_GPU', '1') == '0': info['gpu_why'] = 'disabled (UFE_GPU=0)'; return info
    try:
        import cupy as cp
        p = cp.cuda.runtime.getDeviceProperties(0)
        a = np.random.default_rng(1).normal(size=(64, 64)).astype(np.float32)
        ok = np.allclose(cp.asnumpy(cp.asarray(a) @ cp.asarray(a)), a @ a, rtol=1e-4, atol=1e-3)
        info.update(gpu=p['name'].decode() if isinstance(p['name'], bytes) else str(p['name']), vram_gb=round(p['totalGlobalMem'] / 2 ** 30, 1), gpu_selftest=bool(ok))
        if not ok: info['gpu'] = None; info['gpu_why'] = 'card self-test mismatch'
    except Exception as ex: info['gpu_why'] = f'no CUDA reach ({type(ex).__name__}: {str(ex)[:80]})'
    return info


def budget():
    """C424 RAM / VRAM budget: use up to UFE_RAM_GB (default 48) but never more than 85% of the RAM free at start; batch sizes and the
    breadth of each search round scale with it (the heavy order-36 press stays sliced, so memory per worker stays bounded)"""
    info = detect(); free = info.get('ram_free_gb') or 8.0
    cap = min(float(os.environ.get('UFE_RAM_GB', 48)), 0.85 * free)
    vram = info.get('vram_gb') or 0.0
    return dict(ram_cap_gb=round(cap, 1), ram_free_gb=free, cores=info.get('cores'), gpu=info.get('gpu'),
                cpu_chunk=int(max(120, min(1500, cap * 30))), gpu_chunk=int(max(2048, min(16384, vram * 1200))) if vram else 4096,
                targets_per_round=int(max(30, min(240, cap * 5))))

class Reach:
    """FP32 batched reach on xp (cupy on the card, numpy on the CPU): prefilter step + coarse Newton; returns seeds for the FP64 press"""
    def __init__(self, xp, order=12):
        S = EV.series(); N, Z = S.sl(order); self.xp, self.k, self.m = xp, order, S.m
        self.N = xp.asarray(N.astype(np.int64)); self.Z = xp.asarray(Z.astype(np.complex64)); self.Q = xp.asarray(S.Q.astype(np.float32))
        self.pw = xp.arange(order + 1, dtype=xp.float32)

    def zb(self, T):
        xp, N, m = self.xp, self.N, self.m
        pt = T[:, :, None] ** self.pw[None, None, :]
        g = [pt[:, a, :][:, N[:, a]] for a in range(m)]
        mono = g[0]
        for a in range(1, m): mono = mono * g[a]
        z = mono @ self.Z
        dpt = xp.zeros_like(pt); dpt[:, :, 1:] = self.pw[None, None, 1:] * pt[:, :, :-1]
        dz = []
        for a in range(m):
            pr = dpt[:, a, :][:, N[:, a]]
            for c in range(m):
                if c != a: pr = pr * g[c]
            dz.append(pr @ self.Z)
        return z, xp.stack(dz, axis=1)

    def resid(self, X, FH):
        xp, m, Q = self.xp, self.m, self.Q
        T = (X[:, :m] + 1j * X[:, m:2 * m]).astype(xp.complex64); tau = (X[:, -2] + 1j * X[:, -1]).astype(xp.complex64)
        F, H = FH[:, :10], FH[:, 10:]; z, dz = self.zb(T)
        Qzc = xp.einsum('ij,bj->bi', Q, z.conj()); nrm = 1j * xp.einsum('bi,bi->b', z, Qzc)
        Km = -(1j * xp.einsum('bai,bi->ba', dz, Qzc)) / nrm[:, None]
        Dz = dz + Km[:, :, None] * z[:, None, :]
        Qz = xp.einsum('ij,bj->bi', Q, z); QDz = xp.einsum('ij,baj->bai', Q, Dz)
        Gb = F - xp.conj(tau)[:, None] * H; G = F - tau[:, None] * H
        e = xp.concatenate([xp.einsum('bi,bi->b', Gb, Qz)[:, None], xp.einsum('bi,bai->ba', G, QDz)], axis=1)
        sc = xp.linalg.norm(z, axis=1) * (xp.linalg.norm(F, axis=1) + xp.linalg.norm(H, axis=1))
        return (xp.concatenate([e.real, e.imag], axis=1) / sc[:, None]).astype(xp.float32)

    def newton(self, X, FH, iters, h=2e-3):
        xp = self.xp; X = X.copy(); r = self.resid(X, FH)
        for _ in range(iters):
            J = xp.stack([(self.resid(X + h * e, FH) - r) / h for e in xp.eye(X.shape[1], dtype=xp.float32)], axis=2)
            J = J + 1e-6 * xp.eye(J.shape[1], dtype=xp.float32)[None]                  # FP32 safety: keep the batched solve regular
            dx = xp.linalg.solve(J, -r[:, :, None])[:, :, 0]
            dx = xp.where(xp.isfinite(dx), dx, 0)
            nd = xp.linalg.norm(dx, axis=1, keepdims=True); dx = dx * xp.minimum(1, 0.5 / xp.maximum(nd, 1e-30))   # trust cap
            Xn = X + dx; rn = self.resid(Xn, FH)
            better = (xp.abs(rn).max(1) < xp.abs(r).max(1))[:, None]
            X = xp.where(better, Xn, X); r = xp.where(better, rn, r)
        return X, xp.abs(r).max(1)

    def run(self, keys, X0):
        """prefilter (one step) + coarse Newton in FP32; seeds = rows near a root inside the generous search region"""
        xp, m = self.xp, self.m
        FH = xp.asarray(np.array(keys, np.float32)); X = xp.asarray(X0.astype(np.float32))
        Xp, _ = self.newton(X, FH, 1)
        T = Xp[:, :m] + 1j * Xp[:, m:2 * m]; gs = 1 / xp.maximum(Xp[:, -1], 1e-6)
        keep = (xp.abs(T).max(1) < 1.3) & (gs >= 0.05) & (gs <= 0.3)
        idx = xp.nonzero(keep)[0]
        if len(idx) == 0: return [], np.zeros((0, X0.shape[1])), int(0)
        Xs, rs = self.newton(X[idx], FH[idx], 14)
        T = Xs[:, :m] + 1j * Xs[:, m:2 * m]; gs = 1 / xp.maximum(Xs[:, -1], 1e-6)
        good = (rs < 3e-4) & (gs >= 0.07) & (gs <= 0.22) & (xp.abs(T).max(1) < 1.0)
        sel = xp.nonzero(good)[0]
        to = (lambda a: a.get()) if hasattr(xp, 'asnumpy') or xp.__name__ == 'cupy' else (lambda a: a)
        sel_h = to(sel); idx_h = to(idx)
        return [keys[i] for i in idx_h[sel_h]], to(Xs[sel]).astype(np.float64), int(len(idx_h))


def run_fleet(C, gpu_chunk=None, cpu_chunk=None, log=print, force_xp=None):
    """C: {key: (t0, tau0, miss)} -> same result dict as EV.run_batched. The card (or the CPU) reaches chunk after chunk while the CPU pool presses
    the seeds of the previous chunks (apply_async: the conveyor)."""
    from multiprocessing import Pool
    info = detect(); t0 = time.time(); bud = budget()
    gpu_chunk = gpu_chunk or bud['gpu_chunk']; cpu_chunk = cpu_chunk or bud['cpu_chunk']
    if force_xp is not None: xp = force_xp
    elif info.get('gpu'):
        import cupy as xp
    else:
        R = EV.run_batched(C); R['fleet'] = dict(info, mode='cpu-only (run_batched)', seconds=round(time.time() - t0, 1)); return R
    ks = list(C)
    X0 = np.array([np.concatenate([np.real(C[k][0]), np.imag(C[k][0]), [complex(C[k][1]).real, complex(C[k][1]).imag]]) for k in ks])
    reach = Reach(xp); procs = max(1, (os.cpu_count() or 2) - 1)            # one core feeds the card
    n_pre = n_seed = 0; jobs = []; t_reach = 0.0
    with Pool(procs) as pool:
        for a in range(0, len(ks), gpu_chunk):
            tr = time.time(); kk, Xs, npre = reach.run(ks[a:a + gpu_chunk], X0[a:a + gpu_chunk]); t_reach += time.time() - tr
            n_pre += npre; n_seed += len(kk)
            for b in range(0, len(kk), cpu_chunk): jobs.append(pool.apply_async(EV.press_seeds, ((kk[b:b + cpu_chunk], Xs[b:b + cpu_chunk]),)))
        R = [j.get() for j in jobs]
    out = dict(n=len(ks), pre=n_pre, hits=sum(r['hits'] for r in R), sols=[s for r in R for s in r['sols']])
    out['fleet'] = dict(info, budget=bud, mode='card reach + cpu press' if force_xp is None else f'forced reach on {xp.__name__}', seeds=n_seed, press_workers=procs,
                        reach_seconds=round(t_reach, 1), seconds=round(time.time() - t0, 1))
    return out
