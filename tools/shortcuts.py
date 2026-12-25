"""Test disks that reach rare screens quickly -> work/test/ (never for release; original text, only numbers changed).
  win_B / win_C    scenario 1: the enemy's first unit (flagship / commander) is a weak type next to ours
  time_B / time_C  scenario 1: turn limit 1
  six_B / six_C    start menu offers the sixth, hidden scenario
  kill_B / kill_C  enemy flagship two hexes away in scenario 1 and all campaign maps, our weapons always win
  camp1_A          'Scenario Game' opens the campaign menu; camp5_A: and a new campaign starts at its last map
  scen1-5_A        the scenario menu starts on that entry; map1-5_A: 'Scenario Game', New = that campaign map
  base_B / base_C  bases beside our first unit (ours left, theirs right); dock_B: a fighter beside two carriers
python -X utf8 tools/shortcuts.py [en]   en = made from the English disks of build.py (win_en_B.d88 ...)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, n88disk, nbas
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
def kill(l):                                                     # enemy flagship two hexes to our right, our leader = Arcadia / Harlock
    n = int(l[2]); l[3] = b'09' + l[3][2:]
    if b'28.42' in l[4] or b'28.42' in l[5]: k = 4 if b'28.42' in l[4] else 5; l[3], l[k] = l[k], l[3]; l[4] = l[4].replace(b'29.42', b'29.44')
    x, y = (int(v) for v in l[3].split()[1].split(b'.')); l[4 + n] = l[4 + n][:3] + b'%02d.%02d' % (x + 2, y) + l[4 + n][8:]
    for i, dx in ((1, 1), (2, 3)):
        if int(l[3 + n]) > 2: l[4 + n + i] = l[4 + n + i][:3] + b'%02d.%02d' % (x + dx, y) + l[4 + n + i][8:]
def strong(l):                                                   # every weapon of our side: 99 power, range 9, 9 shots, always hits
    end = next(i for i in range(5, len(l)) if b'Mazone F' in l[i] or b'%^%>!<%s' in l[i])
    for i in range(5, end):
        if len(l[i]) > 30 and l[i][:3] != b'   ': l[i] = l[i][:-27] + b' 99 09 09 99' + l[i][-15:]
def disk(d): return n88disk.Disk(open(os.path.join(game.WORK, 'test', f'harlock_en_{d}.d88'), 'rb').read()) if EN else n88disk.from_zip(game.zip_path(), d)
out = os.path.join(game.WORK, 'test'); os.makedirs(out, exist_ok=True)
for d, p in (('B', 'HRC000'), ('C', 'HRC001')):
    for tag, name, edit in (('win', p + '.S01', win), ('time', p + '.S01', limit), ('six', 'JOBCON', six)):
        k = disk(d)
        lines(k, name, edit); open(os.path.join(out, f'{tag}{EN}_{d}.d88'), 'wb').write(k.raw)
        print(tag, d, [a.decode('latin1') for a in k.read(name).split(b'\r\n')[1:5]])
    k = disk(d); lines(k, p + '.DAT', strong)
    for e in ('S01', 'C01', 'C02', 'C03', 'C04', 'C05'): lines(k, p + '.' + e, kill)
    open(os.path.join(out, f'kill{EN}_{d}.d88'), 'wb').write(k.raw)
for tag in ('camp1', 'camp5'):                                    # first menu entry goes to the campaign
    k = disk('A'); l = nbas.load(k.read('CO')); m = dict((x[0], x) for x in l)
    m[20170][1] = m[20170][1].replace(b'\xf1\x12', b'\xf1\x11'); old = m[20670][1]
    if tag == 'camp5': m[20670][1] = old.replace(b'\xf1\x11', b'\xf1\x15').replace(b'"01"', b'"05"'); assert old != m[20670][1]
    g = nbas.load(k.read('GDO.sy2')); z = next(x for x in g if x[0] == 3588); assert b'I\x01K\xf1\x11' in z[1], z
    z[1] = z[1].replace(b'I\x01K\xf1\x11', b'I\x01K\xf0\x10'); k.write('GDO.sy2', nbas.save(g))    # IK=1 -> IK>0: any unit lost ends the battle
    k.write('CO', nbas.save(l)); open(os.path.join(out, f'{tag}{EN}_A.d88'), 'wb').write(k.raw)
for d, p, own in (('B', 'HRC000', b'09'), ('C', 'HRC001', b'09')):                    # bases on both sides of our first unit; dock: carriers there
    k = disk(d)
    def first(l): kill(l); global X, Y, M; X, Y = (int(v) for v in l[3].split()[1].split(b'.')); M = l[1].split()[-1].decode()
    lines(k, p + '.S01', first)
    def base(l):
        r = bytearray(l[Y - 1])
        for dx, v in ((-3, b'13'), (-2, b'13'), (-1, b'13'), (1, b'14'), (2, b'14'), (3, b'14')): o = (X + dx) * 2 - Y % 2 - 1; r[o:o + 2] = v
        l[Y - 1] = bytes(r)
    def far(l): n = int(l[2]); l[4 + n] = l[4 + n][:3] + b'34.44' + l[4 + n][8:]
    lines(k, M, base); lines(k, p + '.S01', far); open(os.path.join(out, f'base{EN}_{d}.d88'), 'wb').write(k.raw)
k = disk('B')
def dock(l):
    n = int(l[2]); keep = l[4 + n:7 + n]; kill(l); l[4 + n:7 + n] = keep; l[3] = b'06 07.23 35 '; l[4] = b'09 08.23' + l[4][8:]; l[5] = b'09 09.23' + l[5][8:]; l[6] = b'09 10.23' + l[6][8:]
def rough(name, edit):
    b = k.read(name); body, tail = b.split(b'\x1a', 1); l = body.split(b'\r\n'); edit(l); n = b'\r\n'.join(l) + b'\x1a'; k.write(name, n.ljust(len(b), b'\0'))
rough('HRC000.S01', dock); open(os.path.join(out, f'dock{EN}_B.d88'), 'wb').write(k.raw)
for n in range(1, 6):                                            # start menus with scenario n / campaign map n already chosen
    for tag in ('scen', 'map'):
        k = disk('A'); l = nbas.load(k.read('CO')); m = dict((x[0], x) for x in l); v = b'\xf1' + bytes([0x10 + n])
        if tag == 'scen': m[20240][1] = m[20240][1].replace(b'B\x01I\xf1\x11', b'B\x01I' + v, 1)
        else:
            m[20170][1] = m[20170][1].replace(b'\xf1\x12', b'\xf1\x11'); m[20670][1] = m[20670][1].replace(b'\xf1\x11', v).replace(b'"01"', b'"%02d"' % n)
        assert n == 1 or bytes([0x10 + n]) in m[20240 if tag == 'scen' else 20670][1]
        k.write('CO', nbas.save(l)); open(os.path.join(out, f'{tag}{n}{EN}_A.d88'), 'wb').write(k.raw)
