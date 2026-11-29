"""D2551 (PREREG_D2551_MAGIC_LADDER): packing ladder for nuclear shells."""
import json
TARGET = [2, 8, 20, 28, 50, 82, 126]
def rung1(nmax=8):
    out, c = [], 0
    for N in range(nmax): c += (N+1)*(N+2); out.append(c)
    return out
def rung2(nmax=9):
    # levels (N, l, j): oscillator shell N has l = N, N-2, ...; j = l +- 1/2; degeneracy 2j+1
    groups = {N: [] for N in range(nmax + 1)}
    for N in range(nmax + 1):
        for l in range(N, -1, -2):
            for j2 in ([2*l + 1, 2*l - 1] if l > 0 else [1]):
                g = N
                if N >= 3 and l == N and j2 == 2*N + 1: g = N - 1       # top level intrudes into the shell below
                groups[g].append(((N, l, j2), j2 + 1))
    out, c = [], 0
    for N in range(nmax):
        c += sum(d for _, d in groups[N]); out.append(c)
    return out
r1, r2 = rung1(), rung2()
ok = r2[:7] == TARGET
out = dict(target=TARGET, rung1=r1, rung2=r2, rung1_matches=[x for x in r1 if x in TARGET], verdict='PASS' if ok else 'FAIL', predictions_next_two=r2[7:9])
json.dump(out, open('/home/claude/aegis/field_tests/results/d2551_magic_ladder.json', 'w'), indent=1); print(json.dumps(out))
