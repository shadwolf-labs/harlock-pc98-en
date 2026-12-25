"""N88-BASIC(86) programs. A program saved with ,P is only every byte rotated right by one bit: rotate left to read.
Line: length (2 bytes, little endian, counts itself), line number (2), tokens, 00.
After the last line comes a plain, NOT rotated 1a, then 00 up to the end of the sector.
Tokens seen: 0f nn = small number, 10-1a = 0-10, 1c nnnn = 16-bit number, 0c nnnn = &H number, 0e nnnn = line number,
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

def strings(body):
    j = 0
    while (a := body.find(b'"', j)) >= 0:
        e = body.find(b'"', a + 1); e = len(body) - 1 if e < 0 else e
        yield a + 1, e; j = e + 1
