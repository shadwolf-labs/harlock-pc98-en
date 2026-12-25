# Decisions made while working unattended
(date, what, why, how to reverse)
- 2026-12-25: emulator = the user's Neko Project 21/W, copied to captures/np21w. Reverse: delete that copy, change EMU in emu.py.
- 2026-12-25: created the local git repository (nothing pushed). Reverse: delete .git.
- 2026-12-25: test without a sound board (SND=0, the default in emu.py) until the Disk I/O error is explained. Reverse: SND=2 or 4.
- 2026-12-25: the user said "continue with the entirety please": all wording chosen without a separate glossary approval. Reverse: edit text/*.tsv, rebuild.
- 2026-12-25: half-width English everywhere; codes (AD, SW ...) and vp kept. Reverse: text/*.tsv.
- 2026-12-25: "Boarding" for the mode, "Melee" for the close-combat line of the weapon menu (it is used in both modes). Reverse: text/program.tsv.
- 2026-12-25: the unused sixth scenarios and the former owner's saves stay Japanese. Reverse: add lines to text/data.tsv.
- 2026-12-25: naming words are 3 letters + space, so two words and a number still fit the 10-column name. Reverse: CO:55010-55050 in text/program.tsv.
- 2026-12-25: English logo redrawn in the style of the original (Impact, yellow and red); third credit line for the translation. Reverse: delete tools/title.py.
- 2026-12-25: the music driver repair is NOT in the normal build, because the rule is translation changes only. The user decides. Switch: build.py soundfix.
