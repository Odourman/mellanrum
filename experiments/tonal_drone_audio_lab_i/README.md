# TONAL DRONE AUDIO LAB I — v2
Separate audio-only experiments derived from frozen FRI12 b48e9e09ae11ff01dbdf729c7d0dfccde75f5bf7. No release or merge.

A Constant Root, B Harmonic Forest (provisional musical recommendation), C Unsettled Forest. All standard 16384 byte F6 NTSC.

ROM SHA256:
- A: `64183d5cc9fe052d81e234f995f0ea70b2adf59be567e5ebbf3f31550dbf6db1`
- B: `8772d76fdd25dee155da9de49dcc4f7e52edfb7a830489781de5d28a943227a9`
- C: `24d9724cf23d7a9da603224d46a739d20c1c9ba7a3b4045584b41ad7d9fa4534`

Build each variant from its directory with `python3 rom/f6/build_f6.py --out build1` using native DASM 2.20.14.1. Compare to rom/bin. Frozen source remains available from base commit. Tool scripts expect the layout of the evidence archive, not tools/ directly.

Developer evidence: three full Stella main replays each exact selected logical state/framebuffers vs FRI12, B alternate and recovery also exact; B full native Gopher 10226 complete 262-line frames and 15 room wins observed by debugger. Normal FRI profile 1 once diverged; four controlled frame-latched profiles exact. Presence channel 1 final register triples preserved across 480 observed campaign frames. New ROM audio intentionally differs. Full long stress, physical hardware, independent verification, listening and full all-path proofs NOT_RUN.
