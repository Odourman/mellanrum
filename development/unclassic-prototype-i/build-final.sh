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
 echo 'd2342d8e3f9c6b85243273fe9b772eb65b57a71b4f1d5812420dfa04531de48a  candidate.bin' | sha256sum -c)
done
for f in candidate.bin candidate.lst candidate.sym; do cmp "$output/1/$f" "$output/2/$f";done
