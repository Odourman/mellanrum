#!/usr/bin/env bash
# Package only after exact SHA closure; caller still verifies remote readback and notifies MAIN.
set -euo pipefail
w=$(realpath "${1:?working directory}"); d=$(realpath "${2:?approved design directory}"); o=$(realpath "${3:?Rebalance I tooling directory}")
s=$(cd "$(dirname "$0")" && pwd); h=$w/repo/development/puzzle-rebalance-i
export OPENBLAS_NUM_THREADS=1
python "$s/reduce.py" "$w"
python "$s/reduce-long.py" "$w"
cd "$w"
test "$(cat SOURCE_COMMIT.txt)" = 1e6fadc0a379f5c2f52b0c08e6b1d1b5d5ed9e81
git -C repo diff --exit-code "$(cat SOURCE_COMMIT.txt)" -- rom/src
sha=d9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925
printf '%s  build1/candidate.bin\n' "$sha" | sha256sum -c
test ! -e delivery
mkdir -p delivery/payload/{source,evidence/tools,evidence/build,evidence/idle,evidence/stress,evidence/design,evidence/cases,evidence/native}
p=$(realpath delivery/payload)
bind=MELLANRUM_PUZZLE_REBALANCE_II_NTSC_F6.bin
cp build1/candidate.bin "$p/$bind"
cp "$p/$bind" delivery/
cp media/real.mp4 "$p/MELLANRUM_REBALANCE_II_LONGPLAY_TIA.mp4"
cp catalog/*.pdf "$p/"
cp "$p/"*.pdf "$p/"*.mp4 delivery/
cp -a catalog "$p/evidence/native/screens"
cp SOURCE_COMMIT.txt "$p/"
cp -a repo/rom/src "$p/source/"
cp "$s"/{README.md,*.py,*.cpp,package.sh} "$p/evidence/tools/"
cp "$h"/{stella-campaign.py,qualify-gopher.go,idle.py} "$p/evidence/tools/"
cp "$o/originals/5c9c878/fast_native.cpp" "$p/evidence/tools/"
cp "$o/originals/5c9c878/observer/deps/"{observer-final.so,fixture_frontend.py} "$p/evidence/tools/"
cp evidence/{smoke-final.log,native-index.json,final-index.json,baseline-build.log,build1.log,build2.log,allowlist.json,design-archive-verified.log,kit-integrity.log} "$p/evidence/"
cp baseline/baseline.sym build1/candidate.{sym,lst} "$p/evidence/build/"
cp campaign/{campaign.tape,campaign.json} media/metadata.json "$p/evidence/native/"
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,sample_rate,channels -of json media/real.mp4 > "$p/evidence/native/ffprobe.json"
gzip -cn campaign/actual-tia.wav > "$p/evidence/native/actual-tia.wav.gz"
gzip -cn evidence/gopher-campaign.tsv > "$p/evidence/native/gopher-campaign.tsv.gz"
cp "$d"/{ANALYS.md,REPRODUCERA.md} "$p/evidence/design/"
cp "$d/FACIT.md" "$p/SPELFACIT_SPOILERS.md"
cp "$d"/results/{comparison.json,selected.json,model_validation.json,sensitivity.json,raw_agent_trials.npz,graph_*.npz} "$p/evidence/design/"
cp idle/idle-index.json "$p/evidence/idle/"
cp -a idle/{01,02,03,04,05,06,07,08,09,10,11,12,13,14,15} "$p/evidence/idle/"
find "$p/evidence/idle" -name worker.lock -delete
for c in cases/*; do
  q="$p/evidence/cases/${c##*/}"; mkdir -p "$q"
  for f in "$c"/*; do case "$f" in *.tsv|*.raw) gzip -cn "$f" > "$q/${f##*/}.gz";; *) cp "$f" "$q";; esac; done
done
for f in stress/*; do case "$f" in *.tsv|*.raw) gzip -cn "$f" > "$p/evidence/stress/${f##*/}.gz";; *) cp "$f" "$p/evidence/stress/";; esac; done
for q in side/*/ fri/*/; do
  [[ -f "$q/frames.json" ]] || continue
  out="$p/evidence/native/${q%%/*}/$(basename "$q")";mkdir -p "$out"
  cp "$q/frames.json" "$out/"
  gzip -cn "$q/audio.wav" > "$out/audio.wav.gz"
  for f in "$q"/bus-*.bin; do [[ -f "$f" ]] && cp "$f" "$out/" || true; done
done
mkdir -p "$p/evidence/native/critical"
for f in side/critical/*; do case "$f" in *.tsv) gzip -cn "$f" > "$p/evidence/native/critical/${f##*/}.gz";; *) cp "$f" "$p/evidence/native/critical/";; esac; done
cp side/*.tape side/hold-*.txt side/{budget14,fatal14}.json "$p/evidence/native/side/"
cp "$o"/rev1/fri/seed{0,1,2,3}.tape "$p/evidence/native/fri/"
cp "$o"/rev1/reset/fri-{0,1,2,3}.tape "$p/evidence/stress/"
cat > "$p/source/build.sh" <<'BUILD'
#!/usr/bin/env bash
set -euo pipefail
dasm=$(realpath "${1:?approved DASM binary}")
output=$(realpath -m "${2:?fresh output directory}")
test ! -e "$output"
printf '%s  %s\n' cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291 "$dasm" | sha256sum -c
src=$(cd "$(dirname "$0")/src" && pwd)
for build in 1 2; do
 mkdir -p "$output/$build"; cp "$src"/*.asm "$src"/*.inc "$output/$build/"
 (cd "$output/$build"; "$dasm" main.asm -f3 -ocandidate.bin -lcandidate.lst -scandidate.sym
 test "$(wc -c <candidate.bin)" = 16384
 echo 'd9f851101a209e43ee71cb5c898920d5eca860219b013eed75a95f787077c925  candidate.bin' | sha256sum -c)
done
for f in candidate.bin candidate.lst candidate.sym; do cmp "$output/1/$f" "$output/2/$f";done
BUILD
chmod +x "$p/source/build.sh"
python "$s/final-report.py" "$w" "$p"
cp "$p"/{SLUTRAPPORT.md,SPELFACIT_SPOILERS.md,BANKAR.sha256} delivery/
(cd "$p"; find . -type f ! -name MANIFEST.sha256 -print0 | sort -z | xargs -0 sha256sum > MANIFEST.sha256; sha256sum -c MANIFEST.sha256 >/dev/null; zip -q -6 -r ../MELLANRUM_REBALANCE_II_KOMPLETT.zip .)
unzip -tq delivery/MELLANRUM_REBALANCE_II_KOMPLETT.zip
(cd delivery; sha256sum *.bin *.mp4 *.pdf *.zip *.md *.sha256 > PUBLICATION.sha256)
echo PACKAGE_COMPLETE
