# Mellan skuggorna — HEALTH Native Feasibility Lab I

Isolated experimental ROM, not production integration. Owner-authorized scope: MAIN VI work order 21e1b98dc51bffb9dcc43db064329391687763fb. Protected PR76/77 unchanged. No merge or release.

Extract native-source.zip and run `dasm main.asm -f3 -oshadows.bin -lshadows.lst -sshadows.sym` with the approved shared toolchain (DASM 2.20.14.1). Two clean local builds matched.

ROM 16384 bytes, standard F6, NTSC; SHA256 `94543bb68e6399109d86db9813acca8f159106a513fa7f80fb78c24e4a600adb`. Source archive SHA256 `76dc1a7f98d5e563ed164026056089c98634632cd01023bed089424ef6e6eb6b`.

Developer evidence: all 27360 reachable action transitions matched the locked HTML and actual bank-1 instruction diagnostic; Stella 4x5 natural controller route, Gopher2600 1x5 natural route with real TIA audio capture. Not independent verification or physical hardware certification. Further evidence documented separately in this branch.

Drive ROM: https://drive.google.com/file/d/1rxHuaX9cz88zn-HgZp-I9V4OhVgt3tJd/view
Drive source: https://drive.google.com/file/d/1REQ5_fnGmF5Qtwp6ufPib7pwnwBhAJJF/view
