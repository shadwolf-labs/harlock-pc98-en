"""PC-98 N88-DISK BASIC floppies inside .d88 images: read, replace files, write back.

Layout (1.2 MB 2HD): track 0 = 26 sectors x 128 bytes (single density), tracks 1-153 = 26 x 256.
One cluster = one track. Track 70 holds the directory (sectors 1-22, 16 bytes an entry), the ID sector (23)
and three copies of the FAT (24-26). FAT: ff free, fe reserved, c0+n = last cluster with n sectors used,
anything else = next cluster. Directory entry: name 6, ext 3, attribute 1, first cluster 1, ff x5.
Attribute: 01 machine code, 80 tokenised BASIC, 20 saved with ,P (scrambled: see nbas.py), 00 text.
First name byte 00 = deleted, ff = end of the list."""
import struct, zipfile

DIR = 70

class Disk:
    def __init__(self, raw):
        self.raw = bytearray(raw); self.pos = {}
        for t, o in enumerate(struct.unpack('<164I', raw[0x20:0x20 + 656])):
            if not o or o >= len(raw): continue
            n = struct.unpack('<H', raw[o + 4:o + 6])[0]
            for _ in range(n):
                r = raw[o + 2]; ln = struct.unpack('<H', raw[o + 14:o + 16])[0]
                self.pos[t, r] = (o + 16, ln); o += 16 + ln
        assert self.fat(0) == self.fat(1) == self.fat(2), 'FAT copies differ'
    def sector(self, t, r):
        o, n = self.pos[t, r]; return bytes(self.raw[o:o + n])
    def put(self, t, r, b):
        o, n = self.pos[t, r]; assert len(b) == n, (t, r, len(b), n); self.raw[o:o + n] = b
    def track(self, t): return b''.join(self.sector(t, r) for r in range(1, 27))
    def fat(self, k=0): return self.sector(DIR, 24 + k)
    def entries(self):
        for r in range(1, 23):
            s = self.sector(DIR, r)
            for i in range(0, 256, 16):
                e = s[i:i + 16]
                if e[0] == 0xff: return
                yield (r, i), e
    @staticmethod
    def name(e):
        a = e[:6].decode('cp932', 'replace').rstrip(); x = e[6:9].decode('cp932', 'replace').rstrip()
        return a + ('.' + x if x else '')
    def files(self): return {self.name(e): e for _, e in self.entries() if e[0]}
    def chain(self, name):
        c = self.files()[name][10]; fat = self.fat(); out = []
        while True:
            assert 0 < c < 154 and c not in out, f'broken chain in {name}'
            out.append(c)
            if fat[c] >= 0xc0: return out, fat[c] & 0x1f
            c = fat[c]
    def read(self, name):
        ch, last = self.chain(name)
        return b''.join(self.track(c) for c in ch[:-1]) + self.track(ch[-1])[:last * 256]
    def free(self): return [c for c in range(1, 154) if self.fat()[c] == 0xff]
    def write(self, name, data):
        """Replace a file. Stays in its own clusters; takes free ones only if it has to grow."""
        ch, _ = self.chain(name); data = data + b'\0' * (-len(data) % 256); need = max(1, -(-len(data) // 6656))
        fat = bytearray(self.fat())
        if need > len(ch):
            more = self.free()[:need - len(ch)]
            if len(ch) + len(more) < need: raise ValueError(f'{name}: disk full ({need} clusters needed)')
            ch = ch + more
        for c in ch[need:]: fat[c] = 0xff
        ch = ch[:need]
        for i, c in enumerate(ch):
            part = data[i * 6656:(i + 1) * 6656]
            for s in range(len(part) // 256): self.put(c, s + 1, part[s * 256:s * 256 + 256])
            fat[c] = ch[i + 1] if i + 1 < len(ch) else 0xc0 + len(part) // 256
        for k in range(3): self.put(DIR, 24 + k, bytes(fat))
        assert self.read(name) == data

def from_zip(path, letter):
    z = zipfile.ZipFile(path)
    n = [n for n in z.namelist() if n.lower().endswith('.d88') and f'(Disk {letter})' in n]
    assert len(n) == 1, n
    return Disk(z.read(n[0]))
