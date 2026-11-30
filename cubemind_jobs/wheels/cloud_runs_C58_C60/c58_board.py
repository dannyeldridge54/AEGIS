import contextlib, io, json, os, sys
HERE = '/home/claude/wheels'; os.environ['LB_MEM'] = '/tmp/claude-0/-home-claude/9a136476-2aef-52b8-a03c-c23a98d3f716/scratchpad/lb58.sqlite'
g = {'__file__': os.path.join(HERE, 'live_board.py'), '__name__': 'lb'}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'live_board.py')).read(), g)
B = g['B']; o = B.spin()['outputs']; NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
lights = {f'{n.split()[0]}:{k[6:]}': NAME[x] for n, d in o.items() for k, x in d.items() if k.startswith('light_')}
cnt = {k: sum(x == k for x in lights.values()) for k in ('IN', 'EDGE', 'OUT')}
print(cnt); print('not IN:', {k: v for k, v in lights.items() if v != 'IN'}); print('U27', o['U27 families on the fold'])
json.dump(dict(counts=cnt, lights=lights, U27=o['U27 families on the fold']), open(f'{HERE}/cloud_runs/C59_board.json', 'w'), indent=1, default=float)
