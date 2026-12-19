#!/usr/bin/env python3
"""QA ss01 thụt dấu (TC14, designer 18/12: "không để dấu dính vào chữ khi thụt") — mọi font tĩnh của family.

S1 mỗi X.ss01 có đúng số contour như X (dấu không nhập vào thân, chấm nặng không nhập vào chân)
S2 khe nhỏ nhất giữa các khối (dấu ↔ thân, dấu ↔ dấu) của X.ss01 ≥ min(khe của X, 30 u) − 2 u
S3 (TC17) kerning không nhảy: với mọi chữ hoa / số L, cặp L X và X L khi bật ss01 không giãn hơn khi tắt quá 5 u

    ZEN=ZenDSRounded python3 tools/qa_ss01.py [Italic]
"""
import os, sys
import numpy as np
from fontTools.ttLib import TTFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
PS = os.environ.get('ZEN', 'ZenDS'); IT = len(sys.argv) > 1
STY = ['Italic', 'MediumItalic', 'SemiBoldItalic', 'BoldItalic'] if IT else ['Regular', 'Medium', 'SemiBold', 'Bold']


def blocks(G, g):
    """các khối mực: contour ngoài (TrueType: thuận chiều kim đồng hồ, diện tích âm) — trả list mảng điểm đã làm phẳng"""
    gl = G[g]; c, ends, fl = gl.getCoordinates(G); out = []; s = 0
    for e in ends:
        pts = [(c[i][0], c[i][1], fl[i] & 1) for i in range(s, e + 1)]; s = e + 1
        poly = []
        n = len(pts)
        for i in range(n):                                          # làm phẳng bậc hai (điểm ngầm giữa 2 điểm off)
            x, y, on = pts[i]; px, py, pon = pts[i - 1]; nx, ny, non = pts[(i + 1) % n]
            if on: poly.append((x, y)); continue
            p0 = (px, py) if pon else ((px + x) / 2, (py + y) / 2)
            p2 = (nx, ny) if non else ((nx + x) / 2, (ny + y) / 2)
            for k in range(1, 9):
                t = k / 8; m = 1 - t; poly.append((m * m * p0[0] + 2 * m * t * x + t * t * p2[0], m * m * p0[1] + 2 * m * t * y + t * t * p2[1]))
        a = sum(poly[i][0] * poly[i - 1][1] - poly[i - 1][0] * poly[i][1] for i in range(len(poly))) / 2
        out.append((a, np.array(poly)))
    return [p for a, p in out if a > 0] or [p for a, p in out]       # dấu > 0 ⇔ chiều kim đồng hồ (y lên)


def gap(G, g):
    bs = blocks(G, g); best = None
    for i in range(len(bs)):
        for j in range(i + 1, len(bs)):
            d = np.sqrt(((bs[i][:, None, :] - bs[j][None, :, :]) ** 2).sum(-1)).min()
            best = d if best is None else min(best, d)
    return best, len(G[g].getCoordinates(G)[1])


fails, notes = [], []
for st in STY:
    f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', f'{PS}-{st}.ttf')); G = f['glyf']; bad1, bad2, n = [], [], 0
    for g in f.getGlyphOrder():
        if not g.endswith('.ss01') or g[:-5] not in G: continue
        n += 1
        ref = 'Idotaccent' if g == 'I.ss01' else g[:-5]               # TC15: I chấm so với İ (cùng 2 khối)
        (g1, c1), (g0, c0) = gap(G, g), gap(G, ref)
        if c1 != c0: bad1.append(f'{g} {c0}→{c1}')
        if g0 is not None and (g1 is None or g1 < min(g0, 30) - 2): bad2.append(f'{g} {g0:.0f}→{(g1 or 0):.0f}')
    (fails if bad1 else notes).append(f'S1 {st}: {n} glyph ss01, dấu nhập vào thân: {bad1[:10] if bad1 else "không"}')
    (fails if bad2 else notes).append(f'S2 {st}: khe dấu hẹp hơn bản thường: {bad2[:10] if bad2 else "không"}')
import uharfbuzz as hb
for st in STY:
    fn = os.path.join(ROOT, 'fonts', 'ttf', f'{PS}-{st}.ttf'); f = TTFont(fn); cm = f.getBestCmap(); go = set(f.getGlyphOrder())
    font = hb.Font(hb.Face(hb.Blob.from_file_path(fn)))
    def adv(txt, ss):
        b = hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(font, b, {'ss01': True} if ss else {})
        return sum(p.x_advance for p in b.glyph_positions)
    xs = [chr(u) for u, g in cm.items() if g + '.ss01' in go and chr(u).isupper() and chr(u) != 'I']
    ns = [c for c in 'ABCDEFGHJKLMNOPQRSTUVWXYZ0123456789ƠƯ' if ord(c) in cm]
    import pathops, kern as KR
    gs = f.getGlyphSet(); prof = {}
    def pr(g):
        if g not in prof:
            p = pathops.Path(); gs[g].draw(p.getPen()); prof[g] = KR.profile(p)
        return prof[g]
    def ink_gap(t):                                   # khe mực ngang nhỏ nhất giữa hai chữ khi bật ss01 (theo lát y)
        b = hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(font, b, {'ss01': True})
        (gl, gr), a = [font.glyph_to_string(i.codepoint) for i in b.glyph_infos], b.glyph_positions[0].x_advance
        P, Q = pr(gl), pr(gr)
        # khe 2D gần đúng như kern.need (lát y của chữ trước ± dy của chữ sau) — QA v0.301: 6Ỷ nghiêng chỉ gần nhau theo đường chéo
        return min([((a - P[y][1] + Q[y + dy][0]) ** 2 + dy * dy) ** 0.5 if a - P[y][1] + Q[y + dy][0] > 0 else a - P[y][1] + Q[y + dy][0]
                    for y in P for dy in range(-KR.GAP_MIN // 10 * 10, KR.GAP_MIN // 10 * 10 + 1, 10) if y + dy in Q] or [999])
    bad, floor = [], []
    for X in xs:
        for L in ns:
            for t in (L + X, X + L):
                d = adv(t, True) - adv(t, False)
                if d > 5: (floor if ink_gap(t) <= KR.GAP_MIN + 10 else bad).append(f'{t} +{d}')
    (fails if bad else notes).append(f'S3 {st}: {len(xs)}×{len(ns)}×2 cặp, giãn khi bật ss01: {bad[:10] if bad else "không"}'
                                     + (f' · {len(floor)} cặp giãn để dấu không chạm (khe mực ≤ {KR.GAP_MIN + 10} u, đúng TC14), vd {floor[:4]}' if floor else ''))
for x in notes: print('  ✓', x)
for x in fails: print('  ✗', x)
print(f'{len(notes)} đạt · {len(fails)} lỗi')
