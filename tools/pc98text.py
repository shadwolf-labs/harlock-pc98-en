"""NEC JIS text: ESC K = two-byte kanji on, ESC H = off. Outside kanji: ASCII and half-width katakana (a1-df).
On screen a kanji is 2 columns and an ASCII letter 1. In the file a kanji is 2 bytes plus 4 for the ESC pair."""
def decode(b):
    out = ''; i = 0; k = False
    while i < len(b):
        c = b[i]
        if c == 0x1b and b[i + 1:i + 2] in (b'K', b'H'): k = b[i + 1] == 0x4b; i += 2; continue
        if k and i + 1 < len(b):
            try: out += (b'\x1b$B' + b[i:i + 2]).decode('iso2022_jp')
            except UnicodeDecodeError: out += f'<{b[i]:02x}{b[i+1]:02x}>'
            i += 2; continue
        out += bytes([c]).decode('cp932') if 0xa1 <= c <= 0xdf else chr(c) if 32 <= c < 127 or c in (10, 13) else f'<{c:02x}>'
        i += 1
    return out
def encode(s):
    out = b''; k = False
    for ch in s:
        c = ch.encode('cp932')
        if len(c) == 1:
            if k: out += b'\x1bH'; k = False
            out += c
        else:
            if not k: out += b'\x1bK'; k = True
            out += ch.encode('iso2022_jp')[3:5]
    return out + (b'\x1bH' if k else b'')
def columns(s): return sum(len(c.encode('cp932')) for c in s)
