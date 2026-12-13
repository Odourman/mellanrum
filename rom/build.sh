#!/usr/bin/env bash
# Reproducible, unchanged POLISH production-candidate build. No generator/patch.
set -euo pipefail
root=$(cd "$(dirname "$0")" && pwd)
[[ $# -eq 1 ]] || { echo 'Usage: DASM=/path/to/approved/kit/bin/dasm bash rom/build.sh NEW_OUTPUT_DIR' >&2; exit 2; }
out=$(realpath -m "$1")
if [[ -e "$out" ]]; then echo "Output must not exist: $out" >&2; exit 2; fi
assembler=$(realpath "${DASM:-$(command -v dasm)}")
expected_dasm=cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291
expected_rom=82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe
printf '%s  %s\n' "$expected_dasm" "$assembler" | sha256sum -c
(cd "$root/src" && sha256sum -c ../SOURCE_SHA256SUMS.txt)
mkdir -p "$out"
(cd "$root/src" && "$assembler" main.asm -f3 -o"$out/MELLANRUM_NTSC_F6.bin" -l"$out/MELLANRUM.lst" -s"$out/MELLANRUM.sym") | tee "$out/build.log"
test "$(wc -c < "$out/MELLANRUM_NTSC_F6.bin")" -eq 16384
(cd "$out" && printf '%s  MELLANRUM_NTSC_F6.bin\n' "$expected_rom" | sha256sum -c && sha256sum MELLANRUM_NTSC_F6.bin MELLANRUM.lst MELLANRUM.sym build.log > SHA256SUMS.txt)
printf 'DASM_SHA256=%s\nDASM_PATH=%s\nROM_SHA256=%s\nSOURCE=POLISH:7c3339d760db94c23e1fa56881a8cc842b91872f\n' "$expected_dasm" "$assembler" "$expected_rom" > "$out/identity.txt"
echo 'BUILD_PASS_EXACT_POLISH; emulator not executed by build.sh'
