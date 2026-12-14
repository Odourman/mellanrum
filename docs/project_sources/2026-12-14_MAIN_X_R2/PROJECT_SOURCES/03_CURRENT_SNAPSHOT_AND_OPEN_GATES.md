# Aktuell snapshot och öppna grindar

Snapshot: 2026-12-14 | MAIN X R2 | MELLANRUM. Orienteringsmaterial, inte självständig canon eller arbetsorder. Kontrollera alltid senare livebeslut.

**REVISION_III_OWNER_SELECTED_UNTIMED / PUSSEL_LOGIK_SOURCE_ONLY_AUTHORIZED / OWNER_FORWARD_REQUIRED / INDEPENDENT_AUDIT_PENDING / FIRE_POLICY_PENDING / A1C_AND_REV_I_II_III_FROZEN / PR82_FROZEN**

[Ägarval och auditorder](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7715407697) efter "Ok, fortsätt". [MAIN X mottagning](https://github.com/Odourman/mellanrum/issues/87#issuecomment-7715292657). PUSSEL LOGIK har mandat till oberoende SOURCE_ONLY-granskning; ingen leverans mottagen vid kontroll. PR82 bekräftat open/draft/unmerged med oförändrat head. Ingen ny product ROM, native/HEALTH, RD XII, merge eller release.

| Objekt | Låst identitet | Klass |
|---|---|---|
| PR82 | HEAD 2a4807612b193496eb534669199ce20634f63d70, draft/open/unmerged vid kontroll | Fryst produktintegrationsreferens |
| A1C | source 37d611642f0f6aff39724f3028f91d7220c7ca31, ROM SHA256 74a2f4a2cfee616debcfbe57ecb72aea5944d0a249cf9c3e26c0d89885de7390, 16384B F6 | Låst lab-/designinput; ej slutlig produktacceptans |
| DYAD11 | source 8788708635d089b954fc10a632d657e521a7d700, ROM SHA256 9b28cbf5350d80948ce817fb53af6f8fa722fafe77fe1de0527e962133c556ea | Fryst fallback, ej automatiskt vald |
| Revision I | commit 5535bb53e33de4d79126528b6a844bce28932931, ZIP SHA256 a5855b5af899c7355997d5c7859e4c1a2630fdff5e89f8455871964888904ad2 | SOURCE_ONLY |
| Revision II | commit b14ac800937733ee28e07aceeb28e3f953c49ecb, ZIP 1916971B SHA256 55731edbc1b2df955040f6e2c61a709dc6435aeceff6c103f68d27f743ae8f1f | SOURCE_ONLY, MAIN IX modellgranskad |
| Revision III | commit f1b4f6d3fdac6d6219f49cdb77f9eb70084d0dc0, ZIP 6426416B SHA256 48f56ec184c3ed65426c41553d9804dd3f23ba0e98a37601d91b1cd58c01cd2b | Ägarvald SOURCE_ONLY, oberoende audit väntar |

## Reproducerade modellresultat (MAIN X, avgränsad egen koordinatgraf och Markovlösare)
| Kampanj | Min glidningar | E säkra slumpglidningar | Icke-terminala eventtillstånd | Riktade eventkommandon |
|---|---:|---:|---:|---:|
| A1C |133|91696.559552|12965|51860|
| I |133|91993.247435|12956|51824|
| II |135|39504.804578|12541|50164|
| III |138|94154.035353|12384|49536|

Noll säkra olösbara och noll event bypass i alla fyra modeller. Max återhämtning 27 alla. Markovresidual <4.1e-11. Hazard-aware agent väljer endast icke-blockerade säkra glidningar; E är inte typisk mänsklig speltid. 02 ökar 4620.242→57878.798 (ca97.5% av II→III nettoökning); 02+15B ca86.1% av III total. III bara ca2.7% över A1C på denna policy. Alla policies förbättras inte. MAIN kontrollerade att A1C/I/II kartor i HTML matchar äldre HTML, sex ändringar mot II (02,04,07B,09,12,13), skyddade fält, 01/15B och endast owl/hunter/heading/trees varierar. Designcommit en commit efter A1C, tio nya designfiler. Ingen native timing/pixelproof.

## Leverantörens resultat (inte fullständigt omkörda av MAIN)
196 unika kompatibla kandidater, 844800 seedade modellförsök (384000 jämförelser +184320 enkelrums +276480 upprepade). 518 modellchecks/240 rutter, browser PASS_BOUNDED. 105 gamla låskanter avvek en modellframe, korrigerade i timeranalys. 38 föreslagna ersättningar (bank1 23/bank3 15), 0 nya bytes/kod/RAM enligt statiskt oracle; 720 occupancy, 360 normalpar, 72 altpar, 180 Bristning-faser, 16 mallar, 27 sidgränser. MAIN jämförde GitHub/Drive HTML och rapport som text samt SHA-metadata, inte egen binär ZIP-rekonstruktion/CRC/manifest/terrängkontroll eller full Monte Carlo/browser-rerun. Leverantör 37/37 manifest + CRC PASS; PUSSEL LOGIK ska göra egna prov.

Timerns mål FAIL 5/15, glidmål FAIL 1/15, teknik INCONCLUSIVE. I rum02 capped mean 6742 (329/512 censurerade) utan tid mot 230 snabb tid/49 glidbudget; automatiska reset kan hjälpa slumpagenten. Därför vald otidsbegränsad III, inte dödlig timer. Ingen soft-overlay-implementation vald. Mänsklig test särskilt 02/04 och 15B kvar; FIRE separat öppet. Inga nya mänskliga/native/physical/oberoende role-PASS.

## Resurser och kontrollgrindar
HEALTH XV-B reserv (bounded) 1502 B totalt: bank0 331, bank1 339, bank2 828 (13 disjunkta +815 FC64–FF92), bank3 4. Inte utbytbara. Bank1 föreslagen max256, håll83; bank2 planeringsmax751, håll64, page-aligned FD00 alternativ595. Ingen tilldelning; ingen ny permanent RAM/visible/VBLANK/top-kod antagen. Overscan +8 endast planeringsgräns. 69/1184 historiska NOT_RUN, full Stella all-TIA/exhaustive dummy bus INCONCLUSIVE. Ny fullständig kvalificering krävs på slutlig SHA.

Nästa steg: ta emot faktisk oberoende PUSSEL LOGIK-leverans, MAIN granskar råbevis och motexempel; ägaren beslutar FIRE/avgränsade ändringar och eventuell teknisk kvalificering. Separat auktorisation för ROM DEVELOPMENT XII; därefter ny MAIN-granskning, ny oberoende VERIFICATION och PACHINKO, mänsklig spelbarhet och fysisk hårdvara separat. Release endast efter ägarbeslut.
