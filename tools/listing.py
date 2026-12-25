"""Rough readable listing of a BASIC program: python -X utf8 tools/listing.py CO|GDO.sy2|GDO.end [first last | text]
Only tokens worked out so far are named (TOK); others stay as symbols. For reading, never for rebuilding."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, nbas, pc98text as T
# From tokens.py (matched against old source text on the disk); lines marked * are read from context only.
W = {0x82: 'BLOAD', 0x83: 'BEEP', 0x84: 'CONSOLE', 0x86: 'CLOSE', 0x89: 'CALL', 0x8b: 'CHAIN', 0x8e: 'COLOR', 0x8f: 'CLS',
     0x94: 'DEFINT', 0x98: 'DEF', 0x9d: 'ERROR', 0x9e: 'FOR', 0xa3: 'GOTO', 0xa4: 'GOSUB', 0xa5: 'GET', 0xa7: 'INPUT', 0xa8: 'IF',
     0xac: 'LOCATE', 0xb0: 'LINE', 0xb7: 'NEXT', 0xbb: 'OPEN', 0xbd: 'ON', 0xc0: 'PRINT', 0xc1: 'PUT', 0xc2: 'POKE', 0xc3: 'PSET',
     0xc5: 'PAINT', 0xc6: 'RETURN', 0xc8: 'RUN', 0xcf: 'ROLL', 0xd0: 'SCREEN', 0xd1: 'STOP', 0xd5: 'STEP', 0xd6: 'THEN', 0xda: 'TO',
     0xdc: 'USING', 0xe4: 'SEG', 0xf8: 'AND', 0xf9: 'OR', 0xfa: 'XOR', 0xfd: 'MOD',
     0x99: 'ELSE', 0x92: 'DIM', 0x91: 'DATA', 0xc7: 'READ', 0xc9: 'RESTORE', 0x8d: 'CIRCLE', 0x9b: 'ERASE', 0xde: 'WIDTH', 0xa9: 'KEY', 0xcb: 'RESUME', 0xce: 'RANDOMIZE'}  # *
TOK = {**{k: f' {v} ' for k, v in W.items()}, **{0xf0: '>', 0xf1: '=', 0xf2: '<', 0xf3: '+', 0xf4: '-', 0xf5: '*', 0xf6: '/'}}
FN = {0x81: 'MID$', 0x90: 'ABS', 0x9c: 'CHR$', 0xa1: 'EOF', 0xa6: 'INT', 0xa7: 'INP', 0xa8: 'INKEY$', 0xad: 'LEFT$', 0xb6: 'RIGHT$',
      0xb7: 'RND', 0xba: 'SQR', 0xbc: 'STR$', 0xbe: 'SPACE$', 0xc0: 'VAL', 0xc3: 'VARPTR', 0xc8: 'KLEN', 0xcc: 'AKCNV$',
      0xb5: 'PEEK', 0x84: 'TIME$', 0xac: 'LEN', 0x92: 'ASC'}  # *
def show(b):
    o = ''; i = 0; q = False
    if b.lstrip(b'\x01')[:1] == b'\x91': return 'DATA ' + T.decode(b.lstrip(b'\x01')[1:-1]).replace('<01>', '')
    while i < len(b):
        c = b[i]
        if c == 0x22: q = not q; o += '"'; i += 1; continue
        if q:
            j = nbas.quote_end(b, i); o += T.decode(b[i:j]); i = j; continue
        if c == 0:
            if i and 65 <= b[i - 1] <= 90 and i < len(b) - 1: i += 1; continue    # one-letter variable name
            if i < len(b) - 1: o += "'" + T.decode(b[i + 1:-1]).lstrip("'")
            break
        w = int.from_bytes(b[i + 1:i + 3], 'little')
        if c == 0x0f: o += str(b[i + 1]); i += 2
        elif c == 0x1d:                                     # Microsoft 4-byte decimal
            m = int.from_bytes(b[i + 1:i + 4], 'little'); x = b[i + 4]
            o += '0' if not x else f"{(-1 if m >> 23 else 1) * (m & 0x7fffff | 0x800000) * 2.0 ** (x - 152):.6g}"; i += 5
        elif c == 0x0e: o += f'[{w}]'; i += 3
        elif c == 0x0c: o += f'&H{w:X}'; i += 3
        elif c == 0x1c: o += str(w); i += 3
        elif 0x10 <= c <= 0x1a: o += str(c - 16); i += 1
        elif c < 10: i += 1
        elif c == 0xff: o += FN.get(b[i + 1], f'{{ff{b[i+1]:02x}}}'); i += 2
        elif c in TOK: o += TOK[c]; i += 1
        elif 32 <= c < 127: o += chr(c); i += 1
        else: o += f'{{{c:02x}}}'; i += 1
    return re.sub(' +', ' ', o) if '"' not in o else o
if __name__ == '__main__':
    n, a = sys.argv[1], sys.argv[2:]
    for no, b in nbas.load(open(os.path.join(game.WORK, 'A', n), 'rb').read()):
        s = show(b)
        if not a or (len(a) == 2 and int(a[0]) <= no <= int(a[1])) or (len(a) == 1 and a[0] in s): print(no, s)
