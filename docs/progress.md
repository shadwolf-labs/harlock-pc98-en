# Progress

## 2026-12-25 Feasibility study
- Finished: see NOTES.md and milestone 0 in PLAN.md.
- Not done: nothing has been run in an emulator (no PC-98 ROM files available).
- Next: milestone 1.

## 2026-12-25 Milestone 1 (mostly) and 2
- Finished: tools/emu.py (hidden desktop, no sound, disk copies per run). Original runs in fleet and boarding mode.
  The first_english.py disks run and show the English words (captures/runs/T2).
- Screens captured (captures/runs, overview in sheet*.png): title, all start menus, both battle maps, unit panel, move,
  reinforcements, unit list, stats table, unit naming, system menu, save slots, computer's turn, boarding fight window,
  campaign 1 start.
- Still missing: choosing a weapon and attacking by hand, launch, resupply / rearm / docking, error messages, end of battle
  and results, win/clear pictures, loading one of the old saves to the end, the ERS crash screen, S06.
- Didn't work: Enter and the arrow keys in menus (see NOTES, Emulator).
- Next: the missing screens, then milestone 3.

## 2026-12-25 Font and sound ROMs
- Finished: the user's font ROM is used; original and English test disks run with it (captures/runs/F1, F2).
- Learned: with a sound board fitted the original game stops with "Disk I/O error" (NOTES, Emulator). Cause not found.
- Didn't work: changing sound ROM, interrupt, clock, memory, BIOS-emulation setting or emulator core.
- Next: the missing screens of milestone 1 (no sound board), then milestone 3. Before release: settle the sound question,
  because players will have a sound board switched on.

## 2026-12-25 Rare screens, milestone 3
- Finished: weapon menu, aiming, advice balloon and fights in both modes, time-out results in both modes, crash screen
  (captures/runs: sheet17, sheet18, P3). Full listings and the text map (milestone 3).
- Learned: the sixth scenarios are unused leftovers; kanji can contain a quote byte (extractor fixed, five texts repaired).
- Never seen yet: launch and load-out, docking / resupply, base messages, victory by flagship, campaign finished.
- Next: milestone 4. Draft the full glossary (units, weapons, scenarios, buttons), then the user approves it.

## 2026-12-25 Milestones 4-7, trial patches
- Finished: all texts in English (116 program places, 528 data places, crash screen), title picture, tools/build.py, tools/title.py.
  Seen in the emulator: all 20 maps with one computer turn each, both victory screens, time-out, next campaign map, campaign end,
  save and reload, naming, base capture and resupply, docking, launch and load-out, crash screen.
- Learned: why a sound board stops the game (NOTES, Emulator), and why test saves were broken (the emulator was killed).
- Didn't work: single cursor steps are unreliable by script (1-3 hexes); the test disks put targets on several hexes instead.
- Not checked: colony messages, "abandoned: no fuel", "Unit limit reached", the Classic Operation disk check, two-player
  mode, a whole battle or campaign played normally, the sound of the music, another emulator or a real PC-98.
- Trial patches (work/patches, not in git): A 7 KB, B 15 KB, C 16 KB; each rebuilds its English disk exactly.
- Next: the user decides on the music repair and reviews the wording (milestone 8); then release (milestone 9, ask first).

## 2026-12-25 Release 1.0
- Finished: music repair in the normal build; final disks tested with no board, 26K and 86 in both modes, with save and reload;
  patches made with smallpatch.py and checked with xdelta3; README, screenshots; released as harlock-pc98-en v1.0.
- Next: the user's wording review and players' reports; a full play-through; a test on another emulator.

## 2026-12-25 Play copy, music heard
- Finished: work/play (not in git) has the English disks, the emulator with sound on and a starter for each mode; saves stay there.
  The user played the fleet disk with the 86 board: the music sounds great.
- Learned: SCRN_MUL=16 in the emulator's settings file did not enlarge the window.
- Not checked: Play Boarding.bat, music in boarding mode by ear.
- Open: "Boarding" is a loose name for 白兵戦 (hand-to-hand combat); the user may want another word in 1.1.

## 2026-12-25 "Press Space" on the title
- Finished: yellow line under the ship on disks B and C; both modes tested from title to map with SND=4. Only the title picture changed (255 bytes a disk).
- Learned: the title and menus react to Space exactly like the Japanese original, also to very short taps.
- The online v1.0 stays as it is; no push or release until the user says so.
- Open: work/play still has the disks without the new line, because the user's saves are there.

## 2026-12-25 Controls checked
- Learned: a move is confirmed with Enter only (GDO.sy2 line 6140); Space does nothing there and Esc takes the move back. Seen in fleet mode;
  same program in boarding mode. README corrected on this computer; the page online still says only "Space = OK".
- README on this computer now has the full controls and how to move, attack and launch; not online yet.

## 2026-12-25 Calm keys
- Finished: Space, Enter, Esc and F keys count once per press; direction keys step once, repeat after about 0.35 s. Tested with SND=4: title menus,
  map cursor (taps 0.04-0.2 s = one hex at clk_mult 4, 8, 20; both modes), move, weapon menu, aiming, unit lists, naming, save menu. Tested
  without a board: docking, launch, load-out, reinforcements, time-out result and back to the title.
- Learned: a comment is stored as 00 27 (a bare 27 is a syntax error); in turbo (s_NOWAIT) emu.py's short taps can be missed.
- Only disk A changed for this. Next: the user tries it.

## 2026-12-25 Release 1.1
- Finished: patches made and rebuilt exactly; the patched disks tested with no board and with the 86 board in both modes; saves made with 1.0 load
  with the new disk A. README with full controls, new screenshots. The user says the keys feel much better.
- Next: players' reports; boarding mode played by hand; a battle played to the end; another emulator or a real PC-98.
