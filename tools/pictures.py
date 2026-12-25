"""Full-screen pictures of disks B and C -> work/pictures/*.png (needs Pillow and numpy; run extract.py first).
Uncompressed: one file per colour plane (.B1 .R1 .G1 .E1 = blue, red, green, intensity), 80 bytes a line, 400 or 200 lines.
All but OPN start with a 4-byte BLOAD header (offset, length). Colours in .COL: hex GRB, but only 14 or so entries: which
palette numbers they fill is not worked out, so colours here are approximate."""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game
os.makedirs(os.path.join(game.WORK, 'pictures'), exist_ok=True)
for d, names in (('B', ('OPN', 'HRW', 'MZW', 'CPCL', 'HRC000')), ('C', ('OPN', 'HRW', 'MZW', 'CPCL', 'HRC001'))):
    for n in names:
        rd = lambda x: open(os.path.join(game.WORK, d, x), 'rb').read()
        planes = []
        for c in 'BRGE':
            b = rd(f'{n}.{c}1'); size = 32000 if len(b) > 16200 else 16000
            if b[:4] == bytes([0, 0]) + size.to_bytes(2, 'little'): b = b[4:]
            planes.append(np.unpackbits(np.frombuffer(b[:size].ljust(size, b'\0'), np.uint8).reshape(-1, 80), axis=1))
        idx = planes[0] + 2 * planes[1] + 4 * planes[2] + 8 * planes[3]
        v = [int(x, 16) for x in rd((n if n[:3] != 'HRC' else 'OPN') + '.COL').split(b'\x1a')[0].split()]
        pal = [((w >> 4 & 15) * 17, (w >> 8 & 15) * 17, (w & 15) * 17) for w in (v + [0] * 16)[:16]]
        Image.fromarray(np.array(pal, np.uint8)[idx]).save(os.path.join(game.WORK, 'pictures', f'{d}_{n}.png'))
print('done')
