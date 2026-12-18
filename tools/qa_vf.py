#!/usr/bin/env python3
"""QA bản variable (V1–V3) — lỗi "đổi weight thì vỡ glyph" mà qa.py (chỉ đo font tĩnh) không bắt được.

V1 bản variable không có glyph nào phải dùng hình Bold thay (out/build_{PS}.json → variable_fallback rỗng)
V2 ở 400 / 500 / 600 / 700 và các mức giữa, mọi glyph tô nonzero = tô evenodd (chiều contour đúng, lòng không bị tô kín)
V3 ở 400 / 500 / 600 / 700, raster từng glyph bản variable = raster bản tĩnh cùng weight (lệch dày hơn 1 px ≤ 20 điểm)

    ZEN=ZenDSDisplay python3 tools/qa_vf.py [Italic]
    VF2=1 python3 tools/qa_vf.py [Italic|Half]   IT8: file gộp {PS}[slnt,wght] ở slnt 0 / −10 (Half: −5, chỉ V2)
"""
import json, os, sys
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import RecordingPen
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PS = os.environ.get('ZEN', 'ZenDS'); IT = len(sys.argv) > 1
vx = '-Italic' if IT else ''
VF2 = os.environ.get('VF2'); HALF = IT and sys.argv[1] == 'Half'
fails, notes = [], []

js = json.load(open(os.path.join(ROOT, 'out', f'build_{PS}{"VF2" if VF2 else "Italic" if IT else ""}.json')))
fb = js.get('fallback' if VF2 else 'variable_fallback', [])
(fails if fb else notes).append(f'V1 variable dùng hình Bold thay: {fb[:12] if fb else "không"}')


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


def raster(gs, g, rule):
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


vf = os.path.join(ROOT, 'fonts', 'variable', f'{PS}[slnt,wght].ttf' if VF2 else f'{PS}{vx}[wght].ttf')
names = {400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold'}
for w in (400, 450, 500, 550, 600, 650, 700):
    loc = {'wght': w}
    if VF2: loc['slnt'] = -5 if HALF else (-10 if IT else 0)
    inst = instantiateVariableFont(TTFont(vf), loc); gv = inst.getGlyphSet()
    bad2 = []
    G = inst['glyf']
    for g in inst.getGlyphOrder():
        if G[g].numberOfContours > 0 and G[g].flags[0] & 0x40: continue   # R21z: chữ ghép chồng contour có chủ ý (cờ OVERLAP)
        a, b = raster(gv, g, 'nonzero'), raster(gv, g, 'evenodd')
        if (a ^ b).sum() > 20: bad2.append(g)
    (fails if bad2 else notes).append(f'V2 {w}: lòng bị tô kín {bad2[:12] if bad2 else "không"}')
    if w in names and not HALF:
        st = names[w] if not IT else ({'Regular': 'Italic'}.get(names[w], names[w] + 'Italic'))
        s = TTFont(os.path.join(ROOT, 'fonts', 'ttf', f'{PS}-{st}.ttf')); gs = s.getGlyphSet(); bad3 = []
        for g in s.getGlyphOrder():
            if g not in gv: continue
            x = raster(gv, g, 'nonzero') ^ raster(gs, g, 'nonzero')
            x = x[1:-1, 1:-1] & x[:-2, 1:-1] & x[2:, 1:-1] & x[1:-1, :-2] & x[1:-1, 2:]   # bỏ viền 1 px (làm tròn toạ độ)
            if x.sum() > 20: bad3.append(g)
        (fails if bad3 else notes).append(f'V3 {w}: variable ≠ tĩnh {bad3[:12] if bad3 else "không"}')
if VF2 and not IT:
    # V4 (IT8e): điểm tương ứng giữa master thẳng và nghiêng — điểm nghiêng phải ≈ điểm thẳng nghiêng thuần 10° (IT1);
    # lệch > 25 u = ghép nhầm điểm, mức nghiêng giữa (−5) sẽ méo dù hai đầu đúng
    import math
    T = math.tan(math.radians(10)); Y0U = (276 - (65 + 276) / 2) * 2.5; dev = {}
    for w in (400, 700):
        a = instantiateVariableFont(TTFont(vf), {'wght': w, 'slnt': 0})['glyf']
        b = instantiateVariableFont(TTFont(vf), {'wght': w, 'slnt': -10})['glyf']
        for g in a.keys():
            if a[g].numberOfContours <= 0: continue
            ca = a[g].getCoordinates(a)[0]; cb = b[g].getCoordinates(b)[0]
            d = max(math.hypot(xb - xa - T * (ya - Y0U), yb - ya) for (xa, ya), (xb, yb) in zip(ca, cb))
            if d > 25: dev[g] = max(dev.get(g, 0), round(d))
    bad = sorted(dev, key=lambda g: -dev[g])
    notes.append(f'V4 (tham khảo; quyết định là V5 qa_interp.py) điểm lệch nghiêng thuần > 25 u: {len(bad)} lỗi {[(g, dev[g]) for g in bad[:12]] if bad else ""}')
for n in notes: print('  ✓', n)
for f_ in fails: print('  ✗', f_)
print(f'{len(notes)} đạt · {len(fails)} lỗi')
