cd /home/claude/wheels/cloud_runs; ulimit -v 6000000
for h in $(cat c72_todo.txt); do timeout 1800 python c74_stage3.py 0 1 $h > c74_$h.log 2>&1; echo "$h exit $?" >> c74_done.txt; done
