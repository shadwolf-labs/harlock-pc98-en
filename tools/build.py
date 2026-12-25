"""Builds the English disks -> work/test/harlock_en_A/B/C.d88. Texts: text/program.tsv, data.tsv, ers.bas (by place, no
Japanese). First proves that every file and disk rebuilds byte for byte. Checks widths, sizes and leftovers.
python -X utf8 tools/build.py [soundfix]   soundfix = also repair the music driver (sound_fix below) -> harlock_en_sound_B/C.d88
Waiting for the user's decision: it is a bug fix of the original, not translation."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, n88disk, nbas, pc98text as T
TXT = os.path.join(game.ROOT, 'text'); PROG = ('CO', 'GDO.sy2', 'GDO.end')
tsv = lambda n: [l.split('\t') for l in open(os.path.join(TXT, n), encoding='ascii').read().split('\n') if l and l[0] != '#']
def split(b): body, tail = b.split(b'\x1a', 1); return body.split(b'\r\n')
def join(l, old):
    b = b'\r\n'.join(l) + b'\x1a'; return b + b'\0' * (max(len(old), -(-len(b) // 256) * 256) - len(b))
def programs(A):
    todo = {}
    for place, en in tsv('program.tsv'):
        f, no, i = re.match(r'(.+):(\d+)#(\w+)$', place).groups(); en, flag = en.rsplit('|', 1); todo.setdefault((f, int(no)), {})[i] = (en, flag)
    n = 0
    for f in PROG:
        old = A.read(f); lines = nbas.load(old); assert nbas.save(lines) == old, f
        for l in lines:
            t = todo.pop((f, l[0]), None)
            if not t: continue
            if 'D' in t:
                k = l[1].index(b'\x91') + 1; words = t['D'][0].split(','); src = l[1][k:-1].strip().split(b',')
                # commas inside kanji codes: split on decoded text instead
                src = T.decode(l[1][k:-1]).strip().split(','); assert len(src) == len(words) == 14, (f, l[0], len(src))
                raw = [T.encode(src[13 - int(w[1])]) if w[0] == '<' and w[1:2] != '3' else w for w in words]
                if '<3>' in words: raw[words.index('<3>')] = b'\x1bK\x2d\x62\x1bH'
                raw = [w if isinstance(w, bytes) else b'"' + w.encode() + b'"' for w in raw]
                l[1] = l[1][:k] + b' ' + b','.join(raw) + b'\0'; n += 1; continue
            spans = list(nbas.strings(l[1]))
            for i, (en, flag) in sorted(t.items(), key=lambda x: -int(x[0])):
                a, b = spans[int(i)]; o = T.decode(l[1][a:b])
                assert flag == '*' or T.columns(en) <= T.columns(o), (f, l[0], en)
                l[1] = l[1][:a] + en.encode() + l[1][b:]; n += 1
        new = nbas.save(lines); assert nbas.load(new) == lines; assert len(new) <= len(old), (f, len(new), len(old)); A.write(f, new)
    assert not todo, todo
    old = A.read('ERS'); l = split(old); en = {x.split()[0]: x for x in open(os.path.join(TXT, 'ers.bas'), encoding='ascii').read().split('\n') if x}
    l = [en.pop(x.split()[0].decode()).encode() if x.split() and x.split()[0].decode() in en else x for x in l]; assert not en
    new = join(l, old); assert len(new) == len(old); A.write('ERS', new)
    return n
def data(disks):
    todo = {}; n = 0
    for place, en in tsv('data.tsv'):
        f, no = place.rsplit(':', 1); todo.setdefault(f, {})[int(no) - 1] = en
    for f, t in todo.items():
        d, name = f.split('/'); k = disks[d]; old = k.read(name); l = split(old); assert join(l, old) == old, f
        for i, en in t.items():
            assert ',' not in en and '"' not in en, en
            if name.endswith('.DAT') and re.match(rb'  \S', l[i]):         # weapon: name columns 3-9, then the numbers
                m = re.search(rb'( \d\d){9}$', l[i]); l[i] = b'  ' + en.ljust(7).encode() + m[0]; assert len(l[i]) == 36
            elif re.search(r'\.[SC]0\d$', name) and i: l[i] = l[i][:12] + en.encode(); assert re.match(rb'\d\d \d\d.\d\d \d\d $', l[i][:12]), l[i]
            else: l[i] = en.encode()
            n += 1
        k.write(name, join(l, old))
        if re.search(r'DAT$|[SC]0\d$', name):
            left = [T.decode(x) for x in l if b'\x1bK' in x and T.decode(x)[12:].strip(' \u3000') or any(0xa1 <= c <= 0xdf for c in x)]
            assert not left, (f, left)
    return n
def build():
    D = {x: n88disk.from_zip(game.zip_path(), x) for x in 'ABC'}
    for d in D.values():
        before = bytes(d.raw)
        for n in d.files(): d.write(n, d.read(n))
        assert bytes(d.raw) == before, 'round trip changed the disk'
    p, q = programs(D['A']), data(D)
    for x in PROG:
        for no, b in nbas.load(D['A'].read(x)):
            for a, e in nbas.strings(b):
                if b'\x1bK' in b[a:e] or any(0xa1 <= c <= 0xdf for c in b[a:e]): print('  still Japanese or full-width:', x, no, T.decode(b[a:e]))
    if os.path.exists(os.path.join(os.path.dirname(__file__), 'title.py')):
        import title; title.apply(D)
    return D, p, q
def sound_fix(D):
    """BM2.BIN start-up writes to 0000:05FA (BIOS pointer to the 2HD floppy settings) because DS = 0 when it calls its chip-write
    routine; after that every disk access fails on machines whose BIOS uses the pointer. The call only repeats the write of
    chip register 7 made just before, so its 3 bytes become NOPs."""
    for x in 'BC':
        b = bytearray(D[x].read('BM2.BIN')); assert b[0x725:0x728].hex() == 'e8b9fe'; b[0x725:0x728] = b'\x90' * 3; D[x].write('BM2.BIN', bytes(b))
def out(d, name):
    o = os.path.join(game.WORK, 'test'); os.makedirs(o, exist_ok=True); open(os.path.join(o, name + '.d88'), 'wb').write(d.raw)
if __name__ == '__main__':
    D, p, q = build()
    for x, d in D.items(): out(d, 'harlock_en_' + x)
    print(f'round trips exact; {p} program texts, {q} data texts; work/test/harlock_en_A/B/C.d88 written')
    if sys.argv[1:] == ['soundfix']:
        sound_fix(D)
        for x in 'BC': out(D[x], 'harlock_en_sound_' + x)
        print('also harlock_en_sound_B/C.d88 (music driver repaired)')
