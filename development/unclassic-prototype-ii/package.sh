#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
exec 9>delivery/.package.lock
flock -n 9 || exit 0
test -e evidence/classic-idle/INDEX.json
python tools/native-reduce.py . >evidence/NATIVE-RESULTS.json
python tools/delivery-report.py . >delivery/SLUTRAPPORT.md
python tools/static.py . evidence/native/tested.bin build1/candidate.sym >evidence/STATIC.json
ROOT="$PWD"
T=$(mktemp -d "$PWD/delivery/payload.XXXXXX")
mkdir -p "$T"/{rom/src,evidence/{audio,native/gopher,build,classic-idle},media,tools}
cp delivery/MELLANRUM_UNCLASSIC_PROTO_II_NTSC_F6.bin "$T/"
cp STEG_FÖR_SPELTEST.md TEKNISK_KÄRNA.md REPRODUCERA.md delivery/SLUTRAPPORT.md "$T/"
cp src/* "$T/rom/src/"
cp tools/*.{cpp,go,py,sh} "$T/tools/"
cp -a model "$T/"
cp delivery/MELLANRUM_UNCLASSIC_PROTO_II_{GAMEPLAY.mp4,KARTKATALOG.pdf,KARTKATALOG.png} "$T/media/"
cp evidence/media/{TIA.wav,NATIVE_PIXELS.json,metadata.json} "$T/media/"
cp evidence/{NATIVE-RESULTS.json,STATIC.json,PF-row-index.json,sequence.json,SOURCE_COMMIT.txt,github-readback.log,smoke-qualified.log} "$T/evidence/"
# Redact only cloud workspace prefixes on the delivery copies; leave original logs unchanged.
sed -i -E 's@/workspace/scratch/[[:xdigit:]]+/@./@g' "$T/evidence/"{smoke-qualified.log,github-readback.log}
cp evidence/build{1,2}.log build1/candidate.{sym,lst} "$T/evidence/build/"
cp ../cabin-rebal/inputs/kit/kit/VERSIONS.txt "$T/evidence/build/toolchain-versions.txt"
cp ../unclassic-prototype/delivery/payload/evidence/tools/{observer-final.so,fixture_frontend.py} "$T/tools/"
cp -a evidence/directed "$T/evidence/"
cp evidence/{directed.log,stress.log,try.csv,try.tape} "$T/evidence/"
cp -a evidence/native/stress "$T/evidence/native/"
cp evidence/native/{batch-*,saturation-diagnostic.*,panel.*,PANEL.json,ROM.sha256} "$T/evidence/native/"
cp evidence/native/gopher/* "$T/evidence/native/gopher/"
cp evidence/classic-idle/{run.log,INDEX.json} "$T/evidence/classic-idle/"
for k in $(seq -w 1 15); do
 mkdir -p "$T/evidence/classic-idle/$k"
 cp evidence/classic-idle/"$k"/{frames.bin.gz,run.log,result.json} "$T/evidence/classic-idle/$k/"
 cp ../unclassic-prototype/idle-classic/"$k"/idle.tape "$T/evidence/classic-idle/$k/"
done
while IFS= read -r p; do cp -a "audio/$p" "$T/evidence/audio/"; done <audio/PUBLIC_EVIDENCE_LIST.txt
cp audio/{PUBLIC_EVIDENCE_LIST.txt,FINAL_AUDIO_MANIFEST.sha256} "$T/evidence/audio/"
(cd "$T/evidence/audio"; sha256sum -c FINAL_AUDIO_MANIFEST.sha256 > "$ROOT/delivery/AUDIO_VERIFY.log")
find "$T" -type d -name __pycache__ -exec rm -r {} +
(
 cd "$T"
 find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
 zip -q -6 -r "$ROOT/delivery/MELLANRUM_UNCLASSIC_PROTO_II_COMPLETE.zip" .
)
cp "$T/SHA256SUMS" delivery/SHA256SUMS
python - "$ROOT/delivery/MELLANRUM_UNCLASSIC_PROTO_II_COMPLETE.zip" <<'PY' | tee delivery/ZIP_VERIFY.log
from pathlib import Path
import zipfile,hashlib,sys
z=zipfile.ZipFile(sys.argv[1])
assert z.testzip() is None
M=dict((ds[1].removeprefix('./'),ds[0]) for s in z.read('SHA256SUMS').decode().splitlines() if (ds:=s.split('  ',1)))
names={s.filename for s in z.infolist() if not s.is_dir()}
assert names==set(M)|{'SHA256SUMS'}
for name,h in M.items():assert hashlib.sha256(z.read(name)).hexdigest()==h,name
print(len(M),'SHA256 entries match; all file CRCs clean.')
p=Path(sys.argv[1]);print(p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
PY
