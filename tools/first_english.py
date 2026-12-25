"""Proof build: a few English words on copies of disks A and B -> work/test/. Wording is a placeholder.
Also proves the tools lose nothing: every program and disk must rebuild byte for byte first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, n88disk, nbas, pc98text as T
def swap(body, pairs, hits):
    for jp, en in pairs:
        a, b = T.encode(jp), en.encode()
        if a in body:
            assert T.columns(en) == T.columns(jp), (jp, en)
            body = body.replace(a, b); hits.append(jp)
    return body
A = n88disk.from_zip(game.zip_path(), 'A'); B = n88disk.from_zip(game.zip_path(), 'B')
for d in (A, B):
    before = bytes(d.raw)
    for n in d.files(): d.write(n, d.read(n))
    assert bytes(d.raw) == before, 'round trip changed the disk'
menu = [('移動', 'Move'), ('攻撃', 'Atk '), ('発艦', 'Lnch')]
hits = []
for n in ('CO', 'GDO.sy2', 'GDO.end'):
    data = A.read(n); lines = nbas.load(data)
    assert nbas.save(lines) == data, 'round trip changed ' + n
    lines = [[no, swap(b, menu, hits) if no == 8130 else b] for no, b in lines]
    A.write(n, nbas.save(lines))
j = B.read('JOBCON'); jp = T.encode('艦隊戦'); assert j.count(jp) == 1
B.write('JOBCON', j.replace(jp, b'Fleet '))
out = os.path.join(game.WORK, 'test'); os.makedirs(out, exist_ok=True)
for d, n in ((A, 'A'), (B, 'B')): open(os.path.join(out, f'harlock_test_{n}.d88'), 'wb').write(d.raw)
print('round trips exact; replaced', len(hits) + 1, 'words; written to work/test')
