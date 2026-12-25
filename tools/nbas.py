"""N88-BASIC(86) programs. A program saved with ,P is only every byte rotated right by one bit: rotate left to read.
Line: length (2 bytes, little endian, counts itself), line number (2), tokens, 00.
After the last line comes a plain, NOT rotated 1a, then 00 up to the end of the sector.
Tokens seen: 0f nn = small number, 10-1a = 0-10, 1c nnnn = 16-bit number, 1d + 4 bytes = decimal number, 0c nnnn = &H number, 0e nnnn = line number,
01-09 = that many spaces, OR (straight after a letter) the count of further letters in a variable name.
A 00 inside a line starts a ' comment. Text in quotes is plain, kanji between ESC K and ESC H (pc98text.py)."""
import struct
ROL = bytes(((b << 1) | (b >> 7)) & 255 for b in range(256))
ROR = bytes(((b >> 1) | (b << 7)) & 255 for b in range(256))

def load(data):
    b = data.translate(ROL); out = []; i = 0
    while data[i] != 0x1a or any(data[i + 1:]):
        ln, no = struct.unpack('<HH', b[i:i + 4])
        assert ln >= 5 and i + ln <= len(b) and b[i + ln - 1] == 0, f'bad line at {i:x}'
        assert not out or no > out[-1][0], f'line numbers not ascending at {i:x}'
        out.append([no, b[i + 4:i + ln]]); i += ln
    return out

def save(lines):
    b = b''.join(struct.pack('<HH', len(body) + 4, no) + body for no, body in lines).translate(ROR) + b'\x1a'
    return b + b'\0' * (-len(b) % 256)

def quote_end(body, a):
    """Index of the quote closing the string that starts at a. A kanji code can contain 22 ("), so skip pairs."""
    k = False
    while a < len(body):
        c = body[a]
        if c == 0x1b and body[a + 1:a + 2] in (b'K', b'H'): k = body[a + 1] == 0x4b; a += 2
        elif k: a += 2
        elif c == 0x22: return a
        else: a += 1
    return len(body) - 1

def strings(body):
    if body.lstrip(b'\x01')[:1] == b'\x91': return              # DATA line: words without quotes
    j = 0
    while j < len(body):
        c = body[j]
        if c == 0x22: e = quote_end(body, j + 1); yield j + 1, e; j = e + 1
        elif c in (0x0c, 0x0e, 0x1c): j += 3
        elif c == 0x1d: j += 5
        elif c in (0x0f, 0xff, 0xfe): j += 2
        elif c == 0 and not (j and 65 <= body[j - 1] <= 90): return    # comment
        else: j += 1
