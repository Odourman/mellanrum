#!/usr/bin/env bash
# Bounded natural input proof on the exact reconstructed ROM, not injected states.
set -euo pipefail
K=$(realpath "${ATARI_KIT:?set ATARI_KIT to approved kit directory}")
R=$(cd "$(dirname "$0")" && pwd)
O="$R/stella_room01"; mkdir -p "$O/home"
export PATH="$K/bin:$PATH" LD_LIBRARY_PATH="$K/lib" SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy HOME="$O/home"
export O R
sha256sum "$R/r3.bin"
xvfb-run -a -s '-screen 0 1024x768x24' bash -c '
 set -euo pipefail
 stella -fullscreen 0 -vsync 0 -video software -autopause 0 -bs F6 -format NTSC -audio.enabled 0 -tia.zoom 3 -tv.phosphor byrom -pp No -tv.phosblend 0 "$R/r3.bin" >"$O/stella.log" 2>&1 &
 p=$!; trap "kill $p 2>/dev/null || true; wait $p 2>/dev/null || true" EXIT
 w=""; for i in $(seq 1 80); do kill -0 "$p"; w=$(xdotool search --onlyvisible --pid "$p" 2>/dev/null | tail -1 || true); test -z "$w" || break; sleep .15; done
 test -n "$w"; xdotool windowfocus "$w"; sleep 1
 shot(){ /usr/bin/magick-im7.q16 import -window "$w" "$O/$1.png"; }
 key(){ xdotool keydown "$1"; sleep .25; xdotool keyup "$1"; sleep .35; }
 key Left; shot title_000; key space; shot room01_start; key Right; shot room01_win; sleep 2.2; shot room01_score; key space; shot room02_start; kill -0 "$p"
 '
python3 - "$O" <<'PY'
import sys,hashlib,json
from pathlib import Path
from PIL import Image
from collections import Counter
P=Path(sys.argv[1]);res={}
for name in ['title_000','room01_start','room01_win','room01_score','room02_start']:
 p=P/(name+'.png');im=Image.open(p).convert('RGB');c=Counter(im.getdata());res[name]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'size':im.size,'largest_rgb':c.most_common(5)}
assert len({x['sha256'] for x in res.values()})==5
print(json.dumps(res,indent=2));(P/'capture.json').write_text(json.dumps(res,indent=2))
PY
