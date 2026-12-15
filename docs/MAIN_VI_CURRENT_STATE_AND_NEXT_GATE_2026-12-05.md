# MELLANRUM – MAIN VI – CURRENT PROJECT STATE & NEXT GATE – 2026-12-05

MAIN_REVIEWED / PR72_G_FROZEN / HEALTH_VIII_HANDOFF_PENDING / DECODER_INTEGRATION_NOT_AUTHORIZED / NO_RELEASE

Daterad MAIN VI-granskning, 2026-12-05. Endast MELLANRUM: SKOGEN SOM LYSSNAR. Detta är statusnavigering, evidensintag och planering, inte ny designcanon, produktändring, Verification eller implementationstillstånd. Användarens uttryckliga beslut inom respektive scope, godkända original och versionsbundna överlämningar har fortsatt företräde. Den gamla statusen 2026-11-23 och tidigare MAIN-handoffs är historik.

## 1. Låst utgångspunkt och egna MAIN-kontroller

Repository: https://github.com/Odourman/mellanrum
Projektmapp: https://drive.google.com/drive/folders/1rO3ZTTBgyZZhqOx1WCxevM6sE3CrvUcl
PR72: https://github.com/Odourman/mellanrum/pull/72

Produktcommit 4721d749a7c703b0b3ef860f1651c8e8fafc196e. CI-only HEAD 06c60bf17497efb67dc13763044584862d1b1831 (workflow-only). ROM SHA-256 660cb4b574ccc6ec4627457cf0033625514ff4f92a46e943ae5e95753ed29dd1. Git blob 14add788232e4c6508c1168cabca20333e5d6184. 16 384 byte NTSC standard F6, fyra banker, 128 byte RIOT-RAM, ingen extra hårdvara. Rätt källprefix: experiments/logical_forest_feasibility_lab_i/rom/. Repo-root rom/bin är äldre och får inte användas som G.

MAIN:s nya direkta kontroll: läst AGENTS.md, DECISIONS.md, CURRENT_PROJECT_STATE.md, SOURCE_REGISTRY.md, aktuella Issue60/71 och PR72-kommentarer, Drive-projektmappens listning och riktade sökningar. Hämtad GitHub-binär och Drive-binär är exakt lika (base64-jämförelse, 16 384 byte). Native CI run 47530357192 identity-native SUCCESS; endast bygg-/identitetskontroll. Specialistbyggen och emulatorresultat nedan är deras versionsbundna evidens, inte nya MAIN-emulatorprov. Lokalt containerverktyg gav åtkomstfel; inga nya fulla arkivrekonstruktioner, råloggsrevisioner eller native byggen påstås.

ROM: https://drive.google.com/file/d/1NR_xIl3wfqUiNlr7axIvm2yE91HeKad5/view
Video (utvecklarens autentiska capture, inte ny mänsklig visuell acceptans): https://drive.google.com/file/d/13UhRsw3wBy9gBeY6LETqVsgVEbcGTBqa/view
Native CI: https://github.com/Odourman/mellanrum/actions/runs/47530357192

## 2. Skyddade referenser

PR67 b48e9e09ae11ff01dbdf729c7d0dfccde75f5bf7 / 6dbc2865eebacb93a48ac82f3b1f5cae308f2224437ded23c22f26828782f364 (FRI12 gameplayreferens).
PR68 792e3b16ed47d6a44ded4c1762afe6413f5d5c20 / 8772d76fdd25dee155da9de49dcc4f7e52edfb7a830489781de5d28a943227a9 (musik B).
PR69 2c04b6f997c8c2a597d5a73fc7ef62108a4a6c23 / 7f3d5b5b1f9a3dbe23ad8e144350204175f74b07b66286c6f7335e878ad82068 (HF-Q01-fix, musikalisk referens).
PR70 8f832c50e37361b206acadeead17892875da171e / b30f68027f3b3c52686fd83526f1967ef6492a63b8aff7976d020f5e0b50bec7 (PURE fyrarumsreserv).
PR72 G enligt §1. Samtliga fem PR-heads kontrollerades LIVE: open, draft, unmerged. ROM-hashar för äldre referenser från respektive versionsbundna handoff, ej ny omhashning. Inga ändringar på frysta branches.

## 3. Design och konstnärliga skydd

THE LOGICAL FOREST PURE är experimentell utvecklingsbas, inte slutgodkänd ny canon. Ursprunglig PURE-design: 15 rum, 55 spegelpar, 2 589 planer, 105 vinnande planer och 40 424 taggade icke-terminala flygtillstånd enligt modell. G har endast huvudkartorna 03/08/11/15. Bevara planlåst provflygning, autonom uggla och recall till sten med sparade trädval, inga permanenta fel. Skydda tre akter/15 rum, barrträd, U3-uggla med lodrät näbb och tre vinglägen, två S3-symboler, fyra markörformer, negativa Närvaron, orange pil, titel, FRI SKOG och avsiktligt tvetydig coda. Ingen score/HP/vapen/boss. Bevara den valda musik B och HF-Q01-fasen. Full konstnärlig återställning och mänsklig spelbarhetsbedömning återstår. Äldre GLOBAL HOLD och SILENT FOREST är referenser, inte automatiskt aktuella PURE-regler.

Designpaket https://drive.google.com/file/d/1mPLAMhsMW8RYBYVCf5Sh1ClxrOF1-SvY/view — SHA-256 9110e7fb3827bf26b62d483f1198303de35ad413df0fda0dca244a03629bb7c4. Designrapport https://drive.google.com/file/d/13PxcakUb0WoH4pc_5KCtPcWjPwDefPcj/view. Musikfix https://drive.google.com/file/d/1LKE5uCPOPvOWO7OOAwaQw06uhpVRH9-8/view. Ägarens senare scoped order styr; tidigare Nov23-stopp har bara undantag inom uttryckligen auktoriserade uppdrag.

## 4. Specialistintag, exakt kandidat G

ROM DEVELOPMENT VI — KERNEL_RESOURCE_INCONCLUSIVE. Crown-repeat 74→72, Crown→Stem 76→72, Stem-repeat 73→72, Stem→Foot 72→71 CPU-cykler. Foot PF1L nominell sen marginal 1→10 CC, Stem PF2R 2→5 CC, Crown/Foot PF2R kvar 2 CC. 900 planer, 31 vinster/869 recalls, 692 978 emulerade frames, 864 000 idle och 400 seedade starter enligt utvecklaren. Full 15-rumsimplementation, all-path WCET och global liveness ej styrkta. Inga säkert återvunna generella ROM/RAM-byte.

Handoff https://github.com/Odourman/mellanrum/issues/60#issuecomment-7439836736 ; Drive https://drive.google.com/file/d/1gwn6eMr8Fc9CJAUj_hFY6YmWOUx1FRLt/view ; 7-part archive index https://drive.google.com/file/d/1nvgWcwO3-QJZyAdIdm8h0_cPKteofwyv/view ; 165 052 929 B SHA-256 eb7f067e2e1fe9726a6c6b9b5ef3533dc42f86776baa32179fb4f1add4f0d78c, 5035 manifestposter rapporterade.

RESEARCH — RESEARCH_ACTIONABLE_WITH_LIMITATIONS, rådgivande. Fasorakel CA/F0 mod6400, 196608 nya idleframes och 805478 tidigare analyserade övergångar utan fasfel. Case718 fel plan redan f69 före recall f703. PF2 reflected seam: tio diagnos-ROM:er, två motsatta bit7-mönster, endast c48/144 CC rätt av c46–50 i använd Stella-core. Därför inget generellt mål ≥3 CC vid sömmen; tidigare och senare gräns måste bedömas. Pack C 147 mot A175 payloadbyte, endast modell (28 byte råvinst). Bank1 raw FF539 och bank0 HighBeat/HighRem tails462 ej fri kapacitet.

RESEARCH handoff https://github.com/Odourman/mellanrum/issues/60#issuecomment-7441567653 ; rapport https://drive.google.com/file/d/1wyxzAG_6nhfhitiXA1M1UDQU3VksQQjQ/view ; ZIP https://drive.google.com/file/d/1l15I3N89SGXGm5K7ONcKqnw56ZUIkxlu/view ; SHA-256 c1ccd4965c551e97d330dee6b93b595f2852f39aed9aeceff1c5f9a30afea004 (187 manifestposter rapporterade).

PACHINKO III — ROOT_CAUSE_CONFIRMED_BOUNDED / PACHINKO_PASS_WITH_LIMITATIONS. Stella hosttimer 500ms event-clear styrkt i exakt source/disassembly och riktade A/B-prov (18/18 framprovocerade, 0/18 suppress-only, 0/18 settled). Fall718: INPT4 8C vs 0C, saknad D8 bit5 vid f69, inte bevisad recall-bitförlust. 800000 nya normala FRI-frames med 750ms startsettle, 400000 same-ROM par och 200000 PR70/G bild/PCM-par exakt; 126 stackresidue-FC skillnader redovisade. Direct cross-instance restore FAIL (457/1210 RAM/FB, 1210/1210 PCM); matched prefix 1210/1210 PASS_BOUNDED; 648 immediate same-instance rundresor exakta. Ingen generell rewind/restore- eller fysisk inputgaranti. Ingen produktinput/recall-patch motiverad. Handoff https://github.com/Odourman/mellanrum/pull/72#issuecomment-7444810002 ; rapport https://drive.google.com/file/d/1DNnJH92j3Jt3eu0hUMXPw45UJlKQNjIe/view ; arkivindex https://drive.google.com/file/d/151P0c155-wOf1PZZX-yYF1fBfjdr04XX/view ; 39 292 832 B SHA-256 0f65bb9726f657fdd867a4633e64a0c23861462a4565ff1bffa7b87ca7094e36, 139 yttre/1526 nested raw hashposter rapporterade.

VERIFICATION — AUDIO_VERIFICATION_PASS_WITH_LIMITATIONS. Två rena native builds och CI/Drive/GitHub byteidentitet, 6400/6400 faslägen, 648000 nya musikframes utan fas-/registerfel, 24/24 negativa orakelkontroller, 44597 full-oracle kortserieframes, 29244 observerade CA/F0-skrivningar. Gopher gemensam 5511-frame route och 25292/25292 ordnade ljudregisterskrivningar/relativa intervall exakt. PR69 title och PR70 route ljudparitet inom testat scope. Legacy CH1 warning/blocked, full event interleavings, full synkroniserad Gopher PCM, mänsklig lyssning och fysisk hårdvara öppna. Handoff https://github.com/Odourman/mellanrum/pull/72#issuecomment-7445550956 ; rapport https://github.com/Odourman/mellanrum/blob/25063c724178c6a65fecddfce2295cff7e97c9fa/verification/pr72-audio/REPORT_TO_MAIN_VI.md ; Drive folder https://drive.google.com/drive/folders/149VxAqmWrrLKf7lh7PFFyjI6mxR30MyK ; arkivindex https://drive.google.com/file/d/19agQUkfMb3ZWWEzbjM-mcmCh9f1-LDcP/view ; 56 916 767 B SHA-256 4b79ae3f388f4b97e8ada5e6f753e8e7315e70cb066a4cbab6e1486568f64b11, 237 manifestposter rapporterade.

## 5. Obligatoriska tekniska testkontrakt

Använd gemensam godkänd ATARI2600 TOOLCHAIN: https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F . Vid live-kontroll innehöll mappen V1-arkivet 13 614 509 byte: https://drive.google.com/file/d/1ynafxW-TcJlP6iwzGXKZRqyXzIQ43mb7/view ; rapporterad SHA-256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b. DASM 2.20.14.1, Stella 6.7.1, Gopher v0.55.0; kontrollera aktuell version och manifest, bootstrap/smokes. Separat pinned Stella/libretro 8.0_pre build8005 full source revision 8dd560091d22f9867cd9192880aa28570ed4d6db, binary SHA 2130ed1153cef66ef3f34bf9063f675f1f3342bc18320eb9ae5101743e3042df. Full reproducerbar lokal core-build fortfarande inte bevisad. Normal kallstart START_WAIT_MS=750 före första emulerade frame, kontrollera starttimer och kvalificera metod i miljön. Normal vs latched särredovisas; precondition före recall/relaunch; direct cross-instance restore underkänt för exakt RAM/FB/PCM. Bevara råa avvikelser och använd verklig SWCHA/INPT4 vid kausal analys.

Musikfas p=256*CA+F0, modulo6400, oberoende orakel från kallstart och godkänd COMPOSITION_B; kontrollera faktiska CH0/CH1-register och relativa cykler, inte gammal E0/F0 jämförelse. Skydda CA/F0, sparade D8/D9, F6/F7 guard, F8–FF stack. 262 NTSC scanlines ×76 CPU-cykler; TIA tidig/sen PF-window och faktisk pixelparitet, ingen blind förflyttning från c48. Gophers tidigare FIRE-orakel v0.55.0 begränsat; separat arkiverad Gopher verifierade FIRE, versionerna blandas inte.

## 6. Nästa gate — HEALTH VIII

Senast utfärdade HEALTH VIII-arbetsorder är FINAL BANK-AWARE LIVENESS, DECODER READINESS & LEGACY RESOURCE RECOVERY (2026-12-05). Ingen MELLANRUM HEALTH VIII-slutleverans påträffades i de granskade Drive- och GitHub-källorna. Ett liknamnigt HEALTH_VIII_FINAL_REPORT.md på Drive avser THE SKRAUN och exkluderades. Publicerad order är inte bevis på att specialistchatten startat eller slutfört sitt uppdrag.

Prioriterade acceptansfrågor: (1) bevisad bankmedveten CFG/def-use/liveness för decoder och bankgateway; (2) säkerhet för bank1 $FC01–$FE1B 539 raw bytes, A 408B tidigare bank3-harness, verklig bank1 isolerad diagnostik 15/15 kartor, all-bank reset/return och stack/WCET; (3) decoder output $80–$A0 och faktiskt scratch A1–A3 utan konflikt med renderer/prefetch, direct output om möjligt; (4) jämför total kostnad A/C/combined header, inte payload enbart; (5) utred bank0 HighBeat $F300/F400 tails 462 teoretiska bytes, TrackHigh-indirekta F3/F4 reads betyder inte free; (6) tidig/sen PF2-window i separat emulator och all-path raster/timer; (7) faktiskt disponibla resurser och netto full-campaign budget. Inget absolut krav att frigöra alla 462 bytes; om A ryms säkert behöver inte spelet blockeras av kosmetisk optimering. Inga osäkra alias, ingen skyddad stackåtervinning.

HEALTH ska använda fryst G, isolerade EXPERIMENT_ONLY-ROM:er, publicera källcommit/SHA, reproduktionsloggar, resursmatris, kvarstående unknowns och konkret handoff. MAIN granskar faktisk leverans. Ljud och input på oförändrad G behöver inte upprepas utan relevant ny risk. Ändrade experiment-SHA kräver riktade regressioner; tidigare PASS överförs inte automatiskt.

## 7. Rekommenderad fortsättning, inga nya mandat

Nu: slutför den redan avgränsade HEALTH VIII-labordern och återrapportera. Därefter MAIN-intag av actual code/ROM/evidence, net resource budget och säkerhet för gateway. Vid tillräckligt resultat föreslå separat användarauktorisation ROM DEVELOPMENT VII – BANK1 DECODER INTEGRATION på ny avgränsad gren, först fyra befintliga rum. Om kritiska grindar inte passeras, välj minsta specifika korrigering eller ett dokumenterat alternativ, inte ännu en obestämd labkampanj.

Efter separat godkänd decoderintegration och exact-SHA utvecklartest: ny uttrycklig auktorisation för full 15-rumskampanj och konstnärlig återställning. Mål 15/15 verkliga Stella/Gopher routes, 15 långa idleprov utan självvinst, 15 kritiska motprov, tydliga fyra markörformer, läsbara 1×-bilder, full autentisk video/TIA-ljud, all-path timing/stack/bank/RAM, mänsklig spelbarhet/estetik och ny oberoende Verification och PACHINKO på slut-SHA. Fysisk Atari/RetroN77 och releasebeslut separat. Ingen merge/tagg/release, ingen senare implementation här.

## 8. Granskningens täckning och begränsningar

LIVE status, huvudrapporter, relevant källhierarki, skyddade PR-heads, aktuell ROM-byteidentitet och native CI kontrollerade. Historiska arkiv identifierades i projektmappen och tidigare handoffs, men alla äldre filer, alla delar och alla råloggar har inte hämtats och återverifierats på nytt. Drive folder fetch visar högst 100 direkta barn; bredare riktade sökningar och relevanta undermappar användes. Full arkivgranskning och egna emulatorprov i denna statusrunda NOT_RUN. En tidigare Health VIII-promptfil är inte återöppnad bytevis på grund av containeråtkomstfel; den tidigare levererade arbetsordern ersätts inte av denna statusrapport. Inga nya tekniska tester eller produktförändringar. Inga ogrundade påståenden om specialisters pågående aktivitet.

Drive-kopia (samma statusunderlag): https://docs.google.com/document/d/149_IHrH1Om4TJ-lzoohj0PO2W8LLIjqmQcCQPcLCqYc/edit
