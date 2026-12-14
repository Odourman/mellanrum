# MAIN IX — GRAPHICS/AUDIO III — SOURCE_ONLY

Fryst referenskällcommit `434638768bd00c74b7ba8e39e09299d42d53879f`; ROM SHA-256 `dcad231dd38d2af13eace9d9f4b7dfe76471d07151bf4766e14e990bed54da54`.

Ingen produktionskod eller ROM har ändrats. 15 originalkompositioner, 15 audiovisuella rum, 3 platåalternativ och ljudjämförelser. MODEL_PASS, native NOT_RUN. Beslutsunderlag till MAIN IX: [rapport](./MELLANRUM_MAIN_IX_20261214_REPORT.md).

## Kompletta direkt användbara filer (Drive)

- [Fullständigt ZIP, 573 filer](https://drive.google.com/file/d/1T8kZEFMTEySHGVpwVrHXph7kVb5Y_52O/view), SHA-256 `2cd935fc1c06ff6310f310dd90a83f2d439bdce15f31f9506dda480b17b14bc3`.
- [Musikmedley](https://drive.google.com/file/d/1elfVzVLrgIXhXSXde7TIX-b6owKyXMwb/view)
- [15-rums videomedley](https://drive.google.com/file/d/1Ljw9GwhW9NLRFn3EIQIiwtMYJUYmhjIU/view)
- [Källpaket](https://drive.google.com/file/d/1c-newIPUkKlwWpgNvtd0qrrW1HBRqRaH/view)
- [Projektmapp](https://drive.google.com/drive/folders/1rO3ZTTBgyZZhqOx1WCxevM6sE3CrvUcl)

## GitHub full split copy

Alla designleveransens innehållsfiler finns också som ZIP-/MP3-arkiv här. Två stora filer är uppdelade i binära segment med samma bytes i följd för att undvika överföringsgränsen. Kör i denna katalog:

```sh
cat MELLANRUM_MAIN_IX_20261214_SOURCE.zip.part0[1-4] > MELLANRUM_MAIN_IX_20261214_SOURCE.zip
cat MELLANRUM_MAIN_IX_20261214_PRESENCE_MEDLEY.mp4.part0[1-5] > MELLANRUM_MAIN_IX_20261214_PRESENCE_MEDLEY.mp4
sha256sum MELLANRUM_MAIN_IX_20261214_SOURCE.zip MELLANRUM_MAIN_IX_20261214_PRESENCE_MEDLEY.mp4
```

Expected source SHA-256 6dffc128b4e22444c6de9e3e361ffcd950cf43b6a3640ab4eb0c7f3ebbc1cb44; video SHA-256 a0e7113b2463630b864a1fb979fdcbe00696163a96a2c295e9549d1b29980aa8.

Packa upp samtliga ZIP till en gemensam katalog. Lägg medley-filerna under listen/15_rum_genomlyssning.mp3 respektive video/15_rum_narvaron.mp4. Kontrollera SHA256SUMS.txt där. Exakta distributionsdelar i PUBLICATION_MANIFEST.json. Kör `python source/generate.py all` och `python source/validate.py`. Ingen assembler, ingen ny ROM, ingen emulering. Notbladen saknades; ingen referensmelodi kopierad. Mänsklig audition och native qualification krävs.
