# Technical findings (feasibility study, 2026-12-25)
Marked **[proved]** = checked on the data, **[likely]** = strong inference, **[open]** = unknown.

## The dump
- Zip from archive.org (item uchuu-kaizoku-captain-harlock), four 5.25" disks A-D as SCP/MFI/HFE (flux) and D88 (sectors).
- **A** = program + N88-DISK BASIC itself. **B** = fleet mode (HRC000). **C** = boarding mode (HRC001).
  Boots from drive 1 (`run "CO"`), scenario disk in drive 2 (all data is opened as `2:name`).
- **D is a formatted blank** [proved]: all 153 tracks are the same block of a disk copier's memory (a list of other games).
  The game never names it. Its original purpose (user/save disk?) is [open]; it needs no translation.
- **Copy protection** [proved]: the flux image of A has 3 abnormal sectors on track 18 (IDs 247, 246, 9). The D88 has a plain
  track 18 and differs from the flux in 4 more bytes, in melt.bin (track 69, sector 6, bytes 53-54 and 74-75: two CALLs
  became MOV AX,0). So the D88 set is already altered by the dumper. Use the D88s; leave melt.bin alone.
  B and C: D88 identical to flux.
- **Not a pristine copy** [proved]: B holds four saves of another game (UC0080.d 0-3, a Gundam campaign), and the save slots
  (HRC00x.d 0-3) and CAMS hold played games with joke unit names. Whether that came from a former owner or the maker is [open].
- HRC000.M03 (a map) on B is overwritten with machine code. The disk reads back without errors, so it is not a bad dump.
  No scenario refers to it. The last scenario of each mode (S06) asks for maps SPC8 / HLS8, which are not on the disks. CO
  reads its name from JOBCON but shows only SCA (= 5) entries, so the menu never offers it [proved]: unused leftovers.

## Disk and file formats (details in the tools' headers)
- File system: N88-DISK BASIC, see n88disk.py [proved: rewriting every file of A and B gives the identical disk].
- **Space**: A has 89 free tracks. **B and C have none**, so a file there can't outgrow its own tracks. Text files are padded
  and English in half-width letters takes fewer bytes than kanji, so this should not bite.
- Programs CO (start, menus, setup), GDO.sy2 (battle), GDO.end (results) are N88-BASIC saved with ,P: each byte is just
  rotated one bit. After the last line comes an unrotated 1a. [proved: decode + encode is identical for all three]
- A's deleted areas hold plain-text source of older versions of the same engine ("GUNDAM Desert Operation"); the same
  line numbers often match. Use it to work out the remaining BASIC tokens. It is not the live program.
- ERS = the crash screen, plain text BASIC. HDISP.EXE, melt.bin, PROT.BIN = machine code, no text. BM2.BIN = music.
- Text: NEC JIS (`ESC K` kanji `ESC H`), half-width katakana and ASCII. No custom font, no compression: the machine's
  own character ROM draws it, so **half-width English needs no font work** and takes half the width of a kanji.

## Where the Japanese is (every file on A, B and C was accounted for)
1. Programs: `"..."` strings plus DATA word lists (CO lines 55010-55050: unit-name parts and ranks), and the ERS screen.
   Many strings are repeated in two or three programs.
2. Data files: JOBCON (mode and scenario names), .DAT (units, weapons), .S0n / .C0n (scenario / campaign maps' titles and
   named characters), plus the saves (.d n) and CAMS.
3. Pictures: OPN (title: logo and two credit lines; identical on B and C). The sheets HRC000/HRC001 carry only Latin
   abbreviations (DS, KE ...); the handwriting at the bottom of HRC000 is the artists' notes to the programmer
   ("the star's position changed", "all Harlock-side backgrounds are now blue") [likely never shown].
   HRW, MZW, CPCL (win/clear pictures): no text.
There is no story text on the disks; the story was presumably in the printed manual / "Data Manual Book" [likely].

## Program listings
- tokens.py matches the programs with the old source text on disk A (1,215 lines agree); listing.py prints them readably.
  No unknown commands left; 15 rare ones (ELSE, DIM, DATA, READ, PEEK...) are named from context only [likely].
- textmap.py: 149 distinct texts in the three programs, each with its screen and columns (work/text_map.tsv). Data files
  of B and C: 533 distinct texts without the saves. ERS: 11 lines.
- Scenario files (.S0n/.C0n): title; turn limit, reinforcement points of each side, .., map; number of units; then
  "type x.y level name" per unit, Harlock's side first. Unit 1 of each side is the flagship / commander. JOBCON line 15
  = number of scenarios in the menu.

## Traps
- **A kanji code can contain the byte 22 (").** Never look for the closing quote with a plain search: use nbas.quote_end.
  (Fixed 2026-12-25; before that five sentences were cut short in strings.tsv.) Commas (2c) can hide in kanji too.
- Data files are read with BASIC's INPUT # / LINE INPUT #. With plain INPUT #, a **comma or quote ends the field**: avoid
  both in names. The numbers beside names look column-based: keep every line's layout (check *UD.LOAD, *SC.LOAD).
- Screen layout is fixed columns (LOCATE x,y + PRINT). Replace text with the same number of columns.
- Lines in the DATA lists feed a name generator (rank + number + unit type); English word order will need a code change.
- Program size: GDO.sy2 is already 48 KB; BASIC's memory limit is [open]. Don't let it grow.
- Keep line numbers unchanged (GOTO/GOSUB store them).
- GDO.sy2 line 40990 runs "GDO.op2", which no longer exists: leftover demo code [likely unreachable].

## Emulator (tools/emu.py; the original runs in both modes) [proved]
- Private copy of Neko Project 21/W 0.86 rev84 in captures/np21w (from the user's Downloads folder; never touch that one).
- A real BIOS is needed: without it the screen says "BASIC needs BIOS.ROM". The user's BIOS.ROM (98,304 bytes, contains
  "N-88 BASIC(86) version 2.0", SHA-1 910fae67...) works; which PC-98 model it is from is unknown. Never commit it.
- FONT.ROM (288,768 bytes) and SOUND.ROM (16,384) from the user are in use since 2026-12-25; the emulator reads font.rom
  itself, so letters now come from the ROM. ITF.ROM is not used: this emulator build has its own. Never commit any.
- **Sound board = "Disk I/O error" at start-up: a bug in the original music driver** [cause proved; repair tested]. BM2.BIN's
  start-up (offset 0721h) calls its chip-write routine while DS = 0, so the routine's scratch word lands at 0000:05FA. That is
  the segment of the BIOS pointer to the 2HD floppy settings (MEMW_F2HD_P_SEG in the emulator source); after that every disk
  access fails if the BIOS uses the pointer. BIOSes that don't use it would not notice [likely why it was sold like this].
  The call only repeats a write made just before (register 7 = B8h). Making its 3 bytes NOPs (file offset 725h, "e8 b9 fe")
  cures it: SND=2 in both modes and with the Japanese disks, SND=4 in both modes. The user listened (fleet mode, SND=4): music sounds great.
  tools/build.py includes the repair (user decision); `nosoundfix` leaves it out.
- **The emulator writes the last disk track only when it closes normally.** emu.py now closes it that way; killing it left
  half-written saves that end in the crash screen (error 55) when loaded.
- A carrier can't launch in the turn something landed on it. Base capture = last line of the weapon menu, next to the base.
- The arrow keys did not move the cursor in the start menu; the number pad does (8/2/4/6). **Space** = confirm, Enter does
  nothing on the title screen. F1-F5 = the five buttons at the bottom; Esc goes back.
- Start-up to title: about 12 s. A battle loads in roughly 10 s. Save states work; a state belongs to its run folder (copy
  np21x64w.S0n to another run's folder to branch from it).
- Menu path: Space, then Scenario / Campaign / Load Game, scenario, side (Harlock / Mazone / human vs human), battle.
- In battle: F2 opens the weapon menu, number pad aims, Space fires. Close the unit panel (Esc) before F4/F5. For one
  cursor step use emu.py's tap step; with s_NOWAIT=true (full speed) the cursor runs away.
- shortcuts.py builds test disks for rare screens: easy target, one-turn limit, sixth scenario (ends in the crash screen).
- The fight window (animation, names, HP) opens over the map, also during the computer's turn.
- **Sensitive keys** [read in the code, measured]: the game reads the keys' up/down state directly, so a held key repeats at once. Menus pause
  `PC*60` empty loops per step; PC (1, 3, 6, 10) comes from a speed test at start-up (CO:1164-1166) and stops at 10. The map cursor
  (GDO.sy2 5040-5290) has no pause at all, so its speed is the machine's speed. Right key held 0.06 / 0.12 / 0.25 s with clk_mult=8: 3 / 3 / 5
  hexes; with clk_mult=4: 0.12 s = 3 hexes, 0.25 s = 3 hexes, but loading takes over twice as long.
  Cured by tools/keys.py (2026-12-25): the description above is the original.
