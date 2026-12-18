#!/usr/bin/env python3
"""QA weight (R19): mọi bản tĩnh Thin → Bold.
  W1 tự cắt / chồng: diện tích viền thô = diện tích sau gộp (pathops), lệch ≤ 2 u²
  W2 chiều contour: tổng diện tích âm (TrueType)
  W3 diện tích mực tăng đơn điệu Thin < … < Bold ở mọi glyph
  W4 chiều cao: H 690, x 520, chân 0 ở mọi weight
  W5 nét thân đo ở H, n, I khớp bảng avar (±4 u)
"""
import os, sys
import pathops
from fontTools.ttLib import TTFont
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = ['Regular', 'Medium', 'SemiBold', 'Bold']
STEM = dict(zip(NAMES, (87, 105, 122, 140)))
fails, notes = [], []
area = {}
IT = os.environ.get('ITALIC') == '1'                       # IT: QA bản Italic (Italic, MediumItalic …)
FN = lambda nm: ('Italic' if nm == 'Regular' else nm + 'Italic') if IT else nm
for nm in NAMES:
    f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', f'{os.environ.get("ZEN", "ZenDSDisplay")}-{FN(nm)}.ttf')); gs = f.getGlyphSet(); cm = f.getBestCmap()
    bad1, bad2 = [], []
    for g in f.getGlyphOrder():
        p = pathops.Path(); gs[g].draw(p.getPen())
        ap = AreaPen(gs); gs[g].draw(ap); a = ap.value
        area.setdefault(g, []).append(-a)
        if a > 1e-6: bad2.append(g)
        try: s = pathops.simplify(p, fix_winding=True)
        except Exception: bad1.append(g); continue
        if abs(abs(s.area) - abs(a)) > 2: bad1.append(g)
    (fails if bad1 else notes).append(f'W1 {nm}: ' + (f'{len(bad1)} glyph tự cắt / chồng: ' + ' '.join(bad1[:40]) if bad1 else 'không tự cắt'))
    (fails if bad2 else notes).append(f'W2 {nm}: ' + (' '.join(bad2[:20]) if bad2 else 'chiều contour đúng'))
    def bb(c): b = BoundsPen(gs); gs[cm[ord(c)]].draw(b); return b.bounds
    h, x = bb('H'), bb('x')
    XH = 690 if os.environ.get('ZEN') == 'ZenDSDisplay' else 520    # DS21: Display chỉ hoa — x = chữ hoa
    ok = abs(h[3] - 690) <= 1 and abs(x[3] - XH) <= 1 and abs(h[1]) <= 1
    (notes if ok else fails).append(f'W4 {nm}: H {h[3]:g} x {x[3]:g} chân {h[1]:g}')
    # nét thân: lát cắt ngang giữa H
    hp = pathops.Path(); gs[cm[ord('H')]].draw(hp.getPen())
    sl = pathops.Path(); pen = sl.getPen(); pen.moveTo((-50, 200)); pen.lineTo((2000, 200)); pen.lineTo((2000, 202)); pen.lineTo((-50, 202)); pen.closePath()
    inter = pathops.op(hp, sl, pathops.PathOp.INTERSECTION)
    stem = abs(inter.area) / 2 / 2
    (notes if abs(stem - STEM[nm]) <= 4 else fails).append(f'W5 {nm}: thân H {stem:.0f} (đích {STEM[nm]})')
mono = [g for g, a in area.items() if any(a[i] > a[i + 1] + 1 for i in range(len(a) - 1))]
(fails if mono else notes).append('W3 diện tích mực tăng đơn điệu: ' + (' '.join(mono[:40]) if mono else 'đúng ở mọi glyph'))
for n in notes: print('  ✓', n)
for n in fails: print('  ✗', n)
print(f'{len(notes)} đạt · {len(fails)} lỗi')
