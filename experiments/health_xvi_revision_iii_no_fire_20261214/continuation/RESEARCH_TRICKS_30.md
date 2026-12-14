# MELLANRUM HEALTH XVI – 30 originaltrick, återgranskning 2026-12-15

DF är fryst a9ec383118fb2e178417de5a9e95f2ab68d9f4453f397c3f675f0e475e6b4284. Inget trick får införas genom ändring av kandidat. Granskningen avser aktuella bevis, inte en ny design. Originalnummer och namn från [ursprungslistan](https://docs.google.com/document/d/1ASGA7wDZNsYNILVOswdQJfdvpOBtDKM2/edit); föregående [Mellanrum 30-raders audit](https://github.com/Odourman/mellanrum/blob/7050a8ea921b01c838478e196cf82b7f0064c3e5/research/health_xiv_seam_resource_20261214/tricks_30.csv). Läs även [objektomvärdering](https://docs.google.com/document/d/1lC3rz6VF8orv4W1rHSHqAFWZnOlAR5UWcmVfnphGcys/edit) och [HBLANK](https://docs.google.com/document/d/1XXDmQtS6AcrkP5_ojxen94GjITlEAT2bmzzGwV1ei3s/edit).

| # | Trick | Bedömning för fryst DF / konkret kontroll |
|---|---|---|
| 01 | Sprite Multiplexing | BEVARA delvis använd row clipping P0/P1. Kontrollera pixel- och maskorakel; ingen ny multiplexning. |
| 02 | Mid-scanline GRP Rewriting | EJ NY. Ingen fri cykelbudget; statisk 76-cykelmatris och befintliga GRP-värden. |
| 03 | Venetian Blinds | EJ NY. Alternerade linjer skulle förändra U3 och skyddade silhuetter. |
| 04 | Sprite Flickering | EJ NY. Bevara synlighet; P2:s kroppslösa intrång är inte spriteflicker. |
| 05 | Dynamic Playfield Sprites | BEVARA. PF-tabeller och 720 oberoende cellkontroller, 71 native pixelpar. |
| 06 | Mid-frame Sprite Resizing | BEVARA Bristningens befintliga NUSIZ/ENAM. Ny ändring förbjuden. |
| 07 | Asymmetric Playfield | BEVARA. Befintliga PF1/PF2-klockor, bl.a. c48; statiska och riktade pixelbevis, inte all-TIA. |
| 08 | Two-Line Kernel | DELVIS ANVÄND. Bristningens virtuella parade vägar; 31 vägar analyserade. Ingen ny kernel. |
| 09 | VDEL / Delayed Graphics | EJ NY. Ny latchlogik riskerar första/sista GRP-raden. |
| 10 | HMOVE Fine Positioning | BEVARA. Befintlig positionering, maskkontroll och pixelpar. |
| 11 | Late HMOVE | EJ NY. Hårdvaruberoende och inga auktoriserade rasterändringar. |
| 12 | Raster Color Changes | BEVARA. Färgprofiler/P2-bakgrund mot orakel, 48 000 native frames. |
| 13 | 48-Pixel / Six-Digit Score Kernel | EJ NY. Nuvarande PF-text/password bevaras, 14 visningar. |
| 14 | Multiple Display Kernels | BEVARA spel, text och coda. Separat FRI finns inte i A1C/DF; kan ej skapas inom mandat. |
| 15 | NUSIZ Sprite Duplication | EJ NY. Befintlig bredd C oförändrad. |
| 16 | Sprite Reflection | EJ NY. Explicit riktad P1-mask och tre U3-masker bevaras. |
| 17 | Missile and Ball Reuse | BEVARA M0/M1 Bristningen C; ingen ny kropp för P2. |
| 18 | Playfield Score Mode | EJ NY. CTRLPF/färgkontrakt inte ersatt. |
| 19 | Playfield Priority Switching | EJ NY. Ändrar överlagring/orakel. |
| 20 | Hardware Collision Latches | EJ NY för gameplay. Kollision definieras av logisk farocell och P1-skärmning; 64 riktade native fall plus tabellkontroll. |
| 21 | RIOT Timer Scheduling | BEVARA. 176 fall, 528 faktiska timeravläsningar, 7 392 rasterintervall; konservativa statiska gränser separat. |
| 22 | Stack/RAM Mirroring | AUDIT. 128 fysiska bytes, separat F6- och speglingskontroll, canaries; ej ny RAM-allokering. |
| 23 | Undocumented 6502 Opcodes | EJ NY. Officiell 6507-kompatibilitet. |
| 24 | Precomputed Tables and Cycle-Exact Kernels | BEVARA. 141 120 steg-tabellfall, 960 musiksteg, 2251 kodade instruktioner. |
| 25 | Stack-Based TIA Register Tricks | EJ NY. Risk för registermirror och return address. |
| 26 | Timing-Based Horizontal Scrolling | EJ NY. Ändrar avsedd geometri/presentation. |
| 27 | SCABS / automatic bank switching | UTANFÖR MANDAT. Standard F6, inga nya specialmappers. |
| 28 | Superchip / extra cartridge RAM / Supercharger | FÖRBJUDET. 128 byte RIOT. |
| 29 | DPC | FÖRBJUDET. Ingen extra hårdvara. |
| 30 | DPC+, CDF och ARM-coprocessorer | FÖRBJUDET. Standard F6. |

## Konkreta erfarenheter från andra Drive-projekt
- [THE CABIN CL1 teknisk audit](https://docs.google.com/document/d/1ANaTHWCzcyXEOZ9cy1cOsk-gdw4et0fzck_w4-M_y8E/edit), [stresslab III](https://docs.google.com/document/d/1HuLtpOlx3lbSAVIaWvepJDEr4KWd1pOi/edit): 265-linjers negativt timingfall trots oförändrad renderer. Separera fysisk rastertid, RIOT och phase deadline; bevara negativkontroll och indata. Använt som metod i native_timer.py och streaminginspelning, inte som MELLANRUM-bevis.
- [LET ME OUT! FINAL D audit](https://docs.google.com/document/d/1LanX-VxxOp8dtJO-1ecndw-MPquEmujyo3n8h6K7g3E/edit) och [Verification](https://docs.google.com/document/d/1ofjF670-LiSlFMjPkT2ZE5q6SaKIpXsW53LXR5yUsZc/edit): fysisk RAM-spegel, stack, bankadresser och godkänt pixelorakel. Använt i separat F6-fixture, statiska adresser och pixelpar; inte återanvänt det andra spelets ROM eller testresultat.
- [THE SKRAUN 30-trick kombinationer](https://docs.google.com/document/d/1dFgqNPsUrEuSajvVC8gGB8odt3WPm54KQXlzUAMCbFI/edit): Venetian Blinds löser inte fria X/Y eller färgägarskap; HMOVE kan påverka andra objekt. Bevara befintlig arkitektur.

## Extern research
- [Stella Programmer's Guide](https://www.atariage.com/2600/programming/2600_101/docs/stella.html), [Stella debugger](https://stella-emu.github.io/docs/debugger.html): 6507/TIA/RIOT, frame timing och ghost-read-traps. Positiv och negativ faktisk kalibrering på separat F6-fixture. Inte full DF-allpath-trace.
- [TIA Hardware Notes](https://www.retroisle.com/atari/vcs/Technical/Hardware/TIAnotes.php), [MiniDig advanced tricks](https://www.qotile.net/minidig/tricks.html): raster och latch-timing; inte ny arkitektur.
- [FFmpeg devices/x11grab](https://ffmpeg.org/ffmpeg-devices.html#x11grab): alternativ streaming; första X11-prov avbrutet av resurskostnad.
- [Gopher 0.55.0 video/ffmpeg.go](https://github.com/JetSetIlly/Gopher2600/blob/v0.55.0/video/ffmpeg.go): koden strömmar redan bilddata. Tidigare antagande att hela videon buffras saknar belägg. Ny extern GOMEMLIMIT/GOGC/FFmpeg-trådbegränsning fungerade; ingen officiell binär ändrad. [Debugger command source](https://github.com/JetSetIlly/Gopher2600/blob/v0.55.0/debugger/commands.go) och macro/macro.go: FIRE-eventproblem i debugger, fysisk Stella-input och GUI-makro som alternativ. Källkod ersätter inte faktisk instrumenteringskalibrering.
