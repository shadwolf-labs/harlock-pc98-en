"""Rough readable listing of a BASIC program: python -X utf8 tools/listing.py CO|GDO.sy2|GDO.end [first last | text]
Only tokens worked out so far are named (TOK); others stay as symbols. For reading, never for rebuilding."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game, nbas, pc98text as T
TOK = {0xf1: '=', 0xf0: '>', 0xf2: '<', 0xf3: '+', 0xf4: '-', 0xf5: '*', 0xf6: '/', 0xf8: ' AND ', 0xf9: ' OR ', 0xfd: ' MOD ',
       0x8e: 'COLOR ', 0x9e: 'FOR ', 0x99: ' ELSE ', 0xd6: ' THEN ', 0xa8: 'IF ', 0xa4: 'GOSUB ', 0xa3: 'GOTO ', 0xda: ' TO ',
       0xb7: 'NEXT', 0xc6: 'RETURN', 0xc0: 'PRINT ', 0xac: 'LOCATE ', 0xb0: 'LINE ', 0x91: 'DATA', 0x83: 'BEEP ', 0x89: 'CALL ',
       0x92: 'DIM ', 0x98: 'DEF SEG', 0xbb: 'OPEN ', 0xd0: 'SCREEN ', 0xdc: ' USING ', 0x86: 'CLOSE', 0xc7: 'READ '}
FN = {0xa7: 'INP', 0xc0: 'VAL', 0xbe: 'SPACE$', 0xbc: 'STR$', 0xb6: 'RIGHT$', 0xa6: 'INT', 0xb5: 'PEEK', 0x81: 'MID$', 0x90: 'ABS'}
def show(b):
    o = ''; i = 0; q = False
    while i < len(b):
        c = b[i]
        if c == 0x22: q = not q; o += '"'; i += 1; continue
        if q:
            j = b.find(b'"', i); j = len(b) if j < 0 else j; o += T.decode(b[i:j]); i = j; continue
        if c == 0:
            if i and 65 <= b[i - 1] <= 90 and i < len(b) - 1: i += 1; continue    # one-letter variable name
            if i < len(b) - 1: o += "'" + T.decode(b[i + 1:-1]).lstrip("'")
            break
        w = int.from_bytes(b[i + 1:i + 3], 'little')
        if c == 0x0f: o += str(b[i + 1]); i += 2
        elif c == 0x0e: o += f'[{w}]'; i += 3
        elif c == 0x0c: o += f'&H{w:X}'; i += 3
        elif c == 0x1c: o += str(w); i += 3
        elif 0x10 <= c <= 0x1a: o += str(c - 16); i += 1
        elif c < 10: i += 1
        elif c == 0xff: o += FN.get(b[i + 1], f'{{ff{b[i+1]:02x}}}'); i += 2
        elif c in TOK: o += TOK[c]; i += 1
        elif 32 <= c < 127: o += chr(c); i += 1
        else: o += f'{{{c:02x}}}'; i += 1
    return o
if __name__ == '__main__':
    n, a = sys.argv[1], sys.argv[2:]
    for no, b in nbas.load(open(os.path.join(game.WORK, 'A', n), 'rb').read()):
        s = show(b)
        if not a or (len(a) == 2 and int(a[0]) <= no <= int(a[1])) or (len(a) == 1 and a[0] in s): print(no, s)
