# PACHINKO – THE LOGICAL FOREST V6 / PR70 final testchain recovery (2026-12-05)

**Role:** PACHINKO diagnostic only. Frozen PR70 commit 8f832c50e37361b206acadeead17892875da171e, exact 16,384B NTSC F6 ROM SHA256 b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7. Protected PR69 ROM SHA256 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068. No ROM, source, music, original model, merge or release change.

**Disposition:** PACHINKO_PASS_WITH_LIMITATIONS for the completed diagnostic test cases; **PACHINKO_INCONCLUSIVE for full 15-room integration, all-path 76-cycle safety and physical/human final acceptance**.

## Actual readback-verifiable evidence

Complete 119,769,531-byte ZIP, SHA256 af3f0d90c85bacc0bde2d99eb147bd39c6970094fc1ac79fc27c11f7d0f982d3; 2,690 ZIP entries; CRC and 2,689/2,689 internal SHA256 file hashes PASS. One-piece upload exceeded the Drive connector limit, so four unmodified byte-range parts uploaded. All **four downloaded back**; rejoined exact original SHA, CRC and internal file manifest all pass. Full ZIP may also be supplied as a local conversation download.

- [part00](https://drive.google.com/file/d/1lENoVxAFC6nEz3Tt7lluQt65rWbz9f1N/view)
- [part01](https://drive.google.com/file/d/1F_WlupId-Q1NGGyQfSc56O_I_Mg1_MH2/view)
- [part02](https://drive.google.com/file/d/1N3mjTYk4BoMO3iak8XCZTN6bLiovvv1d/view)
- [part03](https://drive.google.com/file/d/1SdFQJrKtl2tWyFpcGl-OcQ_PZbMLcFeO/view)
- [manifest](https://drive.google.com/file/d/1TDeZ-Vv2Xfp-p_V-TzQmEHM_s0sxEpDb/view)
## Reassemble official evidence
Fetch part00, part01, part02, part03 with original filenames, then concatenate in ascending numeric order, e.g.:

    cat MELLANRUM_PR70_PACHINKO_FINAL_TESTCHAIN_RECOVERY_EVIDENCE_2026-12-05.zip.part0* > MELLANRUM_PR70_PACHINKO_FINAL_TESTCHAIN_RECOVERY_EVIDENCE_2026-12-05.zip

The final ZIP MUST be exactly 119,769,531 bytes and SHA256 af3f0d90c85bacc0bde2d99eb147bd39c6970094fc1ac79fc27c11f7d0f982d3. Check the per-part hashes in manifest, ZIP CRC and 2,689/2,689 entries from SHA256SUMS.txt. The actual Drive parts were downloaded back and the entire ZIP was reassembled; full-byte SHA, CRC, and inner manifest independently PASS.

Within ZIP, REPORTS/ includes full handoff, input/graphics/FRI/TIA/stack/recall/design and issue matrix; LAB/ contains executable test source, actual raw Gopher log, native Stella-C hook traces, 16 original 50k FRI TSVs, 900 original 1x PNGs and mask files, the old failed case25 and all independent successes. Source ORIGINAL PR70 and PURE approved archive copied, together with the protected PR69 bytes; 96MB original developer ZIP NOT duplicated (official reference remains in previous project Drive).
