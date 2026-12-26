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
- 2026-12-25: the music driver repair is in the normal build: the user chose it ("yes issue it with the problem fixed"). Reverse: build.py nosoundfix.
- 2026-12-25: "Press Space" added to the title picture (user's yes; the original has no prompt). Reverse: remove that line in tools/title.py.
- 2026-12-25: the user does not want anything called a version until they say 1.0 is finished. The v1.0 already on GitHub was published
  on "yes issue it with the problem fixed"; the user says it is fine to
  leave it. Nothing more goes online (push or release) until the user says "we're ready to version and push it".
- 2026-12-25: calm keys (tools/keys.py): one shared key routine in all three programs, user's yes ("fixed across the board"). Goes beyond
  translation. Reverse: build.py nokeyfix. Side effects: start-up 1-2 s longer; emptied comment-only lines in CO to make room.
- 2026-12-25: 1.1 published at the user's word ("go ahead and publish as 1.1"). Later versions again only when the user says so.
