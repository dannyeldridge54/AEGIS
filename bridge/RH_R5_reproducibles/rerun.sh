#!/bin/bash
# R5: re-run the cheap Riemann steps from the repo scripts and compare result hashes with results_original/.
cd "$(dirname "$0")/../.."
for s in r1_lens r2_geom r4_count locate_offline; do
  ( cd aegis_engine/runs/riemann && timeout 2400 python3 $s.py > /dev/null 2>&1; echo "$s exit $?" )
done
for f in d2630_rh_r1_lens.json d2633_rh_r2_geometry.json d2635_rh_r4_count.json d2633a_offline_located.json; do
  a=$(sha256sum bridge/RH_R5_reproducibles/results_original/$f | cut -c1-16); b=$(sha256sum field_tests/results/$f | cut -c1-16)
  [ "$a" = "$b" ] && echo "IDENTICAL $f $a" || echo "DIFFERENT $f orig $a rerun $b"
done
