"""Calm keys (user decision 2026-12-25). The game polled whether a key is down, so one press counted many times, and taps
during its pauses were lost. Every key loop now asks one routine, *KIN, which returns K0, K1, K9 like the old lines did:
  Space, Enter, Esc, F keys: once per press.  Direction keys: once, again after 0.35 s, then every 0.1 s while held.
*KWA waits KD rounds or until the keys change (then KT=KD+2). *KCL measures at start-up how many times 20 rounds fit in a
second (KM), so the timing does not depend on the machine's speed. Used by build.py; `nokeyfix` there leaves it out."""
import re, struct
import nbas
KW = {'GOSUB': 0xa4, 'GOTO': 0xa3, 'IF': 0xa8, 'THEN': 0xd6, 'FOR': 0x9e, 'TO': 0xda, 'NEXT': 0xb7, 'RETURN': 0xc6, 'AND': 0xf8, 'OR': 0xf9}
OP = {'>': 0xf0, '=': 0xf1, '<': 0xf2, '+': 0xf3, '-': 0xf4, '*': 0xf5}
def name(n): return n[:1].encode() + bytes([len(n) - 1]) + n[1:].encode()
def tok(s):
    """BASIC text -> tokens; [n] = line number. Only what is needed here."""
    o = b''; i = 0
    while i < len(s):
        m = re.compile(r"(\s+)|\[(\d+)\]|&H([0-9A-F]+)|(\d+)|(INP)\(|(TIME\$)|(\*)([A-Z][A-Z0-9.]*)(?<![0-9])|([A-Z][A-Z0-9.]*)(\$?)|([-+*=<>])|([():'])").match(s, i)
        assert m, s[i:]; i = m.end(); sp, ln, hx, num, inp, tim, st, lab, var, dol, op, pun = m.groups()
        if st and o and (o[-1] not in b':' and not o.endswith((b'\xa4\x01', b'\xa3\x01'))): i = m.start() + 1; o += bytes([OP['*']]); continue
        if sp: o += bytes([len(sp)])
        elif ln: o += b'\x0e' + struct.pack('<H', int(ln))
        elif hx: o += b'\x0c' + struct.pack('<H', int(hx, 16))
        elif num: n = int(num); o += bytes([16 + n]) if n <= 9 else bytes([15, n]) if n < 256 else b'\x1c' + struct.pack('<H', n)
        elif inp: o += b'\xff\xa7('
        elif tim: o += b'\xff\x84'
        elif lab: o += b'*' + name(lab)
        elif var in KW: o += bytes([KW[var]])
        elif var: o += name(var) + dol.encode()
        elif op: o += bytes([OP[op]])
        else: o += b"\0'" if pun == "'" else pun.encode()          # a comment is 00 27
    return o + b'\0'
OLD = 'K0=INP(&HE0):K1=INP(&HE1):K9=INP(&HE9)'
KIN = {8391: '*KIN:' + OLD,
       8392: ' IF K0+K1+K9=765 THEN KO=255:KP=255:KQ=255: RETURN',
       8393: ' IF (K9=KQ AND K9<>255) OR (K1=127 AND KP=127) THEN K0=255:K1=255:K9=255: RETURN',
       8394: ' IF K0<>KO OR K1<>KP OR K9<>KQ THEN KO=K0:KP=K1:KQ=K9:KL=KM*7: RETURN',
       8395: 'KD=KL: GOSUB *KWA: IF KT=KD+2 THEN [8391]',
       8396: 'KL=KM*2: RETURN',
       8397: '*KWA: FOR KT=1 TO KD',
       8398: ' IF INP(&HE0)<>KO OR INP(&HE1)<>KP OR INP(&HE9)<>KQ THEN KT=KD+1',
       8399: ' NEXT : RETURN'}
KCL = {8381: "*KCL:KD=20:KM=0:I$=TIME$",
       8382: ' IF I$=TIME$ THEN [8382]',
       8383: 'I$=TIME$',
       8384: 'KO=INP(&HE0):KP=INP(&HE1):KQ=INP(&HE9): GOSUB *KWA:KM=KM+1: IF I$=TIME$ AND KM<1600 THEN [8384]',
       8385: ' RETURN'}
P = ' FOR T=0 TO PC*%d:NEXT'
# program -> line: (old text, new text). The old text is checked against the disk.
ORIGINAL = {'CO': 20224, 'GDO.sy2': 48640, 'GDO.end': 23552}       # sizes on the Japanese disk: never larger
EDIT = {
 'CO': {8432: (P % 90, "'"), 8440: (OLD, ' GOSUB *KIN'), 20108: (P % 400, "'"), 20210: (P % 400, "'"), 20310: (P % 400, "'"),
        20610: (P % 400, "'"), 21010: (P % 200, "'"), 7860: (P % 300, "'"), 7870: (' IF INP(&HE9)<>127 THEN [7870]', ' GOSUB *KIN: IF K9<>127 THEN [7870]')},
 'GDO.sy2': {3930: (P % 60, "'"), 3940: (OLD, ' GOSUB *KIN'), 4100: ('CO=0:' + OLD, 'CO=0: GOSUB *KIN'), 5100: ('CO=0:' + OLD, 'CO=0: GOSUB *KIN'),
        6100: (OLD, ' GOSUB *KIN'), 7870: (' IF INP(&HE9)<>127 THEN [7870]', ' GOSUB *KIN: IF K9<>127 THEN [7870]'),
        8432: (P % 60, "'"), 8440: (OLD, ' GOSUB *KIN'), 9150: ('K1=INP(&HE1):K9=INP(&HE9)', ' GOSUB *KIN'), 9490: ('U0=U0C:K9=INP(&HE9)', 'U0=U0C: GOSUB *KIN'),
        9640: (OLD, ' GOSUB *KIN'), 9740: (OLD, ' GOSUB *KIN'), 32230: (P % 80, "'")},
 'GDO.end': {3930: (P % 60, "'"), 3940: (OLD, ' GOSUB *KIN'), 7870: (' IF INP(&HE9)<>127 THEN [7870]', ' GOSUB *KIN: IF K9<>127 THEN [7870]'),
        8432: (P % 60, "'"), 8440: (OLD, ' GOSUB *KIN'), 9150: ('K1=INP(&HE1):K9=INP(&HE9)', ' GOSUB *KIN'), 9490: ('K9=INP(&HE9)', ' GOSUB *KIN'),
        9640: (OLD, ' GOSUB *KIN'), 9740: (OLD, ' GOSUB *KIN'), 30180: (' IF INP(&HE9)<>191 THEN [30180]', ' GOSUB *KIN: IF K9<>191 THEN [30180]')}}
def sub(b, a, c): assert b.count(a) == 1, (a, b.count(a)); return b.replace(a, c)
def apply(A):
    for f, ed in EDIT.items():
        size = ORIGINAL[f]; L = {n: b for n, b in nbas.load(A.read(f))}
        assert not any(re.search(rb'(?<![A-Z\x01-\x09*])K\x01[DFLMOPQT](?![A-Z])', b) for b in L.values()), 'variable name taken'
        for n, (old, new) in ed.items():
            assert L[n].lstrip(b'\x01') == tok(old).lstrip(b'\x01'), (f, n, L[n].hex(' '), tok(old).hex(' ')); L[n] = b'\x01' + tok(new).lstrip(b'\x01')
        t = lambda s: tok(s)[:-1]
        if f == 'CO':
            assert L[20024].startswith(b'\x01' + t('IF INP(&HE9)<>191 THEN [20024]')); L[20024] = b'\x01' + tok('GOSUB *KIN: IF K9<>191 THEN [20024]')
            L[20022] = L[20022][:-1] + t(': GOSUB *KIN') + b'\0'          # a key still held from before does not count
            assert 1165 not in L; L[1165] = b'\x01' + tok('GOSUB *KCL'); new = {**KCL, **KIN}
        else: new = KIN
        if f == 'GDO.sy2':
            L[6050] = sub(L[6050], t('FOR T=0 TO 120*PC:NEXT'), t('KD=KM: GOSUB *KWA'))           # cursor flash: 0.05 s, ends at a key press
            L[32242] = sub(L[32242], t(OLD), t(' GOSUB *KIN')); L[32264] = sub(L[32264], t('K0+K1=510'), t('KO+KP=510'))
        assert not set(new) & set(L) and max(n for n in L if n < min(new)) in (8290, 8380) or f != 'CO', f
        prev = max(n for n in L if n < min(new)); assert L[prev].strip(b'\x01') == b'\xc6\0' , (f, prev, L[prev].hex(' '))
        L.update({n: b'\x01' + tok(s).lstrip(b'\x01') for n, s in new.items()})
        if f == 'CO':                                            # make room: empty the lines that are only a comment (never run)
            for n, b in L.items():
                if b.lstrip(b'\x01')[:1] in (b'\0', b"'"): L[n] = b'\x01' + tok("'") if n not in new else b
        out = nbas.save([[n, L[n]] for n in sorted(L)]); assert len(out) <= size, (f, len(out), size); A.write(f, out)
        print(f'  keys: {f} {len(out)} of {size} bytes')
