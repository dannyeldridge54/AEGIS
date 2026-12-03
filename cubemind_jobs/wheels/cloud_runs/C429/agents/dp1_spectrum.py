"""Spectrum of fermion.py dp1(v,r,delta): which singular value does r control?"""
import numpy as np
def dp1(v, r, d=0.0):
    X, Y, Z = v; return np.array([[d, Z, -Y], [-r*Z, 0, r*X], [Y, -X, 0]], complex)
rng = np.random.default_rng(2); v = rng.normal(size=3)+1j*rng.normal(size=3); v /= np.linalg.norm(v)
for r in (1, 1e-1, 1e-2, 1e-3):
    for d in (0, 0.3):
        s = np.linalg.svd(dp1(v, r, d), compute_uv=False); print('r=%g delta=%g  s=%s  s2/s1=%.3g s3/s1=%.3g' % (r, d, np.round(s, 5), s[1]/s[0], s[2]/s[0]))
# analytic: det = r*delta*X^2 ?
X, Y, Z = v; print('det', np.linalg.det(dp1(v, 1e-2, 0.3)), ' r*delta*X^2 =', 1e-2*0.3*X**2)
# hierarchy m2/m3 from vector alignment: X->0 (KDMQ-like)
for eps in (1e-1, 1e-2):
    w = np.array([eps, 1, 0.5]); w = w/np.linalg.norm(w); s = np.linalg.svd(dp1(w, 1, 0), compute_uv=False); print('X=%g r=1: s2/s1=%.3g' % (eps, s[1]/s[0]))
# KDMQ 1002.1790 eq.17 check: m2^2/m3^2 ~ (|Y|^2 + r^2(|X|^2+|Z|^2))/|v|^2
for Yc, r in ((0, 1e-2), (1e-2, 0), (1e-2, 1e-2)):
    w = np.array([0.6, Yc, 0.8]); s = np.linalg.svd(dp1(w, r), compute_uv=False)
    print('Y=%g r=%g  s2/s1=%.4g  KDMQ=%.4g' % (Yc, r, s[1]/s[0], np.sqrt(Yc**2 + r*r*(0.36+0.64))/np.sqrt(0.36+Yc**2+0.64)))
import json
d = json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/cloud_runs/C114_fermion.json'))
for m in ('M5', 'M7'):
    x = np.array(d[m]['x']); u = x[0:3]+1j*x[3:6]; dd = x[6:9]+1j*x[9:12]; rr = abs(x[12]) if m == 'M5' else abs(x[24])
    print(m, 'r=%.4g' % rr, 'u-vector |X,Y,Z|/|v| =', np.round(abs(u)/np.linalg.norm(u), 4), ' d-vector =', np.round(abs(dd)/np.linalg.norm(dd), 4))
