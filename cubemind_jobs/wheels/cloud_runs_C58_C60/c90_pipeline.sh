cd /home/claude/wheels/cloud_runs; ulimit -v 3300000
SRC=1 OUTP=C90tri_ timeout 5000 python c90_triangle.py 0 2 > c90_tri0.log 2>&1 &
SRC=1 OUTP=C90tri_ timeout 5000 python c90_triangle.py 1 2 > c90_tri1.log 2>&1 &
wait
python - <<'PY'
import json, glob
R = [r for f in glob.glob('C90tri_[01].json') for r in json.load(open(f)) if r.get('stop') == 'PASS']
R.sort(key=lambda r: -r['room']); json.dump([dict(hash=r['hash'], O7=r['O7'], weights=r['weights']) for r in R], open('c90_todo.json', 'w'))
open('c90_list.txt', 'w').write(''.join(f"{r['hash']}:{r['O7']}\n" for r in R)); print('triangle+Higgs PASS pairs:', len(R))
PY
cat c90_list.txt | xargs -P 2 -I{} bash -c 'h={}; TODO=c90_todo.json KBOX=2 KDIM=9 HIGGS=1 OUTP=C90s3_ ALARM=1200 timeout 1400 python c87_stage3x.py 0 1 $h > c90s3_${h/:/_}.log 2>&1'
grep -h "PASS3" c90s3_*.log | awk '{print $4}' | sort | uniq -c
grep -h "PASS3 True" c90s3_*.log | cut -c1-300
timeout 2400 python c90_stage4.py 2>&1 | grep '"ALL"' | cut -c1-600
