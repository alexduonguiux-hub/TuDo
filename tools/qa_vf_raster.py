"""raster glyph dùng chung cho qa_vf.py / qa_interp.py"""
import numpy as np
from fontTools.pens.recordingPen import RecordingPen
from PIL import Image, ImageDraw


def polys(gs, g, S=0.25, steps=12):
    rp = RecordingPen(); gs[g].draw(rp); out = []; cur = []; last = None
    for op, a in rp.value:
        if op == 'moveTo': cur = [a[0]]; last = a[0]
        elif op == 'lineTo': cur.append(a[0]); last = a[0]
        elif op in ('qCurveTo', 'curveTo'):
            pts = [last] + list(a)
            if op == 'qCurveTo':                                     # TrueType: chuỗi bậc hai, điểm ngầm ở giữa
                ctrl = list(a[:-1]); end = a[-1]; p0 = last
                for i, c in enumerate(ctrl):
                    e = end if i == len(ctrl) - 1 else ((c[0] + ctrl[i + 1][0]) / 2, (c[1] + ctrl[i + 1][1]) / 2)
                    for k in range(1, steps + 1):
                        t = k / steps; m = 1 - t
                        cur.append((m * m * p0[0] + 2 * m * t * c[0] + t * t * e[0], m * m * p0[1] + 2 * m * t * c[1] + t * t * e[1]))
                    p0 = e
            else:
                p0, c1, c2, e = pts
                for k in range(1, steps + 1):
                    t = k / steps; m = 1 - t
                    cur.append(tuple(m**3 * p0[j] + 3 * m * m * t * c1[j] + 3 * m * t * t * c2[j] + t**3 * e[j] for j in (0, 1)))
            last = a[-1]
        elif op in ('closePath', 'endPath'):
            if len(cur) > 2: out.append([(x * S + 60, (900 - y) * S) for x, y in cur])
            cur = []
    return out


def raster(gs, g, rule="nonzero"):
    W, H = 700, 330
    ps = polys(gs, g)
    if rule == 'evenodd':
        acc = np.zeros((H, W), bool)
        for p in ps:
            im = Image.new('1', (W, H), 0); ImageDraw.Draw(im).polygon(p, fill=1); acc ^= np.array(im)
        return acc
    wind = np.zeros((H, W), int)                                      # nonzero: cộng dấu theo chiều contour
    for p in ps:
        a = sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))
        im = Image.new('1', (W, H), 0); ImageDraw.Draw(im).polygon(p, fill=1)
        wind += np.array(im).astype(int) * (1 if a > 0 else -1)
    return wind != 0
