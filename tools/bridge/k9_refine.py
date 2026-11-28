"""K9 (PREREG_D2301): refinement of the layered-scalar chain."""
import json, math, os
import numpy as np
def spectrum(iv, m5=0.2):
    N = len(iv) + 1; cell = np.empty(N); cell[0] = iv[0] / 2; cell[-1] = iv[-1] / 2
    for j in range(1, N - 1): cell[j] = (iv[j - 1] + iv[j]) / 2
    B = np.zeros((N - 1, N))
    for j in range(N - 1): B[j, j] = -1; B[j, j + 1] = 1
    H = B.T @ np.diag(1 / iv) @ B + np.diag(cell * m5 ** 2); Kh = np.diag(1 / np.sqrt(cell))
    return np.sqrt(np.maximum(np.linalg.eigvalsh(Kh @ H @ Kh), 0))
def k9():
    iv = 1.6 ** np.arange(7, dtype=float); L = iv.sum(); cont = [math.sqrt(0.04 + (n * math.pi / L) ** 2) for n in range(5)]; errs = []
    for lev in range(5):
        m = spectrum(iv); errs.append([abs(m[n] - cont[n]) / cont[n] for n in range(1, 5)]); iv = np.repeat(iv / 2, 2)
    ok = all(errs[4][k] < errs[0][k] and errs[4][k] < 0.02 for k in range(4))
    return dict(L=L, continuum=cont, rel_err_by_level=errs, verdict='PASS' if ok else 'FAIL')
if __name__ == '__main__':
    r = k9(); json.dump(r, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'field_tests', 'results', 'd2301_chain_refinement.json'), 'w'), indent=1, default=float)
    print(r['verdict']); print('continuum', [round(x, 5) for x in r['continuum']])
    for l, e in enumerate(r['rel_err_by_level']): print(l, [f'{x:.4f}' for x in e])
