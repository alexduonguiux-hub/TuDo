"""QA cho phép dựng R21 (construct.py): so từng weight với Bold 700 về
  topo (số mảng mực, số lòng kín), phần mực mảnh (opening), khe hẹp mới (closing).
Dùng: python3 qa_construct.py [chars] — in các glyph lệch."""
import sys, numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
import construct as C

S = 2                                         # điểm ảnh / px Figma
TAB = {**C.GLYPHS, **C.CAPS, **C.DIGS}


def raster(p):
    b = p.bounds; W = int((b[2] - b[0] + 20) * S); H = int((b[3] - b[1] + 20) * S)
    m = np.zeros((H, W), bool)
    for c in p.contours:
        pts = []
        for op, ps in c.segments:
            if op == 'curveTo':
                p0 = pts[-1]; (x1, y1), (x2, y2), (x3, y3) = ps
                for i in range(1, 13):
                    t = i / 12; u = 1 - t
                    pts.append((u**3 * p0[0] + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3 * p0[1] + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3))
            elif ps: pts.extend(ps)
        if len(pts) < 3: continue
        im = Image.new('1', (W, H)); ImageDraw.Draw(im).polygon([((x - b[0] + 10) * S, (y - b[1] + 10) * S) for x, y in pts], fill=1)
        m ^= np.array(im)
    return m


def disc(r):
    r = int(round(r * S)); y, x = np.ogrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r


def stats(ch, w):
    P = C.P(w); m = raster(TAB[ch](P))
    ink = nd.label(m)[1]
    bg, nb = nd.label(~m); holes = nb - 1
    r = 0.42 * P.E                              # nét mảnh nhất hợp lệ: thanh e (E) → bán kính 0.42 E
    thin = m & ~nd.binary_opening(m, disc(r))
    gap = nd.binary_closing(np.pad(m, 40), disc(r))[40:-40, 40:-40] & ~m
    return ink, holes, thin.sum() / S / S, gap.sum() / S / S


if __name__ == '__main__':
    chars = sys.argv[1] if len(sys.argv) > 1 else ''.join(TAB)
    bad = 0
    for ch in chars:
        ref = stats(ch, 700); row = []
        for w in (300, 400, 500, 600):
            s = stats(ch, w); flags = []
            if s[0] != ref[0]: flags.append(f'mảng {ref[0]}→{s[0]}')
            if s[1] != ref[1]: flags.append(f'lòng {ref[1]}→{s[1]}')
            if s[2] > ref[2] * 1.6 + 25: flags.append(f'mảnh {ref[2]:.0f}→{s[2]:.0f}')
            if s[3] > ref[3] * 1.6 + 25: flags.append(f'khe {ref[3]:.0f}→{s[3]:.0f}')
            if flags: row.append(f'{w}: ' + ', '.join(flags))
        if row: bad += 1; print(ch, ' | '.join(row))
    print('lỗi', bad, '/', len(chars))
