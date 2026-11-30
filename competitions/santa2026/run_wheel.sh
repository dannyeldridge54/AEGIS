#!/bin/bash
cd "$(dirname "$0")/.."
for s in 0 1; do
  nice python3 lns/wheel_engine.py --start public/santa_public_triwalk_125293.csv --out lns/best_shard$s.csv --db lns/catalogue_shard$s.sqlite \
    --memory lns/tokens_shard$s.json --minutes ${1:-110} --steps 60 --shard $s/2 --seed $((s+7)) > lns/wheel_shard$s.log 2>&1 &
done
wait
python3 src/net.py data/puzzles.csv lns/best_wheel.csv public/santa_public_triwalk_125293.csv lns/best_shard0.csv lns/best_shard1.csv
