"""C254 T10 guard: code swallowed by a comment. Tonight's bug (four times): an edit inserted '# note' in front of '; next_statement', and the
statement silently became part of the comment. ast.parse cannot see it (the file still parses). Rule: a comment piece after ';' that is itself a
Python assignment/return/import/if/for AND parses as Python is flagged. Prose like '; a = 2 pi' does not parse, so it is not flagged."""
import ast, io, re, tokenize, glob, os
CODE = re.compile(r"\s*([A-Za-z_][\w\.]*(\[[^\]]*\])?\s*(=(?!=)|\+=|-=|\*=|/=)|(return|import|from|if|for|while|try)\b)")
def scan_src(src):
    hits = []
    try: toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError): return hits
    for t in toks:
        if t.type != tokenize.COMMENT: continue
        for piece in t.string[1:].split(';')[1:]:
            p = piece.strip()
            if p and CODE.match(p):
                try: ast.parse(p); hits.append((t.start[0], p[:80]))
                except SyntaxError: pass
    return hits
def scan(here):
    out = {}
    for f in sorted(glob.glob(os.path.join(here, '*.py'))):
        if '_pre_' in f or f.endswith('_tmp.py'): continue
        h = scan_src(open(f).read())
        if h: out[os.path.basename(f)] = h
    return out
def control():   # the real C250 slip must be caught; prose with ';' must not
    bad = "Mkk = 1.0   # C250 helper (same formula); w0 = W0 if W0 else m32*Vol/(2.0)\n"
    ok = "x = 1   # C146: from the LVS closure (chi, g_s, W0; a = 2 pi, A = 1)\n"
    return dict(PASS=bool(scan_src(bad)) and not scan_src(ok))
if __name__ == '__main__':
    print(control()); print(scan(os.path.dirname(os.path.abspath(__file__))))
