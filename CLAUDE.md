# Harlock PC-98 translation - project guide

English fan translation of the PC-98 game *Uchuu Kaizoku Captain Harlock* (Family Soft, 1992): a turn-based hex
strategy game with a fleet mode (disk B) and a boarding / hand-to-hand mode (disk C). Translation only, not a port: it
stays a PC-98 game. First PC-98 project here; the working rules are those of D:\claude\Harlock PS2 (read its CLAUDE.md
and docs/ for method; never edit that folder). None of its format tools apply: this game is an N88-BASIC program.

**Read NOTES.md first**, then docs/PLAN.md. The feasibility study (2026-12-25) already solved the file formats and wrote
the tools; the game runs in the private emulator (tools/emu.py). State: docs/progress.md.

## The user
- Not a programmer. Plain English, explain any jargon. Short reports; say clearly what you need from them.
- Decisions: the options, what each means for the game, and a recommendation with reasons.
- When they must do something: one step at a time, wait for them to confirm.
- Never claim something works without proof (screenshots, test runs); say what is a guess.
- Ask before anything that can't be undone (deleting, pushing to GitHub, publishing).

## Ground rules
- Never modify, move or rename the .zip. Work on copies in work/; every test disk is a new file.
- Only translation-related changes. Must stay valid for a real PC-98: no emulator-only tricks.
- Names from docs/GLOSSARY.md. "Translation by shadwolf-labs" on the title screen.
- Change text by rebuilding files with tools/, never by hex-editing scrambled programs. Every rebuild must first pass
  the unchanged round trip (tools/first_english.py shows how).
- Emulator automation stays invisible (hidden desktop, private emulator copy in captures/, never take focus), as in the
  PS2 projects. Don't download PC-98 ROM files; the user supplies them.
- Git: user shadwolf-labs, 344594856+shadwolf-labs@users.noreply.github.com. Commit after each working step. Never commit
  game data or anything extracted from it (*.zip, *.d88, work/, captures/, ROM files). Push only when the user says so.
- Release patches: made with smallpatch.py from ..\_patch tool (read CLAUDE_section.md there), one per changed disk, against
  the .d88 files in this zip. Keep the original game's data out of the patch.

## Every task
- At the end, update docs/progress.md (finished, learned, didn't work, next step) without being asked.
- Working unattended: take the option most consistent with docs/PLAN.md, log it in docs/DECISIONS.md with how to
  reverse it, and move on.

## Tools (Python 3; `python -X utf8 tools/X.py`)
**build.py** (text/*.tsv + title.py -> English disks work/test/harlock_en_A/B/C.d88; music repair included, `nosoundfix` leaves it out) · title.py (title picture) · keys.py (calm keys; `nokeyfix` leaves it out) ·
extract.py (disks -> work/, all Japanese -> work/strings.tsv) · pictures.py (pictures -> PNG; Pillow, numpy) ·
first_english.py (round-trip check + proof disks in work/test/) · n88disk.py (disk image and file system) ·
emu.py (invisible emulator runs, screenshots) · contact.py (contact sheets) · listing.py (readable
programs) · tokens.py (command table) · textmap.py (text -> screen) · shortcuts.py (test disks for rare screens) ·
nbas.py (BASIC programs) · pc98text.py (text codes) · game.py (paths)
