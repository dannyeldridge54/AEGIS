import json, math
EXP = [2, 3, 5, 7, 13, 17, 19, 31]
def reps_rho(N):
    sols = []; lim = int(math.isqrt(4*N//3)) + 2
    for n in range(-lim, lim + 1):
        d = 4*N - 3*n*n
        if d < 0: continue
        s = math.isqrt(d)
        if s*s != d: continue
        for sg in (1, -1):
            t = -n + sg*s
            if t % 2 == 0:
                m = t//2
                if m*m + m*n + n*n == N: sols.append((m, n))
    return sorted(set(sols))
def reps_i(N):
    sols = []; lim = math.isqrt(N)
    for m in range(-lim, lim + 1):
        d = N - m*m; s = math.isqrt(d)
        if s*s == d: sols += [(m, s), (m, -s)]
    return sorted(set(sols))
out = {}
for p in EXP:
    M = 2**p - 1; r = reps_rho(M); i = reps_i(M)
    out[str(p)] = dict(M=M, mod3=M % 3, mod4=M % 4, n_rho=len(r), n_i=len(i), example_rho=r[0] if r else None)
ok1 = int(all(out[str(p)]['n_rho'] == 12 for p in EXP if p != 2)); ok2 = int(out['2']['n_rho'] == 6); ok3 = int(all(out[str(p)]['n_i'] == 0 for p in EXP))
print(json.dumps(dict(split_rho_all=ok1, ramified_3=ok2, none_at_i=ok3, table=out)))
