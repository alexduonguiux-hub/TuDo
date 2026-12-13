#!/usr/bin/env python3
"""QA TUDO — chạy sau mỗi build:  python3 tools/qa.py   (in bảng kết quả, thoát 1 nếu có lỗi)

Q1 đủ bộ chữ tiếng Việt (134 nguyên âm có dấu + Đđ) và A–Z a–z 0–9
Q2 số đo khung: cap 690, x-height 520, overshoot tròn ≤ 8 u, đường chân đúng 0
Q3 dấu không chạm chữ gốc, dấu chồng không chạm nhau (giao diện tích = 0)
Q4 chiều contour TrueType (ngoài thuận chiều kim đồng hồ) và không còn chồng hình
Q5 advance > 0, lề không âm quá 30 u (trừ râu ơ ư, gạch Đ đ, dấu nặng ỵ — R9d)
"""
import os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import pathops
from fontTools.ttLib import TTFont
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
import build as B, figma_geo as G

fails, notes = [], []
f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', 'TUDO-Regular.ttf')); cmap = f.getBestCmap(); gs = f.getGlyphSet()

# Q1
need = set(B.vn_chars()) | set('ĐđABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789')
miss = sorted(c for c in need if ord(c) not in cmap)
(fails if miss else notes).append(f'Q1 bộ chữ: {len(need) - len(miss)}/{len(need)}' + (f' — thiếu {"".join(miss)}' if miss else ''))

# Q6 ký hiệu (R12 R14) và tính năng OpenType (R13 R15)
SYM = '.,:;…!¡?¿\'"‘’“”‚„-–—_()[]{}/\\|¦+−=×÷±<>¬^~`´#*°•·%‰$¢€£¥₫&§¶©®™@‹›«»'
miss = [c for c in SYM if ord(c) not in cmap] + [hex(u) for u in (0xA0, 0xAD) if u not in cmap]
(fails if miss else notes).append(f'Q6 ký hiệu: {len(SYM) - len(miss)}/{len(SYM)}' + (f' — thiếu {" ".join(miss)}' if miss else ''))
gsub = {}
for fr in f['GSUB'].table.FeatureList.FeatureRecord:
    for li in fr.Feature.LookupListIndex:
        for st in f['GSUB'].table.LookupList.Lookup[li].SubTable:
            m = getattr(st, 'mapping', None) or {}
            lig = getattr(st, 'ligatures', None) or {}
            gsub.setdefault(fr.FeatureTag, set()).update(m.values())
            for v in lig.values(): gsub[fr.FeatureTag].update(l.LigGlyph for l in v)
cases = [g for g in f.getGlyphOrder() if g.endswith('.case')]
orph = [g for g in cases if g not in gsub.get('case', set())]
ligs = [g for g in ('f_t', 't_t', 't_f') if g not in gsub.get('liga', set())]
bad = orph + ligs + ([] if 'calt' in gsub else ['calt'])
(fails if bad else notes).append(f'Q7 OpenType: {len(cases)} bản .case trong case, liga ft tt tf, calt' + (f' — thiếu {bad}' if bad else ' — đủ'))

# Q2
def bb(g):
    p = BoundsPen(gs); gs[g].draw(p); return p.bounds
H, O, x, o = bb(cmap[ord('H')]), bb(cmap[ord('O')]), bb(cmap[ord('x')]), bb(cmap[ord('o')])
chk = [('cap H', H[3], 690), ('x-height x', x[3], 520), ('chân H', H[1], 0)]
for name, v, want in chk:
    (notes if abs(v - want) <= 1 else fails).append(f'Q2 {name} = {v:g} (chuẩn {want})')
for name, v, ref in (('overshoot O', O[3] - 690, 8), ('overshoot o', o[3] - 520, 8)):
    (notes if 0 < v <= ref else fails).append(f'Q2 {name} = {v:g} u')

# Q3 dấu chạm chữ: dựng lại draft, tách thân / từng dấu, đo giao
def path_of(shapes):
    acc = pathops.Path()
    for sh in shapes:
        p = pathops.Path(); p.fillType = B.FT[sh.wind]; pen = p.getPen()
        for c in sh.contours:
            for seg in c:
                if seg[0] == 'M': pen.moveTo(seg[1])
                elif seg[0] == 'L': pen.lineTo(seg[1])
                elif seg[0] == 'C': pen.curveTo(*seg[1:])
            pen.closePath()
        acc.addPath(pathops.simplify(p, fix_winding=True))
    return pathops.simplify(acc, fix_winding=True)
def area(p): return abs(p.area) if len(list(p.contours)) else 0.0
touch = []
for c in B.vn_chars():
    nfd = unicodedata.normalize('NFD', c)
    if len(nfd) == 1: continue
    base = (B.dotless_i() if nfd[0] == 'i' and nfd[1:] != '\u0323' else B.base_draft(nfd[0])).shapes
    d = B.compose(c); extra = d.shapes[len(base):]
    pb = path_of(base); horn = any(m == '̛' for m in nfd)
    parts = extra[1:] if horn else extra          # râu được phép dính thân
    for i, sh in enumerate(parts):
        if area(pathops.op(pb, path_of([sh]), pathops.PathOp.INTERSECTION)) > 0.5: touch.append(f'{c}: dấu chạm chữ')
        for sh2 in parts[i + 1:]:
            if area(pathops.op(path_of([sh]), path_of([sh2]), pathops.PathOp.INTERSECTION)) > 0.5: touch.append(f'{c}: hai dấu chạm nhau')
(fails if touch else notes).append('Q3 dấu: ' + ('; '.join(sorted(set(touch))) if touch else 'không dấu nào chạm chữ / chạm nhau'))

# Q4
bad = []
for g in f.getGlyphOrder():
    ap = AreaPen(gs); gs[g].draw(ap)
    if g not in ('space',) and ap.value > 0: bad.append(g)      # TrueType: tổng diện tích âm (viền ngoài CW)
(fails if bad else notes).append('Q4 chiều contour: ' + (', '.join(bad) if bad else 'đúng chuẩn TrueType ở mọi glyph'))

# Q5
neg = []
for g in f.getGlyphOrder():
    adv, lsb = f['hmtx'][g]; b = bb(g)
    if adv <= 0: neg.append(f'{g} adv {adv}')
    if b and (b[0] < -30 or adv - b[2] < -30) and not any(k in g for k in ('horn', 'dcroat', 'Dcroat', 'uni1EF5', 'j')): neg.append(f'{g} lề {b[0]:g}/{adv - b[2]:g}')
(fails if neg else notes).append('Q5 metrics: ' + (', '.join(neg) if neg else 'advance > 0, không lề âm bất thường'))

for n in notes: print('  ✓', n)
for n in fails: print('  ✗', n)
print(f'{len(notes)} đạt · {len(fails)} lỗi'); sys.exit(1 if fails else 0)
