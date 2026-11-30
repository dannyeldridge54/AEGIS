"""Exact replica of the Santa 2026 rules (Data + Evaluation pages, read 29 Nov 2026)."""
import csv, json, sys
csv.field_size_limit(10**9)
OPS = {'+', '-', '*', '/'}
def load_puzzles(path):
    return {r['id']: dict(start=json.loads(r['starting_values']), targets=json.loads(r['targets']), limit=int(r['value_limit']), regs=int(r['registers']),
                          **({k: r[k] for k in ('family', 'design_tier', 'lower_bound') if k in r})) for r in csv.DictReader(open(path))}
def run(p, prog):
    """Return (ok, n_instructions, reason). Rules: positive ints; '-' needs a > b; '/' exact; every result <= limit; sources defined;
    a target is covered when its value appears in any register at any time (incl. start); <= 4096 instructions; registers 0..regs-1."""
    if not isinstance(prog, list) or len(prog) > 4096: return False, None, 'too long / not a list'
    R = [None]*p['regs']
    for k, v in enumerate(p['start']): R[k] = v
    need = set(p['targets']) - {v for v in R if v is not None}
    for n, ins in enumerate(prog):
        if not (isinstance(ins, list) and len(ins) == 4 and ins[0] in OPS): return False, None, f'bad instruction {n}'
        op, i, j, d = ins
        if not all(isinstance(x, int) and 0 <= x < p['regs'] for x in (i, j, d)): return False, None, f'bad register {n}'
        a, b = R[i], R[j]
        if a is None or b is None: return False, None, f'undefined source {n}'
        if op == '+': v = a + b
        elif op == '-':
            if a <= b: return False, None, f'non-positive subtraction {n}'
            v = a - b
        elif op == '*': v = a*b
        else:
            if a % b: return False, None, f'inexact division {n}'
            v = a//b
        if v > p['limit']: return False, None, f'over value_limit {n}'
        R[d] = v; need.discard(v)
    if need: return False, None, f'{len(need)} targets not covered'
    return True, len(prog), 'ok'
def score_file(puzzles, sub_path):
    rows = list(csv.DictReader(open(sub_path))); tot = 0; bad = []
    ids = [r['id'] for r in rows]
    if sorted(ids) != sorted(puzzles): return None, ['id set mismatch']
    for r in rows:
        prog = json.loads(r['program']); ok, n, why = run(puzzles[r['id']], prog)
        if not ok: bad.append((r['id'], why))
        else: tot += n
    return tot, bad
if __name__ == '__main__':
    P = load_puzzles(sys.argv[1]); s, bad = score_file(P, sys.argv[2]); print('score', s, 'invalid', len(bad), bad[:5])
