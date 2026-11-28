#!/usr/bin/env bash
set -euo pipefail
[[ $# == 5 ]] || { echo "usage: replay.sh FAST|TRACE|REFERENCE|OBSERVE|LONG CORE ROM PROFILE OUTDIR" >&2; exit 2; }
mode=$1; core=$(realpath "$2"); rom=$(realpath "$3"); profile=$(realpath "$4"); out=$(realpath -m "$5")
[[ ! -e "$out" ]] || { echo "output directory exists" >&2; exit 2; }
printf '%s  %s\n' 2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df "$core" 4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace "$rom" | sha256sum -c -
mkdir "$out"
unset MELLANRUM_LATCHED MELLANRUM_FAST
case "$mode" in
TRACE) export MELLANRUM_LATCHED=1; exe=instrumented_replay; extra=();;
FAST) export MELLANRUM_LATCHED=1 MELLANRUM_FAST=1; exe=instrumented_replay; extra=();;
LONG) export MELLANRUM_LATCHED=1 MELLANRUM_FAST=1; exe=instrumented_replay; extra=(fast);;
OBSERVE) exe=instrumented_replay; extra=();;
REFERENCE) exe=native_replay; extra=();;
*) exit 2;;
esac
sha256sum "$core" "$rom" "$profile" "./$exe" > "$out/inputs.sha256"
printf '%s\n' "$mode" > "$out/mode.txt"
"./$exe" "$core" "$rom" "$profile" "$out/trace.tsv" "$out" "${extra[@]}" > "$out/stdout.log" 2> "$out/stderr.log"
(cd "$out"; sha256sum *.tsv *.log > outputs.sha256)
