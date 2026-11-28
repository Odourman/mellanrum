# MELLANRUM PR62 – oberoende verifiering, 2026-11-28

**Roll:** oberoende VERIFICATION. **Status:** `INDEPENDENT_VERIFICATION_INCONCLUSIVE`, med flera `PASS_BOUNDED`, två rena `BUILD_PASS` och inga bekräftade nya PR62-specifika releaseblockerande ROM-fel inom utfört scope. Inte en releaseattest.

Exakt PR62 Draft-HEAD: `c983df385fef2181b5bde09e92e34090b97bf520`, ROM `SHA256 4d48a19e81f4d50e86fbda406deacd081b6fb72e0f7a7da9cc9e547c3f7d1ace`, 16384 B NTSC F6, Git blob `333661a74384397cc9442a299fccc45b56ba21d6`. PR61 commit `cc549ee106be4fe1ec801eedeb00c677ec5c37e1`, ROM `ef23e846b6b5ed9ba120ffbced01670d1bd29cf7b8cb2d0dcce841820bb81bf8`. PR58 commit `c4ca55d6a2ed8e6dc6f7790b0e5ced998011e28a`, ROM `4d14a6c8a886962f0ab5def14e69309676bc5dacb805c7aeca2ab1ff225cf7d5`. PR62 open/draft/unmerged vid LIVE-kontroll. Inga produktändringar.
## Beslutsunderlag i kortform

- Två nya rena native DASM-byggen **exakt PR62**. ROM Git/Drive-identitet och 11520 oförändrade score-original bekräftade.
- Kritiskt input-/reproproblem **VERKLIGT**: 15/20 PR62 kalla Stella-replays av samma 1337-rutors joystickspår avviker i RAM, först f179–530; frontend input_state-värden identiska. PR61 avviker också. 2/2 Gopher CPU/RAM-samplingsloggar identiska. Det är **inte** fastställt att verkliga 6507 SWCHA/INPT4-read är lika; orsak fortfarande INCONCLUSIVE.
- Nya 18714-f PR62 Stella 15/15+coda/titel PASS_BOUNDED; ny Gopher helkampanj timeout/NOT_COMPLETED. Egen samma-metod 18714-f digital puls PR61 **509**→PR62 **4**. Inget CRT/human evidence.
- FRI 60 cold 240-f original 4 faser×5 per 3 ROM:ar: PR62=PR61 PCM 4/4 faspar; PR62/PR58 och PR61/PR58 har exakt samma PCM-differenser, PR62 tillförde inte denna *korta* skillnad. Långa strict PR62/PR58 PCM kvarstår FAIL och kausal attribution INCONCLUSIVE.
- Statisk stackmodell PR62 max4 JSR/8 byte, 2 bytes reserv under antaganden; Stem13 75/76, 1 cykel marginal. Gopher bank1 POKE-test endast diagnostiskt. All-path raster/RIOT/TIA och ny scoretiming marginal INCONCLUSIVE.

**Rekommendation:** Behåll PR62 som användarspeltestkandidat, **inte verifierad release**. Isolera CPU:ns faktiska inputregisterläsningar vid första Stella-divergens innan ny kodpatch. Separat PACHINKO på samma hash för inputfas, inte bred slumpfuzz först. Ingen ROM-modifiering, merge/tag/release.