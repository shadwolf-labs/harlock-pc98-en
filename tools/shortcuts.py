"""Test disks that reach rare screens quickly -> work/test/ (never for release; original text, only numbers changed).
  win_B / win_C    scenario 1: the enemy's first unit (flagship / commander) is a weak type next to ours
  time_B / time_C  scenario 1: turn limit 1
  six_B / six_C    start menu offers the sixth, hidden scenario
python -X utf8 tools/shortcuts.py [en]   en = made from the English disks of build.py (win_en_B.d88 ...)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, n88disk
EN = '_en' if sys.argv[1:] == ['en'] else ''
def lines(disk, name, edit):
    d = disk.read(name); body, tail = d.split(b'\x1a', 1); l = body.split(b'\r\n'); edit(l)
    new = b'\r\n'.join(l); assert len(new) == len(body), (name, len(new), len(body)); disk.write(name, new + b'\x1a' + tail)
def win(l):
    if l[5][15:].strip() == b'\xca\xb0\xdb\xaf\xb8' or b'28.42' in l[5]: l[3], l[5] = l[5], l[3]   # boarding: Harlock first
    step = 2                                                     # fleet: the cursor moves two hexes a tap
    if b'28.42' in l[3]: step = 1; l[4] = l[4].replace(b'29.42', b'29.44')     # free the hex beside Harlock
    n = int(l[2]); own, foe = l[3].split(), 4 + n - 0
    x, y = (int(v) for v in own[1].split(b'.'))
    head = l[foe]; weak = l[4 + n + int(l[3 + n]) - 1][:2]
    l[foe] = weak + b' %02d.%02d' % (x + step, y) + head[8:]
def limit(l): l[1] = b'   1' + l[1][4:]
def six(l): assert l[14] == b'5'; l[14] = b'6'
out = os.path.join(game.WORK, 'test'); os.makedirs(out, exist_ok=True)
for d, p in (('B', 'HRC000'), ('C', 'HRC001')):
    for tag, name, edit in (('win', p + '.S01', win), ('time', p + '.S01', limit), ('six', 'JOBCON', six)):
        k = n88disk.Disk(open(os.path.join(out, f'harlock_en_{d}.d88'), 'rb').read()) if EN else n88disk.from_zip(game.zip_path(), d)
        lines(k, name, edit); open(os.path.join(out, f'{tag}{EN}_{d}.d88'), 'wb').write(k.raw)
        print(tag, d, [a.decode('latin1') for a in k.read(name).split(b'\r\n')[1:5]])
