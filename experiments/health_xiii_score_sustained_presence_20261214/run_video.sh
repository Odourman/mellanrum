#!/bin/bash
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); v=${1:-Bplus}; D="$R/longplay_$v"; K="$R/kit/kit"; mkdir -p "$D"; cp "$R/prior/video/campaign.macro" "$D/"; cd "$D"
export HOME="$D/home" XDG_CONFIG_HOME="$D/config" XDG_DATA_HOME="$D/data" SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 LD_LIBRARY_PATH="$K/lib" LD_PRELOAD="$R/prior/native/rrc/natural/host/sdlhost.so" LP_NUM_THREADS=1 GOMAXPROCS=2
xvfb-run -a -s '-screen 0 640x480x24' timeout --signal=INT --kill-after=10 600 "$K/bin/gopher2600" RUN -fpscap=false -mapping F6 -tv NTSC -left STICK -log -video -wav -macro "$D/campaign.macro" "$R/$v/r3.bin"
