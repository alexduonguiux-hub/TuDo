#!/usr/bin/env python3
"""V5 (IT8g) — nội suy mượt khi kéo trục: hình ở mức giữa hai master không được có mực nằm ngoài cả hai đầu, cũng không
được hở chỗ cả hai đầu đều có mực (gờ, lõm, nét trượt khi điểm ghép nhầm). Đo raster 0.25 px/u, bỏ vệt mảnh ≤ 4 px (V5b); > 8 px = lỗi.

    python3 tools/qa_interp.py fonts/variable/ZenDS[slnt,wght].ttf
"""
import os, sys
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qa_vf_raster import raster
from fontTools.pens.transformPen import TransformPen
import math
Y0U = (276 - (65 + 276) / 2) * 2.5


class Sheared:
    """glyph set nghiêng thêm k (x += k·(y − Y0U)) — đưa hai đầu trục slnt về cùng độ nghiêng với mức giữa"""
    def __init__(self, gs, k): self.gs, self.k = gs, k
    def __getitem__(self, g):
        gs, k = self.gs, self.k
        class _G:
            def draw(_, pen): gs[g].draw(TransformPen(pen, (1, 0, k, 1, -k * Y0U, 0)))
        return _G()

fn = sys.argv[1]; F = TTFont(fn)
axes = {a.axisTag: a for a in F['fvar'].axes}
SL = [0, -10] if 'slnt' in axes else [None]
W = [400, 500, 600, 700]
cache = {}
def inst(w, s):
    k = (w, s)
    if k not in cache:
        loc = {'wght': w}
        if s is not None: loc['slnt'] = s
        f = instantiateVariableFont(TTFont(fn), loc); cache[k] = (f.getGlyphSet(), f['glyf'])
    return cache[k]
tests = [((w0, s), (w1, s), ((w0 + w1) // 2, s)) for s in SL for w0, w1 in zip(W, W[1:])]
if 'slnt' in axes: tests += [((w, 0), (w, -10), (w, -5)) for w in W]
er = lambda x: x[1:-1, 1:-1] & x[:-2, 1:-1] & x[2:, 1:-1] & x[1:-1, :-2] & x[1:-1, 2:]
bad = {}
order = F.getGlyphOrder()
for A, B, M in tests:
    ga, gl = inst(*A); gb, _ = inst(*B); gm, _ = inst(*M)
    if A[1] != B[1]:                                  # trục slnt: hai đầu nghiêng về mức giữa (±5°)
        h = math.tan(math.radians(5)); ga, gb = Sheared(ga, h), Sheared(gb, -h)
    for g in order:
        if gl[g].numberOfContours <= 0: continue
        if A[1] != B[1] and g in ('.notdef', 'uniE000', 'uniE001'): continue   # IT4: logo, .notdef giữ đứng
        a, b, m = raster(ga, g), raster(gb, g), raster(gm, g)
        # V5b: bóc 2 lớp — bỏ vệt ≤ 4 px (khe hẹp giữa hai nét dời chỗ khi chữ rộng ra: Ⅷ, phân số, ⑺, ↕ không méo thật)
        e = int(er(er(m & ~(a | b))).sum() + er(er((a & b) & ~m)).sum())
        if e > 8:
            k = f'{g}@{M[0]}' + ('' if M[1] is None else f'/{M[1]}')
            bad[g] = max(bad.get(g, (0, '')), (e, k))
items = sorted(bad.items(), key=lambda kv: -kv[1][0])
print(os.path.basename(fn), f'V5 nội suy: {len(items)} glyph lỗi', [v[1] + f' {v[0]}' for _, v in items[:40]])
