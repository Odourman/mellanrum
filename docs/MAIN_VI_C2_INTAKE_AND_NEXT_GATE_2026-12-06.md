# MELLANRUM – MAIN VI – C2 intake and targeted closure – 2026-12-06

**Disposition:** MAIN_REVIEWED_C2_BOUNDED / DECODER_INTEGRATION_INCONCLUSIVE / C2_FROZEN_FOR_TARGETED_QUALIFICATION / NO_FULL_CAMPAIGN_AUTHORIZATION.

This is a technical intake and planning record, not new canon, independent verification, authorization of another implementation stage or release. MAIN recommends C2 as the next qualification target; G remains the protected fallback.

## Exact identity
PR73 open Draft, unmerged; source 14ed7b58eeae0a8acf08bd0e8b2215987b3eb370; workflow 5380ff9346e21d2096043869fc83991a858e4198; published HEAD fb2106d2e733fec30c37b2405309ff8ac8f7d091. 16,384B NTSC F6 SHA256 b0ef79f5ed5ce420c5b35243ecb9f1aba1069677f7486eccd5676172b2f19751; Git blob 6e56882a2b71ffc45a6a49d83602e6b6aa20a28a. Exact prefix experiments/bank1_decoder_integration_vii/rom/. G PR72 head 06c60bf17497efb67dc13763044584862d1b1831 unchanged. G ROM SHA256 660cb4b574ccc6ec4627457cf0033625514ff4f92a46e943ae5e95753ed29dd1. Protect all prior references.
PR: https://github.com/Odourman/mellanrum/pull/73
ROM: https://drive.google.com/file/d/11jD7wTaReOMyNn5eMQzMSHUxgyxhl09M/view
Developer handoff: https://github.com/Odourman/mellanrum/issues/60#issuecomment-7456828074
Report: https://docs.google.com/document/d/19w3klJDTBHqLHARrY9TJT93h5pvBURYN/edit
Video: https://drive.google.com/file/d/11Tu0FnXorzoNQqIVSEkBk7jj2SH1cddz/view
Index: https://drive.google.com/file/d/1_OKBpH6_sNU8KRUcdQOzPwhGXqTQx88P/view
CI: https://github.com/Odourman/mellanrum/actions/runs/47643964127 job146064510794 artifact15985680601. Workflow and binary added after source; no product source changes in that comparison.

## MAIN actual intake
Fetched and reconstructed all nine Drive parts. Verified all part sizes/SHA, complete ZIP 171096650 B SHA256 84ed0ebe656f12b2d706ee065130e638a1045729aca5cd9c57eb5d6278bdb435, CRC, 4624/4624 manifest hashes (4625 archive entries including manifest). Drive ROM own SHA matches published C2; GitHub/Drive actual bytes equal; archive ROM and both downloaded CI native build ROMs byte-identical. CI archive CRC PASS. G own SHA confirmed. Actual bank comparison: bank0 and 2 identical; bank1 298 changed positions/+298 non-FF, bank3 104/−1; total 402 changed positions/+297 non-FF. No certified generic reclaimed bytes. Read actual pinned assembler for LFLoad/LFRecall and DirectMapDecode, and archive closure, liveness, timing and test matrices. Direct trace comparison G/C2: 5512 callbacks, 5511 complete 19912-cycle periods; zero differences in stored RAM, full/visible FB, PCM, input mask, callback hash and cycle delta. These are audits of delivered logs, not newly executed emulator tests.

## Technical assessment
C2 direct projection of A-format base rows, stoneY, exitY, owlDir/renderDir to B0–B7/C0/C2/BE/BB; existing E3/E4/EB/EC scratch. No full-record output over pfbuf, no A4 dispatch, no ackType sentinel or prefetch relocation. Real calls LFLoad/LFRecall, dedicated FE00 bank3 LDA $FFF7 → FE03 bank1 JMP FD99 → FF96 bank3 return → FF99 RTS. Legacy pair/Presence/echo/render tables still live. The 15 packed maps are present, but complete runtime support remains only four rooms 03/08/11/15. Compared with HEALTH VIII lab +406 non-FF, C2 +297 (109 fewer). HEALTH full-record diagnostic H was reported to have 4772 visible and 5511 PCM differences; not a product alternative. C2 pre-render direct projection is a distinct solution, not reuse of rejected full-record pre-render route.

Developer reported bounded PASS: 900/900 plans 31 wins/869 recalls and 13390 ticks, 864000 idle, 400 cold stress seeds, 800000 FRI callbacks, 432000 complete audio frames, 4/4 natural Stella/Gopher, 15/15 full diagnostic maps; failed restore profiles and invalid original echo409 retained. Independent C2 verification NOT_RUN. Prior G's independent audio and PACHINKO PASS do not transfer to C2 automatically. Three inherited workflow failures reported; native C2 job verified successful, no blanket CI pass claim.

## Remaining critical findings
1. VBLANK: MAIN recomputed first INTIM reads from raw timer.tsv. G minimum 4 ticks, max load-to-first-read 2452 cycles; C2 minimum 2 ticks, max 2604 cycles, worst observed frame3324 room15 load. Nominal 128 cycles, not guaranteed exact slack; prescaler/underflow and remaining instructions matter. Overscan minimum20 unchanged (coda33). 16 decoder entries observed; reported hotspot-to-return 279–280 cycles, excludes full entry/exit. Need finite reachable-path WCET proof for current four-room scope, including coincident events, actual timer phase and kernel deadlines. No requirement to prove not-yet-implemented future rooms now.
2. Bank1: new code/data span FCCB–FE05 (315 bytes), 298 non-FF added, former FF not automatically free. Prove all reachable direct/indexed/indirect accesses, pointer bounds, cross-bank continuation, stack and reset; verify no legacy readers consume new data accidentally. DirectMapReject sets carry but callers do not check it; prove valid room/mode at all actual callsites or propose minimal correction if reachable rejection. LFIndex requires one of four room IDs; prove domain.
3. Full global liveness and TIA early/late window not certified. Local alias conflicts improved; remaining static/actual bus proof must be tied to current scope. Do not shift PF2 for arbitrary margin.
4. Full campaign resource feasibility still open: no generic reclaimed bytes; remaining tables are live. Establish net estimate for expanding pair/Presence/echo/render machinery without starting implementation.

## Recommended next step (not authorized by this record)
Freeze C2 as qualification target, G fallback. One focused read-only/diagnostic independent technical qualification of C2, preferably VERIFICATION with bank-aware reachability, current-scope WCET and targeted adversarial actual bus/timer tests; involve HEALTH only for a specific correction proposal if necessary. Use settled normal input 750ms, qualify actual SWCHA/INPT4 and restore preconditions, exact ROM and current approved ATARI2600 TOOLCHAIN with mandatory shared X11 bootstrap if needed and actual SMOKE_PASS. Reuse valid developer evidence, do not repeat broad unchanged campaigns unnecessarily. No product modifications during verification; if concrete failure, separately scoped ROM DEVELOPMENT correction. After sufficient closure MAIN may recommend separate user authorization of full 15-room campaign/artistic restoration. Final-SHA independent Verification/Pachinko, full synced Gopher PCM, remaining CH1/physical/human gates still open. No merge/tag/release.

MAIN review limitation: no own fresh native build/emulator/hardware run or artistic viewing. Archive integrity and selected raw evidence were verified; not all individual behavioral logs were semantically re-audited. No product code changed by MAIN.

Drive copy: https://docs.google.com/document/d/1qq-kt8R_H1IFxQd75MgvHtQzWqCaXHAdKLYRk6fIeGM/edit?usp=drivesdk
