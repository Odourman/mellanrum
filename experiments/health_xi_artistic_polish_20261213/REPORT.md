# MELLANRUM: HEALTH XI → MAIN VIII

Date: 2026-12-13. Disposition: HEALTH_XI_PARTIAL / BUILD_PASS / bounded laboratory evidence / NOT_CUTOVER_READY. No merge, production integration, release, or independent verification. Primary order 4d1392e03c516a946b61562ab71837139a122d9e. Source publication 7c3339d760db94c23e1fa56881a8cc842b91872f, isolated branch experiments/health-xi-artistic-polish-20261213. Existing CONTROL, FAST PREP and CODA262 untouched. PR 76/77/79/80 remain open draft/unmerged; their heads are 765ced0c9a3d4a65965ef55f05b906ed5a9dc467, f40169ce036bf31d9f983941e613c3320cc46de8, 6e0c253b8b8e4556e2f5cea99b3237d0a3b757a5, 93cc894a14627c6efd0e5260ac5db9dbc394c0ae respectively.

## Identity

All variants 16,384 bytes standard F6. Each built twice with native DASM 2.20.14.1; byte-identical repeat. Actual shared kit SMOKE_PASS on second attempt via provided X11 wrapper; first regression smoke timed out, preserved as negative infrastructure evidence. Stella 6.7.1, Gopher2600 v0.55.0. Baseline rebuild matches protected bytes exactly. Build commands and offset ledgers in builds.json and variant build_summary.json. Source package SHA256 aea88b6f86a30cc27824e6a97769852901cfb2b35beb8339e1ba675da450d533. Source commit tree contains 145 file paths / 67 unique locally verified Git blobs. All changed source and binaries are in isolated path only.

| Variant | SHA256 | Purpose |
|---|---|---|
| baseline | 68d638b3b248cf8672ef90f8f131a23f5389feb6f0a50941309bceb7d569bbfc | Protected CODA262 identity |
| visual | 326dae87d30f8d775f151cf9c0eb822f0c45c433e99b01d9116b9058e228ce7a | Palette + border tables only |
| polish | 82d793896fa7afd86d61ea72fbdd6e36a0af8c2706afb193b0628b28394c0fbe | Preferred laboratory variant; unchanged audio |
| cue | a6c13edcc4a34567af2ada14006a4205522aa6ee443183524a449f4e38f1755c | POLISH + two specified CueF byte changes |
| fm | 654ef6618c3b943738f7319085aaa651ef038fe6797a063da82ba2d0990b1e8e | POLISH + specified ProfileF[6] byte change |

POLISH preserves bank0/1 exactly; banks 2/3 have 47/222 changed bytes. Selector uses bank2 tail +36 allocated bytes. Two masks in bank3 tail cost 210 allocated bytes including page-safe padding; 815/50 bytes remaining before bank2/3 reserved gateways. No new RAM symbols or JSR. Old shared labels remain fixed except PrepEnd/DataEnd; old reset vectors and gateways exact. Exhaustive mathematical ROM lookup check: 645120 reads, 3584 mask/Y combinations. Maximum extra selector cost +16 CPU cycles on inspected paths, not global frame WCET. Opcode executor maximum logic path observed 1208 cycles, min SP $FB; not hardware-wide bound. Existing coda kernel and music data unchanged, natural Stella reached coda and returned to title; no full 1200-frame native measurement in the new candidate. Existing rupture geometry/tables untouched. Preserve prior evidence under its own SHA, not as evidence of new SHA.

## Executed on POLISH SHA (except where explicitly labeled)

- 47,144/47,144 10B34 transitions checked by opcode executor: 27,652 safe, 18,112 blocked, 1,064 fatal, 316 terminal. 1,064 each fatal priority+reload / precontact FIRE / RESET contact checks. Not a Gopher-native test count.
- Native Stella GUI: 15/15 rooms natural joystick, local fatal and reload, coda/title return, 14/14 password entry, 149/149 mask/pose pixel checks. No TIA audio recorded from Stella.
- Native Gopher: 672/672 stationary raster witnesses at 262; 4/4 start banks; 8/8 event timing incl tail; 38/38 directed death samples at 262 with expected pointer/timer checks and guard bytes. Actual initial state injection used for directed diagnostics. 28/28 representative fatal cases across 15 rooms, 1458 traced raster samples at 262. Adapter positive/negative controls preserved. 3/15 critical negative room tests PASS; room04 harness timeout after 120 seconds; remaining uncompleted, not a game failure finding.
- Native Stella diagnostic captures: 67 matching prior exact-SHA images, 67/67 palette-only comparison, 1,112,804 changed pixels all RGB 93,18,143 -> 41,19,153. Same pose/phase, not all moving overlap. 8 intrusion diagnostic captures. Death captured after initial injected state, shows gradual dissolution; capture indices not calibrated frame boundaries and final image not asserted to prove reload. Separately Gopher timer/mask/guard trace verifies 36 countdown frames and reload. Actual masked pixels not inferred from source bit count.
- Natural Gopher GUI video 79.87 s H264 480x360, audio MP3 32k mono. 10 rooms won, began 11B. Harness frame clock timeout (4796->4854 instead of required 80 frames). Graceful exit, actual native recording; visible image confirmed. NOT a full campaign. Separate natural headless debugger route timed out at 1200s (6236 scheduled frames / 167 intended checkpoints); no PASS assigned.
- Audio comparison: actual native Gopher PCM recordings of same intended playback input, but the replay did not demonstrate target CueF indices or ProfileF[6] execution. Playback did not terminate on scheduled panel power-off; manually interrupted to finalize. First 25s extracted from each WAV are sample-identical SHA256 of PCM ba055bc728d8422dff172544df2b15f9e43283832d1afd455e3e82b8981c7101; peak 2978 (signed 16-bit), RMS 1603.41. Authentic recording is not successful A/B target qualification. Keep original audio in preferred variant. No recommendation to adopt alternatives without register trace and actual listening. Cue and FM builds are independent alternatives, not silently combined.

## Open gates and recommendation

Full Gopher 15/15 + continuous raster, full native 1064 fatal/367 equality, 376 shield/uncover, 15 critical negative, 15 x 1800 framewise idle, full moving visibility, entire legal-path bank/reset/stack/register/RAM-liveness, measured RIOT/CPU timing including peak combinations, global worst-case cycle closure, interactivity/audio comparison and priorities, exact coda trace, full longplay with audio are NOT closed. Full stress suite not run or incomplete. No physical hardware test or independent Verification/Pachinko. The previous toolchain smoke did execute its prescribed checks; it is not these project-specific gates. The runtime contention and harness timeouts limited qualification. Neither failure to complete nor successful samples establish whole-game PASS. Recommend retain POLISH as preferred isolated laboratory candidate and keep CODA262 frozen. MAIN VIII must not authorize production integration based on this partial evidence alone. Verify outstanding gates on POLISH exact SHA; no new renderer or scope expansion. All current test processes stopped. No merge/release/cutover. No automatic follow-on implementation.

## Intake provenance

Raw archives downloaded and SHA-256 verified before extraction; internal manifests 1403 prior, 840 engineering, 46 oracle and 29 artistic entries = 2318. All six artistic reference assembly excerpts match actual baseline. Exact locked inputs:

- CODA262 baseline ROM: 68d638b3b248cf8672ef90f8f131a23f5389feb6f0a50941309bceb7d569bbfc.
- prior source/evidence: c23f34879e069cd27de664b7119987749f8311901d204268a528b250beeb7dba.
- engineering: d47ce28b3c0b7ad9c2e2750e8eec9af3a57ba6460134d66fa40ec219baa548e8.
- artistic source: 7c34a672a5d6dcc00231d96526d13b995be2ed2a42988e9b4502f953bbfa195d.
- 10B34 oracle: 58d98ef91393e4475c6efafb329de735ef40afbdcec37852fd2eeffe79ac8002.
- shared toolchain: b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b.

Source bundle includes all complete assembly variants and reproduction scripts; existing source archives/oracle and kit required by adapters must be restored in the hierarchy given in source README. Evidence ZIP contains raw results and scripts, images, actual incomplete Gopher video, inconclusive audio clips and preserved timeouts. Do not mix with older SHA.
