# MELLANRUM fixed campaign / forest-frame HEALTH lab
Experimental NTSC standard F6 16384 bytes. Not a release or product cutover. G1 source c6bd78c308fd0755fd02e030c8fcaad0ec02cb82 frozen. Approved fixed campaign design 15a6d837c761c37a7d4acc35afe5e3edf4d07d36, art 7fa2ffa5d26190245ee3718eaa0700a19378628c. Build with the approved ATARI2600 TOOLCHAIN after actual SMOKE_PASS. In this directory:

```
python3 generate_logic.py
python3 generate_art.py
python3 generate_logic.py --check
/path/to/approved/dasm r3.asm -f3 -or3.bin -lr3.lst -sr3.sym
sha256sum r3.bin
```
Expected SHA256 `94788af5eded164d0844c70fbe6cad025d355633b6e2dbe5a9853dfd7b3aa696`. No binary input. `locked_maps.json` is the exact selected G1 map projection; the unused historical L/PF metadata is not used as score or runtime map variants. `password_table.json` supplies both code tables. `art_g.json` supplies current terrain, original U3, black directional Presence. Old palette and glyph metadata may remain in the model but no score/record UI is generated. `extract_art_reference.py` is historical only, NOT a build step. Do not run historical integration scripts as a build step. All F6 gateways remain fixed. Current source deliberately retains page alignment and some unused legacy symbols to avoid changing proven bytes. Owner art review and independent verification pending. FRI SKOG separate.
