# Plan
| # | Milestone | State |
|---|---|---|
| 0 | Formats understood, tools written, round trips exact | done 2026-12-25 |
| 1 | Original game running in a private emulator copy, both modes, screenshots of every screen | done 2026-12-25 except a few rare screens (see progress.md), left for milestone 7 |
| 2 | First English on screen: work/test/ disks from first_english.py | done 2026-12-25: "Fleet" in the start menu, "Move / Atk / Lnch" in battle |
| 3 | Full listing of the three programs (finish the token table); map each string to its screen and width | done 2026-12-25: listing.py, textmap.py |
| 4 | Glossary approved by the user, then translate programs, unit/weapon data, scenarios | done 2026-12-25 (text/, tools/build.py); wording not reviewed by the user |
| 5 | Unit-name generator (CO 55010-55050) in English word order | done 2026-12-25: 3-letter English words, no code change needed |
| 6 | Title picture: English logo, credits, "Translation by shadwolf-labs" | done 2026-12-25 (tools/title.py) |
| 7 | Play every scenario and campaign through; results, error and save screens | mostly done 2026-12-25: every map loads and runs a computer turn; victory, time-out, campaign end, saves, bases, docking, launch seen. Not played through from start to finish by hand |
| 8 | User review, fixes | the user released 1.0 without a wording review; fixes as reports come in |
| 9 | Patches, README, release v1.0 (ask first) | v1.0 and v1.1 released 2026-12-25 (github.com/shadwolf-labs/harlock-pc98-en) |

## For the user to decide (recommendation first)
1. Repo name: harlock-pc98-en, under shadwolf-labs.
2. Joke names in the last scenarios (a rainbow of "-locks", "Emelon Soap"): translate as jokes.
3. Former saves on the disks: leave them alone; the save-slot list will then show Japanese until a slot is overwritten.
4. Manual: translate it only if a scan turns up. It probably holds the story and rules.
5. Leftover Gundam saves on disk B: leave them.

## Afterwards: the Macross PC-98 games (same developer, different engine)
- *Skull Leader Complete Pack* (1995, MS-DOS): English patch v1.0 by Nebulous Translations, August 2017. Its own page on
  romhacking.net says game-breaking bugs were found and may never be fixed. *Remember Me* (1993): no English patch found.
- From the team's notes: a scripted scene engine; direct offsets in non-linear parts must all be recalculated when text
  changes length. A missed one is the first suspect for the crashes [guess, not checked].
- What carries over from Harlock: emulator setup, disk images, PC-98 text and pictures, patching. Not the BASIC tools.
- First step: untouched disk images + the 2017 patch; compare every jump target before and after. That tells whether to
  repair it or write our own script. Don't reuse their English text without the team's permission.
