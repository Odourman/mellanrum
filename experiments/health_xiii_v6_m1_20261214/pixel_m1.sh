#!/bin/bash
cd /mnt/data/m1
export LP_NUM_THREADS=1 GOMAXPROCS=1
for v in V6 M1; do PIXEL_CASES=pixel_cases_m1.json PIXEL_OUT=pix_$v xvfb-run -a -s '-screen 0 1280x900x24' python capture.py "$v" >pixel_$v.log 2>&1; echo $? >pixel_$v.done; done
