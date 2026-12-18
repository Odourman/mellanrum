#!/usr/bin/env bash
# Exact-reproduction gate. Arguments: approved-DASM absolute path and new output directory.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
dasm=$(realpath "${1:?approved DASM}")
out=$(realpath -m "${2:?new output directory}")
sha=bdb2815763295a46c2459c43e4e605f6de803c78ebf2bddd31cfd35f94672a7b
printf '%s  %s\n' cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291 "$dasm" | sha256sum -c
test ! -e "$out"
mkdir -p "$out"
for n in 1 2;do
 mkdir "$out/build$n"
 cp "$here"/src/{*.asm,*.inc} "$out/build$n/"
 ( cd "$out/build$n"; "$dasm" main.asm -f3 -ocandidate.bin -lcandidate.lst -scandidate.sym
   test "$(wc -c < candidate.bin)" = 16384
   printf '%s  candidate.bin\n' "$sha" | sha256sum -c
 ) > "$out/build$n.log" 2>&1
done
for f in candidate.bin candidate.lst candidate.sym;do cmp "$out/build1/$f" "$out/build2/$f";done
cp "$out/build1/candidate.bin" "$out/MELLANRUM_FINAL_CANDIDATE_NTSC_F6.bin"
(cd "$out"; sha256sum MELLANRUM_FINAL_CANDIDATE_NTSC_F6.bin build1/candidate.lst build1/candidate.sym > MANIFEST.sha256)
