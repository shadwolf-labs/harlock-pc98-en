# Space Pirate Captain Harlock (PC-98) — English Translation

An English fan translation of *Uchuu Kaizoku Captain Harlock* (宇宙海賊キャプテンハーロック, Family Soft, 1992) for the NEC PC-98,
by **shadwolf-labs**. A turn-based strategy game on a hex map, with a fleet mode and a boarding (hand-to-hand) mode.

**Also known as:** Space Pirate Captain Harlock, Captain Herlock. **Platform:** NEC PC-98 (PC-9801 / PC-9821).

**Current version: 1.1** (25 December 2026). Download it from [Releases](../../releases/latest).

## Screenshots

![The title screen](screenshots/title.png)
![The start menu](screenshots/menu.png)

![A fleet battle](screenshots/fleet_battle.png)
![A boarding battle](screenshots/boarding_battle.png)

![Choosing a load-out](screenshots/loadout.png)
![Victory](screenshots/victory.png)

![The weapon menu](screenshots/weapons.png)
![The unit list](screenshots/units.png)

## Translated

- All menus, buttons and messages
- Units, weapons, scenarios and the names of the units on the maps
- The screen for naming your own units
- The result screens and the system error screen
- The title picture (with a credit line)

Not translated: the old saved games on the disk images, and two unused scenarios that the game never offers.

## Also improved

Two things go a little beyond translation:

- **Sound boards.** The original stops with "Disk I/O error" at start-up on some set-ups when a sound board is fitted: the music
  driver overwrites the BIOS's pointer to the floppy settings. The patch removes that write (3 bytes on disks B and C).
- **Calmer keys (new in 1.1).** The original counted one key press many times and missed others, so menus ran away and the cursor
  jumped several hexes. Now Space, Enter, Esc and the F keys count once per press; a direction key moves one step and repeats
  only while you hold it, at the same speed on fast and slow machines.

## Versions

- **1.1:** calmer keys; "Press Space" on the title picture; full playing instructions below.
- **1.0:** first release.

Coming from 1.0? Patch the original disk A again and keep playing with your 1.0 disks B and C: your saves still load. (Only the
"Press Space" line on the title is then missing.)

## Patching

Disks A, B and C each have their own patch. Disk D is not changed.

| Your disk image | Patch |
|---|---|
| `Uchuu Kaizoku Captain Harlock (Disk A) [Copy Aid 98 II] [T69].d88` | `Captain.Harlock.PC-98.Disk.A.English.1.1.xdelta` |
| `Uchuu Kaizoku Captain Harlock (Disk B) [Copy Aid 98 II].d88` | `Captain.Harlock.PC-98.Disk.B.English.1.1.xdelta` |
| `Uchuu Kaizoku Captain Harlock (Disk C) [Copy Aid 98 II].d88` | `Captain.Harlock.PC-98.Disk.C.English.1.1.xdelta` |

Apply them with [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) or another xdelta patcher. A patch refuses a
file that is not the right image. The game writes its saves to disks B and C, so patch clean copies: images you have already
played on will not match.

Checksums before patching:

| Disk | Size | CRC32 | MD5 | SHA-1 |
|---|---|---|---|---|
| A | 1,086,448 | 3EB14DDE | cd3fd48692a4190eeac1dd8e96a0d1fb | c3610482773ad86a0d52242344ba6eb9eef7cf51 |
| B | 1,086,448 | DE1B8162 | 8566b2e4645cbbe630d7397fa1249abc | 1ceb50c0dddbc9a0f17b7ac1fa050a8768450547 |
| C | 1,086,448 | 5768794D | 161c6d987f7b4ffad38331876a855280 | c06a17d9c1a9996d067e4da71dcbeb0f7abf087c |

After patching (English 1.1):

| Disk | Size | CRC32 | MD5 | SHA-1 |
|---|---|---|---|---|
| A | 1,086,448 | A30F6429 | e8c95cc09121442c2c4dcc7ff748eeba | 1c42889dc9c7803b333d40e30c75a434d629c662 |
| B | 1,086,448 | AD82F562 | 34ea9863dc38e5f99c7806d4a260d4e8 | 832b50483ad10df2bd4da2c7d29574ccf8334955 |
| C | 1,086,448 | 2A925BEB | 8d60e150700d0861dc10e80b7302bebd | 92768b8f19eb80c7d6e6f25b5a8e60d04ffe0a24 |

## Playing

Put disk A in drive 1. Put disk B (Fleet Battle) or disk C (Boarding) in drive 2 and start the machine. At the title picture
press Space; each press opens the next menu. Loading a map takes a while.

| Key | On the map |
|---|---|
| Number pad 4 / 6 | left / right |
| Number pad 7, 9, 1, 3 | the four diagonals |
| Number pad 8 / 2 | up / down; also moves through menus |
| Space | shows the unit under the cursor; OK in menus |
| Enter | confirms a move; OK in menus |
| Esc | back, cancel |
| F1 / F2 / F3 | Move / Attack / Launch |
| F4 (OPTION) | then F1 reinforcements, F2 unit list, F3 unit stats, F5 name a unit |
| F5 (SYSTEM) | then F1 end turn, F2 save, F3 music on/off, F4 beep on/off |
| Home / Clr (naming screen) | clears the name |

- **Move:** cursor on your unit, F1, steer with the number pad, then **Enter** (Space does not confirm a move; Esc takes it back).
- **Attack:** cursor on your unit, F2, choose a weapon, Space, cursor on the enemy, Space.
- **Launch:** cursor on a carrier, F3, choose the unit, Space, choose its load-out with 4 / 6, Space. A carrier cannot launch in
  the turn something landed on it.
- **Load a saved game:** Load Game in the first menu.

Abbreviations in the tables: Mv movement, Ar armor, Du durability, Ev evasion, Ft fighting, Ld load (units it can carry),
VP reinforcement points, EP fuel, MP moves left.

## Notes

- Tested in Neko Project 21/W, which needs a real PC-98 BIOS with N88-BASIC. Not yet tested on a real PC-98 or in other emulators.
- All scenarios and campaign maps were started and checked, but not all played to the end.
- Some ship and Mazone names have no known English spelling; those are spelt by sound (Zoness, Pyramidda, Jojibel, Nuremu ...).

Reports are welcome in [Issues](../../issues).

## Building from source

The tools in [`tools/`](tools/) rebuild the translation from your own copy of the game (Python 3, Pillow, NumPy; Windows fonts for
the title). No game data is included in this repository. Put the zip with the four disk images in the project folder, run
`python -X utf8 tools/extract.py` and then `python -X utf8 tools/build.py`. The texts are in [`text/`](text/);
[`NOTES.md`](NOTES.md) describes the game's formats.

## Credits

Translation and tools by shadwolf-labs.

*Captain Harlock* © Leiji Matsumoto / TV Asahi / Toei Animation, game by Family Soft 1992. This is an unofficial fan translation;
it contains no game data.
