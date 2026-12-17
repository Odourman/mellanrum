#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")" && pwd)
dasm=$(realpath "$1")
out=$(realpath -m "$2")
test "$(sha256sum "$dasm" | cut -d' ' -f1)" = cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291
test ! -e "$out"
mkdir -p "$out"
for n in 1 2; do
  mkdir "$out/build$n"
  cp "$root"/src/*.asm "$root"/src/*.inc "$out/build$n/"
  (cd "$out/build$n"; echo "$dasm main.asm -f3 -or3.bin -lr3.lst -sr3.sym"; "$dasm" main.asm -f3 -or3.bin -lr3.lst -sr3.sym; test "$(wc -c < r3.bin)" = 16384; echo "a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284  r3.bin" | sha256sum -c -) | tee "$out/build$n.log"
done
for f in r3.bin r3.lst r3.sym; do cmp "$out/build1/$f" "$out/build2/$f"; done
(cd "$root/src"; sha256sum *.asm *.inc) > "$out/source.SHA256SUMS"
echo BUILD_PASS_EXACT_DF
