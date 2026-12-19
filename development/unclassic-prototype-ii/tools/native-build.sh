#!/bin/bash
set -euo pipefail
if (( $# != 3 )); then echo 'Usage: native-build.sh /absolute/path/dasm /path/to/rom/src /new/output/directory' >&2; exit 2; fi
tool=$(realpath "$1");src=$(realpath "$2"); out=$(realpath -m "$3")
mkdir "$out"
for n in 1 2; do mkdir "$out/$n"; cp "$src/"*.{asm,inc} "$out/$n/"; (cd "$out/$n"; "$tool" main.asm -f3 -ocandidate.bin -lcandidate.lst -scandidate.sym) | tee "$out/$n/build.log"; done
cmp "$out/1/candidate.bin" "$out/2/candidate.bin"
test "$(wc -c <"$out/1/candidate.bin")" -eq 16384
sha256sum "$out/"[12]/candidate.bin
