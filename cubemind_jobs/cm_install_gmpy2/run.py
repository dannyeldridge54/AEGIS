import json, subprocess, sys, time
def check():
    code = ("import gmpy2,time,json; from gmpy2 import mpz; p=44497; M=(mpz(1)<<p)-1; s=mpz(4); t=time.time()\n"
            "for _ in range(p-2):\n s=s*s-2; s=(s&M)+(s>>p)\n if s>=M: s=(s&M)+(s>>p)\n if s>=M: s-=M\n"
            "print(json.dumps(dict(v=gmpy2.version(), prime=int(s==0 or s==M), seconds=time.time()-t)))")
    r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, timeout=600)
    try: return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: return None
before = check(); log = ''
if before is None:
    r = subprocess.run([sys.executable, '-m', 'pip', 'install', '--user', '--disable-pip-version-check', 'gmpy2'], capture_output=True, text=True, timeout=1200)
    log = (r.stdout[-1500:] + r.stderr[-1500:])
after = check()
print(json.dumps(dict(importable=int(after is not None), already=int(before is not None), lucas_lehmer_44497_prime=(after or {}).get('prime', 0),
                      version=(after or {}).get('v'), ll_seconds=(after or {}).get('seconds'), python=sys.executable, pip_log_tail=log[-600:])))
