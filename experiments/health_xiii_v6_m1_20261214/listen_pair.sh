#!/bin/bash
cd /mnt/data/m1
for v in V6 M1; do
  bash run_gopher.sh listen_$v "$v" --record > listen_$v/run.log 2>&1
  echo $? >listen_$v/done
 done
