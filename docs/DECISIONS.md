# Decisions made while working unattended
(date, what, why, how to reverse)
- 2026-12-25: emulator = the user's Neko Project 21/W, copied to captures/np21w. Reverse: delete that copy, change EMU in emu.py.
- 2026-12-25: created the local git repository (nothing pushed). Reverse: delete .git.
- 2026-12-25: test without a sound board (SND=0, the default in emu.py) until the Disk I/O error is explained. Reverse: SND=2 or 4.
