#!/usr/bin/env python3
"""QA TUDO — chạy sau mỗi build:  python3 tools/qa.py   (in bảng kết quả, thoát 1 nếu có lỗi)

Q1 đủ bộ chữ tiếng Việt (134 nguyên âm có dấu + Đđ) và A–Z a–z 0–9
Q2 số đo khung: cap 690, x-height 520, overshoot tròn ≤ 8 u, đường chân đúng 0
Q3 dấu không chạm chữ gốc, dấu chồng không chạm nhau (giao diện tích = 0)
Q4 chiều contour TrueType (ngoài thuận chiều kim đồng hồ) và không còn chồng hình
Q5 advance > 0, lề không âm quá 30 u (trừ râu ơ ư, gạch Đ đ, dấu nặng ỵ — R9d; đuôi j ȷ ј; gạch Ø ø — R17); dấu tổ hợp rộng đúng 0
Q8 kerning (R16): cặp kinh điển có kern; chữ có dấu đứng sau T Y V W P F L A " ‘ “ ( [ / không chạm (≥ 36 / 60 u)
"""
import os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import pathops
from fontTools.ttLib import TTFont
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.boundsPen import BoundsPen
import build as B, figma_geo as G

fails, notes = [], []
STYLE = sys.argv[1] if len(sys.argv) > 1 else 'Bold'
f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', f'{os.environ.get("ZEN", "ZenDSDisplay")}-{STYLE}.ttf')); cmap = f.getBestCmap(); gs = f.getGlyphSet()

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
            gsub.setdefault(fr.FeatureTag, set()).update(g for v in m.values() for g in ([v] if isinstance(v, str) else v))
            for v in lig.values(): gsub[fr.FeatureTag].update(l.LigGlyph for l in v)
cases = [g for g in f.getGlyphOrder() if g.endswith('.case')]
orph = [g for g in cases if g not in gsub.get('case', set())]
CAPS_ONLY = os.environ.get('ZEN') == 'ZenDSDisplay'     # DS21: Display chỉ chữ hoa — không có ft tt tf
ligs = [] if CAPS_ONLY else [g for g in ('f_t', 't_t', 't_f') if g not in gsub.get('liga', set())] + [g for g in ('T_T',) if g not in gsub.get('dlig', set())]
ligs += [g for g in ('T_T',) if g in gsub.get('liga', set())]
bad = orph + ligs + ([] if 'calt' in gsub else ['calt'])
(fails if bad else notes).append(f'Q7 OpenType: {len(cases)} bản .case trong case, liga ft tt tf, dlig TT, calt' + (f' — thiếu {bad}' if bad else ' — đủ'))

# Q8 kerning
import kern as KR
def kern_value(L, R):
    for lk in f['GPOS'].table.LookupList.Lookup:
        for st in lk.SubTable:
            if lk.LookupType == 9: st = st.ExtSubTable          # GPOS lớn → extension
            if st.Format == 1 and L in st.Coverage.glyphs:
                for pv in st.PairSet[st.Coverage.glyphs.index(L)].PairValueRecord:
                    if pv.SecondGlyph == R: return pv.Value1.XAdvance or 0
            elif st.Format == 2 and L in st.Coverage.glyphs:
                c1 = st.ClassDef1.classDefs.get(L, 0); c2 = st.ClassDef2.classDefs.get(R, 0)
                v = st.Class1Record[c1].Class2Record[c2].Value1
                if v and v.XAdvance: return v.XAdvance
    return 0
def gpath(g):
    p = pathops.Path(); gs[g].draw(p.getPen()); return p
classic = ['AV', 'VA', 'To', 'TA', 'LT', 'LY', 'Yo', 'PA', 'P.', 'T.', 'r.', 'y.', 'Ty', 'WA']
if CAPS_ONLY: classic = [p for p in classic if not any(ch.islower() for ch in p)]   # DS21: thường = hoa (alias cmap)
nok = [p for p in classic if kern_value(cmap[ord(p[0])], cmap[ord(p[1])]) >= 0]
info = {}
def inf(c):
    if c not in info:
        g = cmap[ord(c)]; info[c] = dict(g=g, pr=KR.profile(gpath(g)), adv=f['hmtx'][g][0])
        acc = len(unicodedata.normalize('NFD', c)) > 1 and c not in 'Đđ'
        info[c]['mark'] = (540 if c.islower() else 700) if acc else 10 ** 6
    return info[c]
hit, n = [], 0
for L in 'TYVWPFLA"‘“([/':
    for R in B.vn_chars():
        if len(unicodedata.normalize('NFD', R)) < 2: continue
        if CAPS_ONLY and R.islower(): continue                  # DS21: à → glyph À, đã đo qua À
        k = kern_value(cmap[ord(L)], cmap[ord(R)])
        if not k: continue
        n += 1; lim = KR.need(inf(L), inf(R), 0, KR.TIP_GAP if KR.tip_pair(L, KR.base_of(R)) else None)   # R16h
        if lim is not None and k < lim - 1: hit.append(f'{L}{R} {k}<{lim:.0f}')
(fails if (nok or hit) else notes).append(f'Q8 kerning: {len(classic) - len(nok)}/{len(classic)} cặp kinh điển, {n} cặp có dấu không chạm'
                                         + (f' — {nok} {hit[:8]}' if (nok or hit) else ''))

# Q2
def bb(g):
    p = BoundsPen(gs); gs[g].draw(p); return p.bounds
H, O, x, o = bb(cmap[ord('H')]), bb(cmap[ord('O')]), bb(cmap[ord('x')]), bb(cmap[ord('o')])
chk = [('cap H', H[3], 690), ('chân H', H[1], 0)] + ([] if CAPS_ONLY else [('x-height x', x[3], 520)])
for name, v, want in chk:
    (notes if abs(v - want) <= 1 else fails).append(f'Q2 {name} = {v:g} (chuẩn {want})')
for name, v, ref in (('overshoot O', O[3] - 690, 8),) + (() if CAPS_ONLY else (('overshoot o', o[3] - 520, 8),)):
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
# IT6: bản nghiêng đo lề theo trục nghiêng (post.italicAngle): bỏ nghiêng quanh giữa vùng x-height (IT2) rồi mới đo
_ia = f['post'].italicAngle
if _ia:
    import math
    from fontTools.pens.transformPen import TransformPen
    _t = math.tan(math.radians(-_ia)); _y0 = (276 - (65 + 276) / 2) * 2.5
    def bb5(g):
        p = BoundsPen(gs); gs[g].draw(TransformPen(p, (1, 0, -_t, 1, _t * _y0, 0))); return p.bounds
else: bb5 = bb
LIM5 = -30.5 if _ia else -30          # IT6: toạ độ nguyên sau nghiêng lệch ≤ 0.5 u khi đo trên trục nghiêng
rev = {v: chr(k) for k, v in cmap.items()}
MARKS = {g for g, c in rev.items() if unicodedata.category(c) == 'Mn'}          # R17: dấu tổ hợp rộng 0
for g in f.getGlyphOrder():
    adv, lsb = f['hmtx'][g]; b = bb5(g)
    if g in MARKS:
        if adv != 0: neg.append(f'{g} dấu tổ hợp adv {adv} ≠ 0')
        continue
    if adv <= 0: neg.append(f'{g} adv {adv}')
    if b and (b[0] < LIM5 or adv - b[2] < LIM5) and not any(k in g for k in ('horn', 'dcroat', 'Dcroat', 'uni1EF5', 'j', 'uni0237', 'uni0458', 'fraction', 'slash')): neg.append(f'{g} lề {b[0]:g}/{adv - b[2]:g}')
(fails if neg else notes).append('Q5 metrics: ' + (', '.join(neg) if neg else 'advance > 0, không lề âm bất thường'))

# Q13 (R17g): chữ ghép chân chéo (Æ): mép trái mực đi thẳng theo chân — không khối nào thò ra ngoài chân
bad13 = []
for c in 'Æ':
    if ord(c) not in cmap: continue
    pth = gpath(cmap[ord(c)]); bx = pth.bounds
    def left(y):
        xs = [x for x in range(int(bx[0]) - 2, int(bx[2]) + 2, 2) if pth.contains((x, y))]
        return xs[0] if xs else None
    y0, y1 = 20, 670; l0, l1 = left(y0), left(y1)
    for y in range(y0, y1, 10):
        lx = left(y); ex = l0 + (l1 - l0) * (y - y0) / (y1 - y0)
        if lx is not None and lx < ex - 6: bad13.append(f'{c} y{y} lệch {ex - lx:.0f} u'); break
(fails if bad13 else notes).append('Q13 Æ: mép trái theo chân chéo' + (f' — {bad13}' if bad13 else ' — đúng'))

for n in notes: print('  ✓', n)
for n in fails: print('  ✗', n)
print(f'{len(notes)} đạt · {len(fails)} lỗi'); sys.exit(1 if fails else 0)
