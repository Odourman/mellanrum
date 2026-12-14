# Auktoritet och roller

Snapshot: 2026-12-14 | MAIN X R2 | MELLANRUM. Orienteringsmaterial, inte självständig canon eller arbetsorder. Kontrollera alltid senare livebeslut.

Källhierarki: 1) uttryckliga användarbeslut i rätt tid/scope; 2) godkända original och versionsbundna överlämningar; 3) status/källregister som navigering; 4) verklig GitHub-kod, ROM-bytes och bygg/testlogg för implementerat/mätt beteende; 5) daterade handoffs; 6) rådgivande research; 7) Memory och chattsammanfattningar endast orientering. Nyare lägre källa upphäver inte äldre högre. Vid konflikt spåra supersession och scope; gissa inte. Använd live-kopplingar direkt, begär inte redan åtkomligt material.

## 01 – Mandat och roller
MAIN X övertog MAIN IX 2026-12-14. Samordnar, mottagningsgranskar, föreslår nästa steg och dokumenterar uttryckliga beslut. MAIN är inte automatiskt ROM-utvecklare eller oberoende verifierare. PUSSELDESIGN/GAME DESIGN = modell och design, GRAPHICS/AUDIO = original och feasibility-förslag, HEALTH = uttryckligen auktoriserade isolerade tekniska kvalificeringar, PUSSEL LOGIK = oberoende logikgranskning, ROM DEVELOPMENT = auktoriserad 6507/DASM-integration och utvecklartest, VERIFICATION/PACHINKO = oberoende respektive adversariala prov utan produktreparation. ART/MANUAL dokumenterar godkända regler. Ägaren avgör stora konstnärliga/tekniska kompromisser, release, merge, ny fas. GitHub Issue startar inte annan chatt. Handoff ska ha exakt scope/commit/hash/källor/leveranskriterier.

Historiskt stopp 2026-11-23 "Avbryt" stoppade Issue32/MEL-056 och PR33; migration PR34 var endast read-only. Senare avgränsade mandat finns i DECISIONS, men utgör inte ett allmänt frikort. Aktuellt mandat gäller oberoende PUSSEL LOGIK SOURCE_ONLY enligt https://github.com/Odourman/mellanrum/issues/87#issuecomment-7715407697. PUSSELDESIGN III är avslutad och fryst. ROM DEVELOPMENT XII och nya native-experiment är inte auktoriserade. Ingen merge/tag/release.

PUSSEL LOGIK är en separat granskare, inte författare av nya kartor eller produktkod. MAIN:s tidigare modellkontroll får inte ersätta oberoende prov. Om fel hittas: returnera kortaste motexempel och risk till MAIN, korrigera inte frysta filer. Inga nya specialistuppdrag genom statusuppdatering.
