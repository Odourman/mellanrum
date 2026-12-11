# MELLANRUM Artistic & Harmonic Polish Lab
Authorized isolated HEALTH experiment, 2026-12-11. No cutover/merge/release/FRI SKOG. Frozen base publication 7398fa9289da1eb4b19c4d89c51319f91b071a9f SHA256 94788af5eded164d0844c70fbe6cad025d355633b6e2dbe5a9853dfd7b3aa696.
Use shared approved ATARI2600 TOOLCHAIN after actual SMOKE_PASS. DASM 2.20.14.1. From this directory:
```
python3 generate_logic.py
python3 generate_art.py
python3 generate_logic.py --check
/path/to/approved/dasm r3.asm -f3 -DDAMAGE=0 -or3.bin -lr3.lst -sr3.sym
/path/to/approved/dasm r3.asm -f3 -DDAMAGE=1 -odamage.bin -ldamage.lst -sdamage.sym
sha256sum r3.bin damage.bin
```
Expected control: 8ebcb2aa371376005ae277d29b56146fcbd76650edffb6f2a6917bde1621f908
Expected harm: 6a0dbf5c00f449ae1d818539461f1f436fda8c9cc76c5b1ab18c6e135096ae6f
Both 16384B standard F6/NTSC. No binary input. DAMAGE=0 preserves bank1 exactly; DAMAGE=1 separate experiment, settled stone win takes precedence, 2 consecutive legal glides stopped by Presence, 30-frame feedback then room-local reset, safe glide clears. Keep all geometry/codes unchanged. Harm is not approved canon. Original CH0 tables and U3 masks unchanged. New CH1 chord-tone policy in native source. Historical extract_art_reference.py not a build step. No synthetic image/audio as evidence. See lab report and evidence manifest for test scopes and limitations.
