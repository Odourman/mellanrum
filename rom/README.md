# MELLANRUM — production candidate / ROM DEVELOPMENT XI

Candidate: unchanged POLISH, not release or cutover. Authorized by MAIN VIII work order `69c19b312a2e65477b5d8410f967a49146e720cd` and owner's explicit activation.
Frozen executable source: `7c3339d760db94c23e1fa56881a8cc842b91872f`, original source archive SHA256 `aea88b6f86a30cc27824e6a97769852901cfb2b35beb8339e1ba675da450d533`.
ROM: 16384 bytes, NTSC, standard F6; SHA256 `82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe`; Git blob `d6f5b554e4a181f9ddef8cb12cd65e621d1e7224`.
- `src/main.asm` is original `r3.asm` renamed without byte changes. All eleven transitive includes are exact. No generated asset step. Do not define DAMAGE.
- `reference/` preserves non-build JSON inputs and unused music_b.inc; production bank0 uses music_original.inc only. Do not regenerate or substitute assets.
- `bin/MELLANRUM_NTSC_F6.bin` is published by native CI only if exact identity verified.
- Build with approved common kit V1: https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F . Archive SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b. DASM 2.20.14.1 executable SHA256 cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291. Verify kit, run its bootstrap and actual SMOKE_PASS (X11 helper if necessary); independently qualify any project test adapter.
- From repository root: `DASM=/absolute/path/to/kit/bin/dasm bash rom/build.sh "$PWD/build1"` and separately `... "$PWD/build2"`. Both output directories must be new. Compare BIN bytes with cmp and the published CI artifact. Listings/symbols/checksums are created alongside the binary.
- Title opens menu with NEW GAME and CODE ENTRY. No active FRI SKOG menu or legal runtime mode in POLISH; no change or removal in this integration. Preserve all prior FRI sources. The four-marker requirement from old control designs is not applicable.
- Owner accepted alternative A: constructive Presence may visually merge with Rupture (observed worst contrast 1/79). No contrast or music change. Narrow legal-state timing bound preserved; no new optimization.
- Evidence authority and outstanding independent/human/physical gates are in the RD XI handoff report. No claim that a build job runs gameplay. No merge/cutover/release.
