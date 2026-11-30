cd /home/claude/wheels/cloud_runs
for h in $(cat c72_todo.txt); do timeout 1500 python c72_stage3.py 0 1 $h > c72_$h.log 2>&1; echo "$h exit $?" >> c72_done.txt; done
