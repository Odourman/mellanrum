# MAIN VI – C2 independent qualification intake, 2026-12-06

Disposition: MAIN_C2_INDEPENDENT_DECODER_ACCEPTED_BOUNDED / GLOBAL_TECHNICAL_CLOSURE_INCONCLUSIVE / NO_FULL_CAMPAIGN_AUTHORIZATION.

This is MAIN's intake and recommendation, not a new user decision, independent test, production authorization or release. C2 PR73 HEAD fb2106d2e733fec30c37b2405309ff8ac8f7d091 and G PR72 HEAD 06c60bf17497efb67dc13763044584862d1b1831 verified live unchanged, draft/unmerged. C2 product 14ed7b58eeae0a8acf08bd0e8b2215987b3eb370, 16384B NTSC F6 SHA256 b0ef79f5ed5ce420c5b35243ecb9f1aba1069677f7486eccd5676172b2f19751; G SHA256 660cb4b574ccc6ec4627457cf0033625514ff4f92a46e943ae5e95753ed29dd1. C2 primary technical development reference; G protected fallback.

## Evidence intake
MAIN read live AGENTS/DECISIONS/CURRENT_PROJECT_STATE/SOURCE_REGISTRY, PR73/72 and actual immutable verification report and bank audit:
- https://github.com/Odourman/mellanrum/blob/38ec3ab15d220d4576f7957ca78e5f0b8725fe57/verification/c2-targeted/REPORT_TO_MAIN_VI.md
- https://github.com/Odourman/mellanrum/blob/38ec3ab15d220d4576f7957ca78e5f0b8725fe57/verification/c2-targeted/BANK1_SOURCE_AUDIT.md
- https://github.com/Odourman/mellanrum/pull/73#issuecomment-7458840440
- https://drive.google.com/drive/folders/1AsznGOXzrWu7hPSMEiJVxSm3uJzHotl9
- https://drive.google.com/file/d/1jmXdLyM-8nDusFLJSVeAEC0BNHUIt21M/view

Drive folder and three actual download receipts, sizes 20000000/20000000/7138540 checked. Local execution error prevented fresh MAIN reconstruction/hash/CRC and raw trace audit in this intake. Archive 47138540 B SHA256 42e886959cc2e60529bb7a9a76dae01c6ebb51037e3ea1ffa7de2ea673613978, 475/475 manifest and CRC reported by VERIFICATION, not newly independently repeated by MAIN. No new MAIN native build or emulator run. Previous MAIN C2 developer-archive integrity checks remain separate.

VERIFICATION reported two native C2 builds equal GitHub/Drive/CI and toolchain SMOKE_PASS, 67935 complete frames in 19 cold profiles, 452 gate calls, 9944 allowed decoder writes, 493970 bank events, 257101 SWCHA/77805 INPT4 reads exact; 0 audit errors, SP min F8, no post-startup guard writes. New G/C2 route 5512 callbacks each exact RAM/FB/PCM/input/cycles, 4/4 wins, 720 coda. 2887764 stereo sampleframes each, raw 11551056 B SHA 3dce1c2c0968a4ef870c5da1b0a45a90a6742d9995e1bfc966b68d734df7a4b4. Gopher pair timeout: only 1707 common complete frames and 7686 exact register writes, full new route NOT_RUN. Model-only 15 base projections, 900 legal plans, 3642 prefixes, 24576 phase suffix cases, 496 invalid equivalence-class controls (not exhaustive 65536 mode/room pairs). Previous developer tests not new independent frames.

## MAIN decision and limitations
Accept C2_TARGETED_VERIFICATION_PASS_WITH_LIMITATIONS and GLOBAL_TECHNICAL_CLOSURE_INCONCLUSIVE. Changed decoder function, local call domain/liveness, bank return and measured timing accepted bounded. Source induction supports room {2,7,10,14}, mode1 call and phaseAge0..3, including unchanged ignored carry; no demonstrated product defect. Not a global machine-level proof.

VBLANK max load→first INTIM 2604 (G2452). Actual worst first read followed by zero at 2695: 91 elapsed cycles; first-zero lower observed threshold 2689 gives nominal 85 cycles against that threshold, not guaranteed extra work/slack or all-path WCET. Model validated 5511 complete reference periods and decoder-prefix/suffix domain conditional on seed state and suffix assumptions; non-decoder global paths open. Do not prescribe an arbitrary four-tick target or blindly add code to worst path.

Bank1 new span FCCB–FE05: source argument prefetch F220–F5DF, dictionary F000–F21F, expected glyph targets FE1C+, but all machine-level legacy/index/pointer/dummy-read closure remains open. Actual decoder local writes qualified. Full RAM liveness/stack proof and fresh forced all-bank reset open. 12 critical PF positions unchanged within observed profiles, physical window not proven.

Resource: non-FF per bank 4037/3373/4082/3962 (total 15454, 930 FF bytes, NOT free capacity); raw bank1 gap fragments 202+22B; no certified generic reclaimed bytes. Naive 15-room expansion +539B =55 per-room tables +132 padded pair lists +352 foot masks, excluding logic/art. 44 bytes old reference fields potential only. The 175B packed map payload already includes all 15 maps, but remaining runtime pair/Presence/echo/render metadata are four-room specific. This is a material fit question, not proof of impossibility. Prior G and C2 audio evidence bounded; complete synchronized Gopher PCM, legacy CH1, human and physical remain open.

## Recommended next gate (separate authorization needed)
Do not repeat broad unchanged stress campaigns. Do not declare global closure or start full campaign. Recommend a single focused ROM DEVELOPMENT VIII architecture/readiness assignment, after explicit user authorization, on separate C2-derived branch: first derive concrete bankwise 15-room resource plan from original PURE 55 pairs/packed records; explore compact shared pair/metadata data and safe generation of masks from decoded rows rather than duplicating 32B per room. Compare actual net ROM/RAM/cycles including gateway and refresh. Preserve current four rooms and music. Close critical current-scope legacy access/address invariants (including dummy reads), all relevant timer deadlines, and local/global liveness dependencies; use a minimal bounded correction only when demonstrated necessary, with independent review on changed SHA. No arbitrary broad legacy reclamation; no automatic deletion of live data or gameplay compromises. If no safe fit, deliver concrete blocker/alternatives. A successful feasibility/hardening milestone is not authorization to activate 11 additional rooms. MAIN review and separate user authorization required for Full Campaign & Artistic Restoration. Final SHA independent Verification/Pachinko, full 15-room trials, human/physical and release separate.

No product modification or implementation started by MAIN. No merge/tag/release.
