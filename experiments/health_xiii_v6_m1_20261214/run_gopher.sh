#!/bin/bash
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); D="$R/$1"; K="$R/kit/kit"; V="$R/$2"; cd "$D"
export HOME="$D/home" XDG_CONFIG_HOME="$D/config" XDG_DATA_HOME="$D/data" SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 LD_LIBRARY_PATH="$K/lib" LD_PRELOAD="$R/reference/native/rrc/natural/host/sdlhost.so" LP_NUM_THREADS=1 GOMAXPROCS=2
xvfb-run -a -s '-screen 0 640x480x24' timeout --signal=INT --kill-after=10 1000 "$K/bin/gopher2600" RUN -fpscap=false -mapping F6 -tv NTSC -left STICK -log ${3:--video} -wav -macro "$D/campaign.macro" "$V/r3.bin"
