"""English title picture: draws over OPN.B1/.R1/.G1/.E1 (4 colour planes, 640x400) of disks B and C. Used by build.py.
Logo, credits and the translation line are drawn here with Windows fonts (Impact, Tahoma); no original artwork is stored.
python -X utf8 tools/title.py  -> work/title_en.png (preview; colours from work/title_pal.npy)"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game
K, RED, DARK, YEL, WHT, PINK = 0, 10, 8, 14, 15, 13           # palette numbers
F = 'C:/Windows/Fonts/'
def planes(rd): return sum((np.unpackbits(np.frombuffer(rd(f'OPN.{c}1'), np.uint8).reshape(400, 80), axis=1) << i) for i, c in enumerate('BRGE'))
def grow(m, r=1):
    o = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1): o |= np.roll(np.roll(m, dy, 0), dx, 1)
    return o
def word(text, font, x, y, w, h, slant=0.0):
    """Mask of a word stretched into the box x, y, w, h; slant = pixels the top leans to the right."""
    f = ImageFont.truetype(F + font, 300); b = f.getbbox(text); im = Image.new('L', (b[2] - b[0], b[3] - b[1]))
    ImageDraw.Draw(im).text((-b[0], -b[1]), text, font=f, fill=255); im = im.resize((w, h), Image.LANCZOS)
    out = np.zeros((400, 640), bool); a = np.array(im) > 127
    for r in range(h): s = round(slant * (h - r) / h); out[y + r, x + s:x + s + w] = a[r]
    return out
def solid(p, face, depth, cx, cy, far):
    """Yellow face with a black edge, red sides running back to a smaller copy, white rim round everything."""
    ys, xs = np.nonzero(grow(face)); everything = grow(face); side = np.zeros_like(face); dark = side.copy()
    yy, xx = np.mgrid[0:400, 0:640]
    for t in range(depth, 0, -1):
        k = 1 - (1 - far) * t / depth
        sx, sy = np.rint((xx - cx) / k + cx).astype(int), np.rint((yy - t - cy) / k + cy).astype(int)
        ok = (sx >= 0) & (sx < 640) & (sy >= 0) & (sy < 400); m = np.zeros_like(face); m[ok] = face[sy[ok], sx[ok]]
        below = m & ~np.roll(m, -1, 0); lr = m & (~np.roll(m, 1, 1) | ~np.roll(m, -1, 1)) & ~below
        side |= m; dark = (dark & ~m) | (lr if t % 1 == 0 else False)
    everything |= side; rim = grow(everything) & ~everything
    p[rim] = WHT; p[everything] = K; p[side] = RED; p[dark & side] = DARK; p[grow(face)] = K; p[face] = YEL
def ray(p, area, x0, y0, x1, y1, col, wide):
    n = max(abs(x1 - x0), abs(y1 - y0)); steep = abs(y1 - y0) > abs(x1 - x0)
    for i in range(n + 1):
        x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
        for j in range(wide):
            a, b = (y, x + j) if steep else (y + j, x)
            if area[a, b]: p[a, b] = WHT if (i // 3 + j) % 2 else col
def line(p, text, x, y, size, col=WHT):
    im = Image.new('1', (640, 400)); d = ImageDraw.Draw(im); d.fontmode = '1'; d.text((x, y), text, font=ImageFont.truetype(F + 'tahoma.ttf', size), fill=1)
    m = np.array(im); assert not m[:, 638:].any(), text; p[grow(m)] = K; p[m] = col
def draw(p):
    p = p.copy(); old = p.copy()
    area = np.zeros((400, 640), bool); area[15:159, 23:226] = True
    # keep the rays outside the old logo: only pixels joined to the logo are cleared
    logo = np.zeros_like(area); logo[16:36, 36:99] = True; logo[36:94, 24:149] = True; logo[76:159, 59:226] = True
    area &= logo; p[area] = K
    ray(p, area, 0, 2, 236, 179, YEL, 2); ray(p, area, 0, 27, 320, 134, PINK, 2); ray(p, area, 154, 0, 260, 165, YEL, 2)
    plate = (slice(14, 32), slice(30, 143)); p[13:33, 29:144] = WHT; p[plate] = RED
    im = Image.new('1', (640, 400)); d = ImageDraw.Draw(im); d.fontmode = '1'; f = ImageFont.truetype(F + 'ariblk.ttf', 13); d.text((35, 13), 'SPACE PIRATE', font=f, fill=1); m = np.array(im); p[m] = WHT
    solid(p, word('CAPTAIN', 'impact.ttf', 27, 37, 128, 29, 4), 15, 120, 60, .93)
    solid(p, word('HARLOCK', 'impact.ttf', 50, 78, 172, 50, 6), 26, 135, 110, .86)
    # credits: take out the white Japanese letters (each pixel from its nearest neighbour of the same dither step), then write
    box = np.zeros_like(area); box[334:380, 354:618] = True; txt = box & (old == WHT); src = p.copy()
    off = sorted(((dy, dx) for dy in range(-12, 13) for dx in range(-12, 13) if (dy + dx) % 2 == 0 and (dy or dx)), key=lambda o: o[0] ** 2 + o[1] ** 2)
    for y, x in zip(*np.nonzero(txt)):
        near = [src[y + a, x + b] for a, b in off if 0 <= y + a < 400 and x + b < 640 and not txt[y + a, x + b]][:5]
        p[y, x] = np.bincount(near).argmax()
    line(p, '\u00a9 Leiji Matsumoto / TV Asahi / Toei Animation', 352, 335, 13)
    line(p, 'Planned and produced by Family Soft', 352, 353, 13)
    line(p, 'Translation by shadwolf-labs', 352, 371, 13)
    line(p, 'Press Space', 80, 350, 15, YEL)   # not in the original (user decision 2026-12-25); the third menu box covers it
    return p
def apply(D):
    for x in 'BC':
        d = D[x]; p = draw(planes(d.read))
        for i, c in enumerate('BRGE'):
            n = f'OPN.{c}1'; b = np.packbits((p >> i & 1).astype(np.uint8), axis=1).tobytes(); assert len(b) == len(d.read(n)) == 32000; d.write(n, b)
if __name__ == '__main__':
    p = draw(planes(lambda n: open(os.path.join(game.WORK, 'B', n), 'rb').read())); pal = np.load(os.path.join(game.WORK, 'title_pal.npy'))
    im = Image.fromarray(pal[p]); im.save(os.path.join(game.WORK, 'title_en.png')); im.resize((1920, 1200), 0).save(os.path.join(game.WORK, 'title_en_big.png'))
