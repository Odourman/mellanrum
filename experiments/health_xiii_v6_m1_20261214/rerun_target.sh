#!/bin/bash
cd /mnt/data/m1
export LD_LIBRARY_PATH=$PWD/kit/kit/lib GOMAXPROCS=1
for v in V6 M1; do
 python qualify.py --rom-dir "$v" --oracle reference/ci --gopher kit/kit/bin/gopher2600 --out "paired/$v/coda" --suite coda > paired_${v}_coda.log 2>&1; echo $? >paired_${v}_coda.done
 for r in 0 5 9 10 13 14; do
  for s in peak negative; do python qualify.py --rom-dir "$v" --oracle reference/ci --gopher kit/kit/bin/gopher2600 --out "paired/$v/${s}_$r" --suite "$s" --shard "$r" --shards 15 > "paired_${v}_${s}_${r}.log" 2>&1; done
 done
done
echo done >paired.done
