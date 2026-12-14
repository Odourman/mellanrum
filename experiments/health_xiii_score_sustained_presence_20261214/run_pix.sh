#!/bin/bash
cd /mnt/data/health13
for j in "$@"; do PIXEL_CASES=pix_cases$j.json PIXEL_OUT=pix_final$j xvfb-run -a -s '-screen 0 1280x900x24' python capture_upc.py Bplus >logs/pix$j.log 2>&1; done
