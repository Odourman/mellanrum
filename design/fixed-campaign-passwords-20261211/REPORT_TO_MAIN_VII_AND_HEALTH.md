# MELLANRUM – FINAL FIXED CAMPAIGN & PASSWORD SYSTEM
PUSSELDESIGN → MAIN VII / HEALTH · 2026-12-11

**DESIGN_READY / SELECTED_MAP_MODEL_PASS / PASSWORD_MODEL_PASS / MAIN_OWNER_REVIEW_PENDING / HUMAN_NOT_RUN / NATIVE_INCONCLUSIVE / NO_IMPLEMENTATION / NO_CUTOVER / NO_RELEASE.**

## 1. Mandat och källor
Användarens uttryckliga aktivering av [MAIN:s hela order](https://github.com/Odourman/mellanrum/blob/c3a3c35dbd17fc62b610a97f67f61699b8333866/docs/MAIN_VII_FIXED_CAMPAIGN_PASSWORD_DESIGN_ORDER_2026-12-10.md) gäller design, inte engine/HTML/ROM. Live AGENTS, DECISIONS, CURRENT_PROJECT_STATE, SOURCE_REGISTRY och skyddade PR kontrollerade. Main vid intag e22c048833c45d619c913913f13fa6c1885c5949. Välj en redan godkänd karta per slot; ingen omordning eller ny geometri. Ägarbeslut ersätter score/record/randomisering för framtida design, inte historiska R3/G1-filer. Tidigare oberoende R3-audit [7545325289](https://github.com/Odourman/mellanrum/issues/78#issuecomment-7545325289); [R3-artintag](https://github.com/Odourman/mellanrum/blob/a0ea373c92dba8b120bc9137c6c00c93a516d947/docs/MAIN_VII_BLACK_PRESENCE_FOREST_FRAME_INTAKE_2026-12-10.md), [G1-intag](https://github.com/Odourman/mellanrum/blob/7bbdb4eebe315a89c837a55924c622162a91acb7/docs/MAIN_VII_G1_NATIVE_COLOR_INTAKE_2026-12-10.md). F2 helram målbild, inte godkänd/native-kvalificerad. Svart negativ Närvaro, grå sten i glänta, gröna träd, U3/Music B skyddade.

Faktiska Drive-byte verifierade i analyze.py. Originalens SHA-256, CRC och manifest:

| Original | SHA-256 | Kontroll |
|---|---|---|
| [R3 JSON](https://drive.google.com/file/d/1FZKG9SX3TdDva8JYqyprBDwhwP2e8wx4/view) | 46d8f43c39cebdce68a88285ce1ece0b4e8749ca6a7cd0e017e22b966644ccb7 | exact R3 ZIP member |
| [R3 refinement ZIP](https://drive.google.com/file/d/1xM5pAH_Wi461IyoTyj-kKZyeB-WmH6OW/view) | 014d55e8204509876b9d166516675674280094bc030aae336c4d367fb09c4e74 | 36/36 |
| [Independent audit](https://drive.google.com/file/d/1yKllb3ngDi5a5X8ZOI-2JK2s8mg6ynOh/view) | d109bbc8ff2af2529883c7db342d074241051f10653776ceae830934c2bf24c1 | 7/7 |
| [Playable R3](https://drive.google.com/file/d/1AMK0CBrPlxSkikbEHKTn5eYWS2flIWVQ/view) | ecf418b8104f7d09a1c3f30ad362e8e2edbd4236c75cc948e3100ce6b0ae2b29 | 94/94; HTML SHA 7d39257bc8c2e0e96e75bff48d4cf8fa05b6390bf0b793adb2d6055e25e2a089 |
| [Black Presence/forest art](https://drive.google.com/file/d/1OFjwH9EUZnoRIwA2Zl68a9MuDUBqDZ0a/view) | 5559b17f6f553e18f47d96ce7ef5334cd273f96429c2d5c488489a35816ee7a0 | 307/307; exact R3 JSON |
| [G1 source](https://drive.google.com/file/d/134atcqJoJiEvbWs-tuOdiUhpmVivCQdX/view) | c48dd9943d3a328c1e5515a4cb43cec9008e34540eae1b627e73e813a0b03499 | 48/48; geometry23/23 |

G1 source c6bd78c308fd0755fd02e030c8fcaad0ec02cb82, publication 5d02a951681fa7eba3e3667e2a5fe8afef6befe2, frozen ROM da784d0b1ced1f69493398c03a39433e881ce55bff0e0f26c6dbd36ee4ce81cf, 16384B F6. This is a cited frozen reference, not a new binary test. All originals stay unchanged. `FIXED_CAMPAIGN.json` contains exact 15 original map objects, exact 8 rejected original objects, ordered runtime IDs, natural starts and code list. G1_SELECTED_MAP_PROJECTION.json contains exact old native map records incl historical L/PF for comparison only (not active score contract). No geometry editing.

## 2. Selection method and rationale
Reuse audited graph G and original geometric definitions, regenerate reachability and shortest distances, compare entire states/edges/dist to locked prototype oracle; separate direct step/ray transition expression cross-check all edges. 21,526 states / 86,104 edges, 23/23 exact. Compare every shortest path, lexicographic global minimum nondeflecting two-move returns (pair-return measure as previous audit, not general repetition), pre-win actual owl-caused patrol change count (relative to no owl), constructive stop count, maximum recovery and three absorbing Markov policy distributions. No score objective, no anti-memorization, no new map search. Unweighted random legal moves, 80% greedy Manhattan +20% uniform (ties uniform), 50% uniform+50% uniform distance-decreasing oracle. These artificial policies are not a human skill model. Exact finite-horizon absorption probabilities and sparse linear solve (I-Q)t=1; long expectations have rare-trap tails, so no-reset mean not a prediction of play duration. Uniform/greedy P1000 match prior audit; reusing earlier auditor is not fresh independent verification. Free reset now costs nothing; plausible exploratory player chooses to reset, absent in these policies. `comparison.json` includes all 23, complete metrics and witnesses, not player-visible. Decision is a reasoned multiobjective choice, not a proven global human optimum.

### Exact progression
| Room | Source | Act | L | Pedagogical function |
|---:|---|---:|---:|---|
| 01 | 01 | I | 1 | Slide stops at Presence; immediate wordless introduction. |
| 02 | 02 | I | 2 | Change axis and plan the patrol step; overshoot is not a win. Recovery risk 26; free FIRE. |
| 03 | 03 | I | 4 | Clockwise fallback choices, four shortest routes. |
| 04 | 04 | I | 5 | Pass target; actual pre-win deflection necessary, avoid direct-goal fixation. |
| 05 | 05 | I | 6 | Combine slide-stop with patrol manipulation. |
| 06 | 06 | II | 7 | Required two actual pre-win deflections on every win. |
| 07 | 07B | II | 8 | Cross-axis routing without obligatory pendling, rest after06. |
| 08 | 08 | II | 9 | Dense forest, many routes and lower recovery distance; visual stress. |
| 09 | 09 | II | 10 | Spacious planning, patrol timing instead of compulsory deflection. |
| 10 | 10B | II | 11 | Force at least one actual deflection; four multi-exit fallback events on shortest routes. |
| 11 | 11B | III | 12 | Mandatory manipulation and constructive shadow stops; recovery relief before late rooms. |
| 12 | 12 | III | 13 | Multiple shadow stops and same-axis anticipation, bounded recovery. |
| 13 | 13 | III | 14 | More open strategic branching; multiple valid solution styles. |
| 14 | 14B | III | 15 | Three actual deflections on every shortest route; no pair returns on any shortest route. |
| 15 | 15B | III | 16 | Target adjacent, apparent direct approach overshoots; every win requires >=3 actual pre-win deflections, final constructive stop. |

Seven fixed nonvariant slots01–05,08,13 are preserved per order. 06/07/09/10/11/12/14/15 pair decisions:

| Slot | Choose | Main justification and trade-off |
|---|---|---|
| 06 | A | Both zero-return optima; A forces two pre-win deflections, B can avoid all; 25 vs27 max recovery. A's uniform completion only8.69% vs77.11% at1000 moves, oracle50 P50 .552 vs .902, long tails. Deliberate teaching spike, not proven easier. Free reset/07B relief; test carefully. |
| 07 | B | Shortest pair returns3→0, four optima vs1, max recovery17 both, trees12→10; B's actual deflection optional on nonoptimal routes vs A mandatory1. A causal strength is already taught by06. |
| 09 | A | Both allow nondeflecting solutions; A requires two multi-exit fallback events vs B one. Greedy1000 99.52% vs4.22%, B oracle50 P50 .515 vs A .430, recovery22 vs24. Choose A for varied phase-planning without severe naive directional trap before10B; not claim universally easier. |
| 10 | B | Mandatory deflection0→1, minimum optimal fallback1→4, paths311→10; max recovery22→24, shortest returns0–6→2–6. B can solve with zero pair returns at13 moves (vs11 optimum), no score penalty now. Greedy1000 52.44→24.61%; explicit late-II challenge, human risk. |
| 11 | B | Same all-path minimum deflection1, optimal min1→2, constructive stops min_all1→2; recovery22→17, states957→312. Greedy1000 76.16→99.84%. One more tree; densely packed, native black/forest readability check. |
| 12 | A | Same tree/stone geometry, max recovery19, both minimum optimal deflections2. A guarantees >=4 shadow stops on shortest routes vs B >=2; returns0–2 vs0–5, 11 vs342 optimum strings. B has slightly better uniform/knowledge policy, A selected for sharper causal geometry and bounded repetitions. |
| 14 | B | R3 revision: shortest returns2–4 (A)→0, min_all returns2→0, optimal deflections2→3, recovery27→25. Uniform1000 2.51→36.10%, greedy81.91→82.75%. |
| 15 | B | R3 revision: mandatory prewin deflections0→3, shortest returns2–6→0–2, global min1→0, uniform1000 0.04→5.14%, greedy14.80→8.66%; recovery26→27. Prefer elegant intentional manipulation over one additional drag. |

Selected 13,978 states / 55,912 directional edges, all recoverable, L total133 and strictly increasing 1,2,4,5,6,7,8,9,10,11,12,13,14,15,16. 905 shortest strings summed across separate rooms, 7 rooms require actual pre-win deflection on ALL wins (04/05/06/10B/11B/14B/15B). Only01 solvable with frozen Presence, none without Presence. 15/15 exact recovery witnesses replayed; 15 suffixes 120 graph wins/1,357 accepted moves. No score, so L/witnesses strictly test/diagnostic data, never user UI. Worst recovery 27. 02/04 early difficulty spikes are real model diagnostics, not grounds for out-of-scope change. 08/11B useful respite; 13 open branching; 14/15 culminating challenge. Do not equate strict L increase with human monotonic difficulty. All unused maps archived byte-equivalent JSON objects (07,10,11,14,15,06B,09B,12B); old R2 B14/B15 remain in original R3 archive as history, not part of 23.

## 3. Password design
14 stable codes for rooms02–15 only. New game always starts01. 0000 reserved invalid and initial editor value. No 01 code needed; no completion/FRI code. Codes are fixed by destination, not by player, time, seed or direction sequence. Record them on paper. Public navigation codes, NOT access security or proof of prior completion. Any valid code can be used after cold boot. They load exact initial owl, hunter, heading, map, act and render state, not partial progress. Same code forever within this fixed design version; no save hardware or persistent user data.

| Destination | Code | Two packed BCD bytes (hex) |
|---:|---:|---|
|02|1908|19 08|
|03|1392|13 92|
|04|2719|27 19|
|05|9038|90 38|
|06|9180|91 80|
|07|9702|97 02|
|08|2091|20 91|
|09|3809|38 09|
|10|1820|18 20|
|11|3082|30 82|
|12|8290|82 90|
|13|8029|80 29|
|14|2930|29 30|
|15|9271|92 71|

Search: 600 deterministic shuffled greedy selections among distinct digit codes with no leading zero, no consecutive adjacent numerical digits, Hamming distance >=3. Objective minimize max/sum circular digit change cost from0000, then distribute leading digits/digits. Chosen max7, sum79 (mean5.64) digit changes, plus 3 right movements and 1 FIRE = 8–11 fresh actions from editor via shortest edit path. Digits wrap 9↔0. Not a global optimum claim. All pairs Hamming>=3, any 1 or 2 wrong digits cannot yield another valid code; 504 single substitutions and84 pair transpositions directly checked. Transposition of any two positions rejected (all four digits distinct). 14/10,000 valid, 9986 invalid; exact code lookup 65,536 packed byte pairs incl nondecimal nibbles (invalid rejected). 28 bytes raw table, destination from zero-based pair index+2. No checksum routine necessary. Do not store decimal integer without preserving four positions. No implicit success after typing 4th digit; explicit fresh FIRE.

## 4. Implementation contract (logical design, not new engine)
Title is only MELLANRUM (MEL-032), no score/code/record digits there. Fresh FIRE opens separate menu with two clear choices START and KOD (minimal labels only, not title itself); default START. Up/down toggles once per fresh direction; left returns TITLE. Fresh FIRE on START loads room01 directly; on KOD opens CODE_ENTRY at 0000, cursor first digit. Returning from editor to menu selects KOD. Returning to title and reopening defaults START. No automatic new game if input invalid. Separate UI treatment from game/coda.

| Mode | On entry / display | Fresh input and next state |
|---|---|---|
| TITLE | Single word MELLANRUM, no counters | FIRE → MENU |
| MENU | START / KOD, clear selected row | U/D toggle; L → TITLE; FIRE → PLAY01 or CODE_ENTRY |
| CODE_ENTRY | KOD, four large digits, stable underline/outline at cursor, small left/back cue at first position | L/R shift (L at first exits to MENU; R at last clamps); U increments / D decrements selected digit mod10; FIRE lookup; valid loads PLAY at destination, invalid remains here and keeps digits/cursor |
| PLAY | Existing geometry/rules/U3, no HUD score/code or counter | cardinal move exactly as R3; FIRE local reset, incl during flight; after settled win → WIN_REVEAL |
| WIN_REVEAL | Solved tableau, existing win feedback, 30 nominal NTSC frames (0.5s, not timeout or difficulty) | Ignore commands, track held input; automatically to CODE_SHOW (room<15) or WIN_FINAL |
| CODE_SHOW | KOD + next room's four large digits, no room number/score or timer; optionally subtle static prompt | Indefinite until fresh FIRE → exact next room; direction ignored |
| WIN_FINAL | Solved final tableau, no password | Fresh FIRE → CODA |
| CODA | Preserve 720-frame ambiguous coda timing/approved artistic direction, no score/result/password | All input ignored except RESET; completion → TITLE, no result screen |

KOD label distinguishes password from room number; no adjacent room numeral. Code screen must remain indefinitely, no automatic skip, avoid flashing numerals. Error cue `FEL` or stable explicit invalid marker, no password display blink; design selects text FEL below digits, stays until next valid editing/navigation action or reset, not timeout. Error doesn't clear digits or cursor; no wrong-code sound redesign. On right clamp clear error only if accepted edit action (model clears even clamp, harmless). LEFT on first digit is explicit cancellation, no hidden state/room mutation; editor reopened 0000. No joystick autorepeat, 8–11 actions for actual codes justifies simplicity. No code change on diagonal, no moving cursor by releasing one side of diagonal. No held FIRE repeats, no auto passage from title to game or code screen to next room. Underline separate from digit and nonflickering; final native labels/layout/contrast need actual art/technical review. Accessibility/test manual can state menu controls, no solution hints. Wordless gameplay remains intact.

Input contract sampled once/frame: console RESET highest priority (cold/warm logical restart TITLE, clear room/editor, no saved progress); SELECT no new behavior (ignore in this campaign, separate FRI decision); held RESET stays TITLE. Fresh FIRE priority over simultaneous directions. Consume directional event only when prior frame joystick neutral, exactly one cardinal now, FIRE now and prior frame released. Invalid masks incl diagonals ignored; releasing one axis not neutral, no event. All screen transitions, room load, local FIRE reset and automatic reveal/coda completion disarm input until one full neutral sample (joystick neutral AND FIRE released). This includes entering PLAY via valid code; no queued move. On PLAY busy, direction ignored and latch updated, FIRE cancels and reloads current natural map; no score/cost. On settled win immediately lock out local reset and enter reveal; before settle FIRE cancels even if internal owl logical target on stone. Win test remains after both phases. If FIRE fresh same frame as potential settle, FIRE priority → reset, no win. No idle auto-victory. After reveal held FIRE cannot skip password. Code lookup returns destination only if exact both packed bytes; invalid 0000 and all other invalid code values never change current progress. 15 has no next code, no room16, no record/result. On coda complete return TITLE disarmed; no hidden FRI unlock.

Music B: keep composition, tables, clock/parity progression and existing movement/deflection/settle/win/restart/advance cues. Non-game screens use G1 non-game base-volume path, CH1 quiet as existing title. Preserve clock continuity across menu/editor/reveal/code display; no restart or randomization when editing/password displayed. Clear/age pending SFX at mode transition in a way that cannot replay stale cue on resume; design chooses clear remaining cue before CODE_SHOW/MENU/entry, trigger existing advance cue only on actual room load (except initial title/start choose existing start behavior). 30-frame solved reveal allows prior 14-frame win cue to complete. Coda mode retains G1 special bass/duration. Actual mode predicates currently rely on `title==2` for coda, nonzero title for base music/quiet CH1, `won` for win volume and `slot` for act dynamics. HEALTH must explicitly map new mode enum without changing music tables/phase, avoid aliasing with old value2 and stale SFX. No new music; no claim exact native PCM across changed screens. Test continuous trace and actual audio.

## 5. Data and HEALTH integration (no implementation permission)
`FIXED_CAMPAIGN.json` authoritative candidate data after MAIN/owner approval. `rooms` has source IDs and original G1 source indices; new runtime index is 0..14 sequential, slot determines act (0..4,5..9,10..14). No A/B runtime branch. Generate logical occupancy as 6 bytes/room, bits1<<(x), y*8+x grid, ESWN 0..3, preserve exact maps and all movement transitions. All 23 G1/HTML source map projections match original geometry, exact G1 projection includes historical L/PF; remove score-only L from runtime. `HEALTH_TEST_WITNESSES_SPOILERS.json` for automated testing only; not in ROM or manual. Regenerate pointer/color/geometry tables from chosen exact records, do not hand-edit ROM or assume old indices still valid. Render title special board offset15 not23; regenerate all MapPF/text/title/coda/stone-column selection and boundary checks. Preserve G1 col6/12 edge trim only where applicable (12A retained); render frame design F2 unresolved, do not insert false blockers or move grid.

Actual G1 generator tables `work/generate_logic.py`, `work/generate_art.py`, `work/r3.asm`, `work/music_b.inc` inspected. Raw data comparison, not free bytes certificate:

| Table family | G1 logical bytes | New logical design | Delta |
|---|---:|---:|---:|
| MapOwl/Shade/Dir/Stone/L/Occ + occupancy |276|165|-111|
| VariantBit/VariantMap |30|0|-30|
| ScoreLo/Hi |42|0|-42|
| Packed password table |0|28|+28|
| Four PF low-pointer tables incl one special board |576|384|-192|
| MapPF |24|16|-8|
| 16 terrain templates |512|512|0|
| Net of above |1460|1105|-355|

Potential removal of 689 bytes of old LowBCD0/1 and HighBCD0/1/2 conversion tables (256+256+3×59), since packed decimal code eliminates score conversion; **only a candidate** after reference audit, no double-count or assumption that space contiguous. Existing 3×5 glyph data/renderer may be reused; four digits, focus cue and menu labels new UI design, not a tested native kernel. Alignment, page-safe pointer indexing and bank3 near76-cycle paths can offset savings. R2 historical row-dictionary subset: 36 game/41 with provisional title vs43/48, 1137 vs1368 logical bytes; this is a DIFFERENT representation, not additive to G1 355. No new R2 vectors. G1 A30 uses different factorized 30-line templates, F2 art unresolved. All 15 maps preserve stone columns of selected original geometry, check actual per-column raster paths. Model space reduction isn't measured native reclaim.

RAM candidates: G1 `spent,limit,totalLo,totalHi,recordLo,recordHi,recordCode,seed,codeSelect,selected,roomLo,roomHi` are former score/variant state (12 named byte addresses; verify liveness and other uses). New editor data two packed BCD bytes, cursor 0..3, error flag, input-arm flag, mode, reveal counter; may overlay game-only scratch only after verified mode-liveness, cannot assume free RAM. `slot/map` still used for act/map selection, no silent reuse; `frame` needed for music, not remove with RNG. G1 `title`, `won`, `winView`, `codaLo/Hi`, `fireprev`, `joyprev` semantics must be reconciled with explicit contract. `text` scratch $C0–FB and game-only $80–E0 envelopes conflict by mode; guard and stack must be independently qualified. No new allocation, code or ROM, no toolchain smoke on design-only scope. HEALTH after separate activation: native DASM, approved shared toolchain actual SMOKE_PASS, 16KiB F6,128 RAM,262×76; static and dynamic worst case, bank/stack/reset/gateways, full real Stella and Gopher; all15 starts, every password, all 10000 decimal invalid/valid and all packed nondecimal in opcode model, all legal input masks/holds/release, 15 natural wins/idle/critical adversarial each, both code navigation and full run, actual code screen indefinitely stable, visual/PCM/audio regressions. Confirm actual savings with map/listing and bank usage, not model estimate. Protect frozen G1 and current art directions.

## 6. Reproduction and evidence levels
`python analyze.py /path/to/originals` → comparison.json and analysis.log, `python passwords.py` → table and 10k vectors; `python finalize.py /path/to/originals` → exact selection and witnesses, summary. Standard library + NumPy/SciPy. Actual logs in package; Python version in environment.txt. Tests model only: all 23 graphs/86,104 edges, selected 55,912 edges, no dead, 15 suffixes (120 wins; 105 next-code displays +15 final paths), 15 recovery witnesses, 10,000 full abstract code editor paths, 65,536 BCD values, 32 fresh/held masks×300, FIRE priority, cancel, wrap, reset, invalid preserve, 30-frame reveal and held across transitions. Model UI uses abstract settled_win/coda_done events, not actual game engine, HTML or hardware execution. A first test harness held-FIRE assertion mistakenly released via tap before testing held; fixed to sample held without neutral, final tests pass. No browser build, native build, emulator, actual human tests, independently reviewed new UI or resource reclaim. FRI separate. Current protected R1/R3/G1/PRs untouched. Author chose exact maps, values, menu layout/30-frame reveal and input latch policy within scope, pending MAIN/owner review. Do not activate HEALTH or later roles through handoff. MAIN review exact artifacts, then separate authorization for coordinated integration with approved art. Human pilot: focus 02/04/06/10B/15B and readability of dense08/11B, observe whether free reset changes frustration; no automatic map revision.
