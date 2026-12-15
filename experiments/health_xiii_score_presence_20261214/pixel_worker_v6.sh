#!/bin/bash
set -u
R=$(cd "$(dirname "$0")" && pwd);cd "$R"
for ((i=$1;i<18;i+=2));do
 n=$(printf '%02d' "$i")
 PIXEL_CASES="pixelbatch_${n}.json" PIXEL_OUT="captures_v6/batch_${n}" xvfb-run -a -s '-screen 0 1280x900x24' python capture.py Bplus_v6 > "capture_v6_${n}.log" 2>&1 || echo "batch $n incomplete" >&2
 done
