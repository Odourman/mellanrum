#!/usr/bin/env bash
# Run only after native cases, all long idle and stress evidence have closed.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
cd "$root"
rom=rev1/build1/candidate.bin
exp=539c70493385bbf00a5282860c4cd5fa7369a907d03b6e9cdb0ea99897cdf26f
test "$(wc -c < "$rom")" = 16384
cmp "$rom" rev1/build2/candidate.bin
printf '%s  %s\n' "$exp" "$rom" | sha256sum -c
grep -qx 'SMOKE_PASS' evidence/smoke-fresh.log
python checkpoint/reduce-native.py rev1 >rev1/proofs/reduction.log
python - <<'PY'
import json,pathlib,hashlib
R=pathlib.Path('rev1');idle=json.loads((R/'idle/idle-index.json').read_text());h=hashlib.sha256((R/'build1/candidate.bin').read_bytes()).hexdigest()
assert [(x['room'],x['idle'],x['raster'],x['rom']) for x in idle]==[(i,360000,262,h) for i in range(1,16)]
r=json.loads((R/'stress/resource.json').read_text());v=(R/'stress/tape.bin').read_bytes();assert r['frames']==len(v)
for i,line in enumerate((R/'stress/observations.tsv').read_text().splitlines()):
 n,fr,scan,k,mem=line.split()
 assert int(n)==i and (i==0 or int(scan)==262) and int(k,16)==v[i]
assert i+1==len(v)
PY
test ! -e delivery
mkdir -p delivery/payload/{source,evidence/tools,evidence/idle,evidence/stress}
p=delivery/payload
cp "$rom" "$p/MELLANRUM_REBALANCED_NTSC_F6.bin"
cp "$p/MELLANRUM_REBALANCED_NTSC_F6.bin" delivery/
cp rev1/media/real.mp4 "$p/MELLANRUM_REBALANCED_LONGPLAY_TIA.mp4"
cp rev1/media/MELLANRUM_PUSSELKATALOG_15_RUM.png "$p/"
cp rev1/proofs/PUSSEL_OCH_GLIDBUDGET.md "$p/"
cp -a rev1/src "$p/source/"
cp -a rev1/handoff "$p/"
cp rev1/{MELLANRUM_PUSSEL_NATIVE_QUAL.zip,allowlist.json,stella.log,build1.log,build2.log} "$p/evidence/"
cp -a rev1/build1/{candidate.lst,candidate.sym} "$p/evidence/"
cp -a rev1/stella/{campaign.tape,campaign.json} "$p/evidence/"
cp -a rev1/idle/idle-index.json "$p/evidence/idle/"
cp -a rev1/idle/{01,02,03,04,05,06,07,08,09,10,11,12,13,14,15} "$p/evidence/idle/"
find "$p/evidence/idle" -name worker.lock -delete
cp rev1/stress/{observations.tsv.gz,tape.bin,resource.json} "$p/evidence/stress/"
cp checkpoint/{screen.py,agent-study.py,generate.py,verify-static.py,report-design.py,stella-campaign.py,stella-cases.py,reduce-native.py,idle.py,qualify-gopher.go,CHECKPOINT.md,CONTINUE.md} "$p/evidence/tools/"
cp base/development/main-xiii/{fast-native-fri.cpp,make-final-video.py,fri-native-capture.py} "$p/evidence/tools/"
cp evidence/smoke-fresh.log "$p/evidence/TOOLCHAIN_SMOKE.log"
cp -a checkpoint/results/{selected.json,screening.json,baseline.json,agent-report.json} "$p/evidence/"
cp -a rev1/media/{metadata.json,ffprobe.json} "$p/evidence/"
cat > "$p/source/build.sh" <<'BUILD'
#!/usr/bin/env bash
set -euo pipefail
assembler=$(realpath "${1:?Bana till godkänd DASM}")
out=$(realpath -m "${2:?Ny utdatakatalog}")
sha=539c70493385bbf00a5282860c4cd5fa7369a907d03b6e9cdb0ea99897cdf26f
printf '%s  %s\n' cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291 "$assembler"|sha256sum -c
test ! -e "$out"
src=$(cd "$(dirname "$0")" && pwd)/src
for n in 1 2;do
  mkdir -p "$out/$n";cp "$src"/*.asm "$src"/*.inc "$out/$n/"
  (cd "$out/$n"; "$assembler" main.asm -f3 -ocandidate.bin -lcandidate.lst -scandidate.sym
   test "$(wc -c <candidate.bin)" = 16384
   printf '%s  candidate.bin\n' "$sha"|sha256sum -c)
done
for f in candidate.lst candidate.sym candidate.bin;do cmp "$out/1/$f" "$out/2/$f";done
cp "$out/1/candidate.bin" "$out/MELLANRUM_REBALANCED_NTSC_F6.bin"
BUILD
cp "$p/MELLANRUM_REBALANCED_LONGPLAY_TIA.mp4" "$p/MELLANRUM_PUSSELKATALOG_15_RUM.png" "$p/PUSSEL_OCH_GLIDBUDGET.md" delivery/
cp rev1/FINAL_REPORT.md "$p/"
(cd "$p"; find . -type f ! -name MANIFEST.sha256 -print0 |sort -z|xargs -0 sha256sum > MANIFEST.sha256; sha256sum -c MANIFEST.sha256 >/dev/null; zip -q -6 -r ../MELLANRUM_REBALANCED_KOMPLETT.zip .)
unzip -tq delivery/MELLANRUM_REBALANCED_KOMPLETT.zip
(cd delivery; sha256sum *.bin *.mp4 *.png *.zip PUSSEL_OCH_GLIDBUDGET.md > PUBLICATION.sha256)
