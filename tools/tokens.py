"""Work out N88-BASIC tokens by matching the scrambled programs with the plain-text source of older versions left in
disk A's deleted areas. Prints token -> keyword with the number of lines agreeing. Reading only."""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, n88disk, nbas
A = n88disk.from_zip(game.zip_path(), 'A')
raw = b''.join(A.track(t) for t in A.free())
src = collections.defaultdict(set)
for m in re.finditer(rb'(?:^|[\r\n])(\d{1,5}) ([^\r\n\x00]{3,250})(?=\r)', raw): src[int(m[1])].add(m[2])
print(len(src), 'line numbers with old source text')
def parts(b):
    """list of (kind, value): t = token, s = literal text"""
    i = 0; q = False
    while i < len(b):
        c = b[i]
        if q:
            j = nbas.quote_end(b, i); yield 's', b[i:j + 1]; i = j + 1; q = False; continue
        if c == 0x22: q = True; yield 's', b'"'; i += 1
        elif c == 0:
            if i and 65 <= b[i - 1] <= 90 and i < len(b) - 1: i += 1; continue
            yield 'e', b''; return
        elif c == 0x0f: yield 's', str(b[i + 1]).encode(); i += 2
        elif c in (0x0e, 0x1c): yield ('s', str(int.from_bytes(b[i + 1:i + 3], 'little')).encode()) if c == 0x1c else ('n', b''); i += 3
        elif c == 0x1d: yield 'n', b''; i += 5
        elif c == 0x0c: yield 'n', b''; i += 3
        elif 0x10 <= c <= 0x1a: yield 's', str(c - 16).encode(); i += 1
        elif c < 10: i += 1
        elif c in (0xff, 0xfe) and i + 1 < len(b): yield 't', b[i:i + 2]; i += 2
        elif c >= 0x80: yield 't', b[i:i + 1]; i += 1
        else: yield 's', bytes([c]); i += 1
votes = collections.defaultdict(collections.Counter); used = 0
for p in ('CO', 'GDO.sy2', 'GDO.end'):
    for no, body in nbas.load(A.read(p)):
        toks = []; rx = b''
        for k, v in parts(body):
            if k == 's': rx += b' *' + re.escape(v)
            elif k == 'n': rx += rb' *[&HA-F0-9*.a-z]*?'
            elif k == 't': toks.append(v); rx += rb' *([A-Z$]+|[-+*/=<>^\\])'
            elif k == 'e': break
        if not toks: continue
        for s in src.get(no, ()):
            m = re.match(rx + rb' *(?:\'.*|$)', s)
            if m:
                used += 1
                for t, g in zip(toks, m.groups()): votes[t][g] += 1
print(used, 'lines matched')
if __name__ == '__main__':
    for t, c in sorted(votes.items()): print(t.hex(), ' '.join(f'{k.decode()}:{n}' for k, n in c.most_common(3)))
    left = collections.Counter(v for p in ('CO', 'GDO.sy2', 'GDO.end') for _, b in nbas.load(A.read(p)) for k, v in parts(b) if k == 't' and v not in votes)
    print('still unknown:', {k.hex(): n for k, n in left.items()})
