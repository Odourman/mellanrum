#!/bin/bash
cd /mnt/data/m1
export LD_LIBRARY_PATH=$PWD/kit/kit/lib GOMAXPROCS=1 LP_NUM_THREADS=1
for v in V6 M1; do
 python reset_native.py "$v" >reset_$v.log 2>&1
 for n in 1 8 14; do xvfb-run -a -s '-screen 0 1280x900x24' python mode_input.py "$v" "$n" >mode_${v}_${n}.log 2>&1; done
done
echo done >mode.done
