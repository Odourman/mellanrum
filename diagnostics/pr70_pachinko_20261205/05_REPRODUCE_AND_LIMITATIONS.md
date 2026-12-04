# PR70 Pachinko exact reproduction and limits

Full 36,059,868-byte evidence ZIP: https://drive.google.com/file/d/1OYIbtW9aXnsFLb7iW48zLyB2Vv3-v-jg/view
SHA256: 4fd2155f9382d0bf327c318b8874b7b88eb83a2663653488d7252d0e72070ef4.
Unzip then run: sha256sum -c SHA256SUMS.txt; unzip -t exact-archive.zip. Archive CRC and all 2240 hashes verified independently after Drive readback.
ROMS PR70 SHA b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7; PR69 SHA 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. Native DASM v2.20.14.1; Stella libretro 8.0_pre 8dd5600; Gopher executable unreleased SHA 7b12dff57fcb73154122d2477f35d9c8ae8b344649bc0faa8ff6f5663c70470b.
Independent raw Python harnesses and originals under CODE and SOURCE; full per-frame controller masks zlib CASE_xxx_input.zlib; user-authored model and original source ZIP included; actual emulator binaries under TOOLS.
Key CPU input: EVIDENCE/FRI_BUS_20/run_00/bus.tsv reference, run_08 first f618, run_19 first f621, run_99 forced f445 drop. Compare poll.tsv; generated EVIDENCE/FRI_BUS_20/ROOT_CAUSE_ANALYSIS.json. Own analyzer in CODE/analyze_first_bus_divergence.py.
Main plan matrix: EVIDENCE/natural_flights/{03,08,11,15}/offset_*/flight_*.json, 900 primary plans, exclude pilot duplicate offset_000/flight_000_004 and offset_064/flight_064_001 room15. Input CASE mask hashes and original controller-start states also included.
RAW unchanged developer big archive SHA a450d517abbe7516365e85e42d7011b6befd7f3c233cddf4b08b6a2fffac0c41 CRC + 864/864 independently checked, available on original official Drive four-part folder, not duplicated in new Pachinko ZIP.
IMPORTANT: developer gameplay and recall MP4 are named MEDIA_REFERENCE and are NOT independent Pachinko gameplay capture; no physical Atari or new full-play cold human approval.