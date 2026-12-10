#!/bin/bash
set -euo pipefail
v="$1"; o="$2"
ffmpeg -hide_banner -loglevel warning -y -i "$v" -filter_complex '[0:v]trim=start=0:end=13,setpts=PTS-STARTPTS[v0];[0:a]atrim=start=0:end=13,asetpts=PTS-STARTPTS[a0];[0:v]trim=start=33.15:end=41.45,setpts=PTS-STARTPTS[v1];[0:a]atrim=start=33.15:end=41.45,asetpts=PTS-STARTPTS[a1];[0:v]trim=start=83.7:end=94,setpts=PTS-STARTPTS[v2];[0:a]atrim=start=83.7:end=94,asetpts=PTS-STARTPTS[a2];[0:v]trim=start=146:end=167.2,setpts=PTS-STARTPTS[v3];[0:a]atrim=start=146:end=167.2,asetpts=PTS-STARTPTS[a3];[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[v][a]' -map '[v]' -map '[a]' -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$o"
