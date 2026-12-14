#!/bin/bash
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd); v="$1"; D="$R/compare_$v"; K="$R/kit/kit"; mkdir -p "$D/config/gopher2600" "$D/home"; cp "$R/listen10B.macro" "$D/"; sed -e 's/128, 90, 820, 614/20, 20, 320, 240/' -e "s|/mnt/data/g1/work/r3.bin|$R/$v/r3.bin|" "$R/prior/lab/route/prefs_input.txt" > "$D/config/gopher2600/preferences"; cd "$D"
export HOME="$D/home" XDG_CONFIG_HOME="$D/config" XDG_DATA_HOME="$D/data" SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 LD_LIBRARY_PATH="$K/lib" LD_PRELOAD="$R/prior/native/rrc/natural/host/sdlhost.so" LP_NUM_THREADS=1 GOMAXPROCS=1
xvfb-run -a -s '-screen 0 640x480x24' timeout --signal=INT --kill-after=10 600 "$K/bin/gopher2600" RUN -fpscap=false -mapping F6 -tv NTSC -left STICK -log -wav -macro "$D/listen10B.macro" "$R/$v/r3.bin"
