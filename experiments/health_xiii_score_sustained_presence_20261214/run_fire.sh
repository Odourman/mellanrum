#!/bin/bash
cd /mnt/data/health13
for v in "$@"; do xvfb-run -a -s '-screen 0 1280x900x24' python stella_fire.py "$v" >logs/fire_$v.log 2>&1; done
