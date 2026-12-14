#!/bin/bash
cd /mnt/data/health13
for v in music_only B Bplus; do for i in $(seq 0 14); do n=1600; [ "$i" -ge 12 ] && n=3200; printf '%s %s %s\n' "$v" "$i" "$n"; done; done | xargs -P 4 -n 3 python score_trace.py
