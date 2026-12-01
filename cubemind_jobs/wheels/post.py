"""C168: the bookkeeping after a breath, in ONE process per candidate (the board is built once, not five times): containers -> scanner -> gates -> gap map -> write-up.
python post.py <candidate>"""
import sys, runpy, os, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
cand = sys.argv[1]
for script in ('containers.py', 'scanner.py', 'gates.py', 'gapmap.py', 'equation.py'):
    sys.argv = [script, cand]
    with contextlib.redirect_stdout(io.StringIO()): runpy.run_path(os.path.join(HERE, script), run_name='__main__')
print('post done', cand)
