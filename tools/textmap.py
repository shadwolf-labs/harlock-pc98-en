"""work/text_map.tsv: every distinct Japanese text of the three programs once, with its places, columns, where it is
printed (LOCATE x,y before it) and the screen it belongs to. Run extract.py first."""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, nbas, listing
# first line, last line, screen (from reading the listings and the emulator runs)
CO = [(1000, 1500, 'start-up'), (2100, 2120, 'level letters'), (20000, 20490, 'start menu'), (20600, 20690, 'campaign menu'),
      (45000, 46100, 'disk check (Classic Operation)'), (55000, 55050, 'unit-name word lists')]
BT = [(3540, 3540, 'message: out of fuel'), (3587, 3587, 'message: flagship/commander lost'), (3710, 3800, 'reinforcements'),
      (5640, 5640, 'launch: no free hex'), (5770, 5776, 'launch: choose load-out'), (5838, 5854, 'message: base / colony'),
      (5994, 5994, 'campaign: loading'), (7700, 7800, 'unit panel'), (8130, 8130, 'main buttons'), (8370, 8372, 'weapon menu'),
      (9030, 9030, 'unit panel'), (9110, 9160, 'docking / resupply'), (9440, 9440, 'turn box'), (9470, 9480, 'system / option buttons'),
      (9635, 9635, 'stats table'), (9735, 9789, 'unit list'), (9920, 9930, 'fight: shield'), (11570, 11570, 'computer reinforcements'),
      (30060, 30080, 'result screen'), (32100, 32300, 'unit naming'), (45500, 45540, 'fight: advice balloon')]
rows = {}
for l in open(os.path.join(game.WORK, 'strings.tsv'), encoding='utf-8').read().split('\n'):
    d, f, place, cols, text = l.split('\t')
    if f not in ('CO', 'GDO.sy2', 'GDO.end'): continue
    no = int(place.split('#')[0])
    scr = next((s for a, b, s in (CO if f == 'CO' else []) + BT if a <= no <= b), '?')
    r = rows.setdefault((text, scr), [cols, []]); r[1].append(f'{f}:{place}')
src = {f: dict(nbas.load(open(os.path.join(game.WORK, 'A', f), 'rb').read())) for f in ('CO', 'GDO.sy2', 'GDO.end')}
out = ['screen\tcolumns\tJapanese\tplaces\tcode']
for (text, scr), (cols, pl) in sorted(rows.items(), key=lambda x: x[0][1]):
    f, no = pl[0].split('#')[0].split(':'); out.append('\t'.join((scr, cols, text, ' '.join(pl), listing.show(src[f][int(no)])[:200])))
open(os.path.join(game.WORK, 'text_map.tsv'), 'w', encoding='utf-8').write('\n'.join(out))
print(len(out) - 1, 'distinct texts;', 'unplaced:', [k[0] for k in rows if k[1] == '?'])
print(collections.Counter(k[1] for k in rows))
