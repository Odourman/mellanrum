# Track B – Visual G exact maintainable symbolic reconstruction

For review by MAIN VII, 2026-12-10. No new ROM bytes, no G1 lab, no cutover/merge/release. Start with `src/README.md`, `MEMORY_AND_RENDERING_CONTRACT.md`, then `reproduce.py` and `tests/README.md`.

Use the common approved Atari 2600 kit, fresh actual SMOKE_PASS. The normal reconstruction build is **source-only**: it requires no old binary and no binary patch. The frozen G in `provenance/` is used strictly for final comparison. `python3 reproduce.py --dasm /path/to/kit/bin/dasm --out new-builds` creates two independent clean directories, regenerates art, assembles and verifies the exact G bytes. `python3 src/generate_logic.py --check` independently recreates the parent logic tables. The reconstruction has new descriptive labels/comments; the historical original G workspace is not recovered. See the report for scope and remaining tests.
