# MELLANRUM TEST TOOL LAB I — final publication
Diagnostic infrastructure only; parent PR62 c983df385fef2181b5bde09e92e34090b97bf520, ROM 16384 B SHA256 4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace (experiments/global_hold_final_polish_ii/rom/bin/MELLANRUM_16K_NTSC_F6.bin, blob 333661a74384397cc9442a299fccc45b56ba21d6).
No ROM or product source changes. No release/merge or independent verification.
Original full evidence: https://drive.google.com/file/d/1D9tUIdSbBkQPaxakvrgB2_8ZP0AEuuwQ/view (24683523 B, SHA256 a2050aefcbb505cf654c351cab962730a28fcfaa17f1319b1d8e3820b8e60858).
REPLAY_TOOLS.zip SHA256 52db7af2066964e36cb5a7a511ba7641ca1ca8a8b9c3dddbf022927d934b010d, Git blob 8685ddf04deb493a50d3727211e422005c4a3f9f. Exact original scripts and profiles, not rebuilt/edited. See full report in evidence ZIP. Core binary and ROM from original PACHINKO dependency https://drive.google.com/file/d/1-Wfbw2P4DPjH4eIy-WEvdfxkLZSjBfwj/view. Linux x86_64; exact Stella core SHA256 2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df. No other core works with the binary-offset instrumentation.
## Quickstart
Extract REPLAY_TOOLS.zip into a fresh folder. Extract PACHINKO ZIP into a separate directory. Run:
```sh
cc -O2 -Wno-deprecated-declarations src/instrumented_replay.c -ldl -lcrypto -o instrumented_replay
cc -O2 -Wno-deprecated-declarations src/native_replay.c -ldl -lcrypto -o native_replay
# CORE and ROM are absolute paths to TOOLS_BIN/stella_libretro.so and ROMS/PR62_NTSC_F6.bin
bash replay.sh TRACE "$CORE" "$ROM" profiles/paced.mask out-trace
bash replay.sh FAST "$CORE" "$ROM" profiles/random.mask out-fast
bash replay.sh REFERENCE "$CORE" "$ROM" profiles/random.mask out-reference
bash replay.sh OBSERVE "$CORE" "$ROM" profiles/random.mask out-observe
bash replay.sh LONG "$CORE" "$ROM" profiles/long100k.mask out-long
```
Copy replay.sh from this directory to extracted tools root. Distinct output directories required. FAST disables bus/poll logs but retains FB/PCM hashes; TRACE logs actual device read return values and event state. REFERENCE uses unmodified core with no hooks; OBSERVE uses hooks but normal input semantics; LONG disables FB/PCM hashing as well. All modes require exact core and PR62 hash for this qualification. Later ROMs require separately qualified identity, not editing the pin silently.
Prior results: 20/20 paced, 20/20 random, 8/8 idle with RAM/FB/PCM and controller bus agreement; 3/3 each negative control; 15/15 campaign plus coda/title (18714 frontend calls). New long cold run: 100000/100000, 0 observed boundary errors, normal exit, 48.778449s, 15744 KiB RSS. Not an exact VSYNC/raster audit.
## Source-built experimental path
Upstream full commit 8dd560091d22f9867cd9192880aa28570ed4d6db. source_patch.py adds opt-in MELLANRUM_SOURCE_LATCHED=1 to libretro only and MELLANRUM_SOURCE_TRACE=1 to CPU bus read path. Stock semantics remain default; no binary hook needed. Workflow builds stock and patched separately and runs controls. Until actual build and results have been read back, SOURCE_BUILD_NOT_RUN/INCONCLUSIVE. Source patch is not a general upstream bug fix. Root trigger remains inconclusive; historical synthetic input transition mechanism observed. Never treat latched replay as asynchronous physical controller behavior.
