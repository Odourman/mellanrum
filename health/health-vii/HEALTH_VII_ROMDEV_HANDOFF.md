# HEALTH VII → MAIN VI / ROM DEVELOPMENT

**Status:** HEALTH_ARCHITECTURE_LAB_PASS_WITH_LIMITATIONS  
**Frozen reference:** PR70 V6 commit `8f832c50e37361b206acadeead17892875da171e`, ROM SHA-256 `b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7`.  
**Isolated experiment:** candidate SHA-256 `4a6caa65ad677cb73356424fa8f4de4028178818a1794151b4ee4bdc61f9c184`, NTSC F6 16,384 bytes. Not integrated, independently verified, or release-approved.

## Finding

Candidate crown-to-stem instruction path is 72 cycles versus 76 in PR70. The BPL target is same-page. Candidate crown PF hctr matches PR70; the nominal minimum deadline margin is still 1 CC at foot PF1L. A one-NOP beam calibration shifted the four crown writes +6 CC. In the exact 5,512-frame controller sequence, base-vs-candidate had 15 RAM snapshot differences, all at `$FC`, and zero input callback, framebuffer, visible-frame, or PCM callback hash differences. This is bounded evidence, not a full parity gate.

## Request to ROM DEVELOPMENT

If MAIN authorizes a follow-on implementation, reproduce this patch on a separate development branch and native-build the exact candidate before extending it. Do not copy the candidate ROM into a product branch. First investigate a separate way to increase foot PF1L margin without moving any other PF write, changing visible geometry/frame count, or touching protected FRI/music. Then run the complete exact-SHA candidate regression and parity gates. The 900-plan gameplay, 216,000 idle frames per room, 100 active starts per room, Gopher/native GUI runs, human playability, and independent Verification/PACHINKO are not done here.

## Evidence

Full report and ZIP are linked in the project Drive folder:
- Report: https://docs.google.com/document/d/14Q8N0Rp2MtOrWz98NrzI0IIjAAE1guYG/edit
- ZIP: https://drive.google.com/file/d/1fZ3wlyfLyZea4mJ6b3FNmr0UJ3Bt4MB2/view

This handoff is diagnostic only. It does not authorize implementation, integration, merge, or release.
