"""R27b audit font variable: quét mọi glyph theo bước 25 wght (400…700).

1. topology: số contour (bỏ mảnh < 1 u²) không đổi giữa hai master kề nhau
2. diện tích mực tại điểm xen nằm trong nội suy tuyến tính của hai master ±3 %
3. lòng không bít: tỉ lệ co của mỗi lòng (weight w / 400) ≥ 0.7 × tỉ lệ co lòng o ở cùng weight
4. tại master: diện tích variable = static ±1 % (bỏ qua lệch < 30 u²; dấu tổ hợp nhỏ chỉ cảnh báo)

python3 tools/var_qa.py ZenDS  → in báo cáo, exit 1 nếu có lỗi
"""
import os, sys, pathops
from fontTools.ttLib import TTFont
from fontTools.pens.areaPen import AreaPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = list(range(400, 701, 25)); M = (400, 500, 600, 700)
KNOWN = {'f_t'}   # R21z: ở Bold f chạm t tạo thêm một lòng — chủ ý (designer: "để hở" ở weight nhẹ)
STY = {400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold'}


def _area(p):
    a = AreaPen(); p.draw(a); return a.value


def shape(gs, n):
    p = pathops.Path(); gs[n].draw(p.getPen())
    p.simplify(fix_winding=True)
    cs = []
    for c in p.contours:
        q = pathops.Path(); c.draw(q.getPen()); a = _area(q)
        if abs(a) >= 1: cs.append(a)
    outer = max(cs, key=abs) if cs else 0
    holes = sorted(abs(a) for a in cs if outer and (a > 0) != (outer > 0))
    return abs(_area(p)), len(cs), holes


def run(fam):
    V = TTFont(os.path.join(ROOT, 'fonts', 'variable', f'{fam}[wght].ttf'))
    gss = {w: V.getGlyphSet(location={'wght': w}) for w in W}
    err, warn = [], []
    import unicodedata
    base_a = {g for u, g in V.getBestCmap().items() if unicodedata.normalize('NFD', chr(u))[0] in 'AА'}   # R29: lòng A Bold theo Figma (đỉnh gần nhọn) — chủ ý
    ro = {w: shape(gss[w], 'o')[2][0] / shape(gss[400], 'o')[2][0] for w in W}
    for n in V.getGlyphOrder():
        if n in KNOWN: continue
        r = {w: shape(gss[w], n) for w in W}
        if r[400][0] == 0: continue
        nc = {w: (r[w][1], len(r[w][2])) for w in W}
        for lo, hi in zip(M, M[1:]):
            seg = [w for w in W if lo <= w <= hi]
            if len({nc[w] for w in seg}) > 1:
                err.append(f'{n}: topology {lo}–{hi} ' + ' '.join(f'{w}:{nc[w]}' for w in seg)); break
            for w in seg[1:-1]:
                t = (w - lo) / (hi - lo); e = r[lo][0] * (1 - t) + r[hi][0] * t
                if abs(r[w][0] - e) > 0.03 * e:
                    err.append(f'{n}: diện tích {w} = {r[w][0]:.0f}, nội suy {e:.0f}'); break
        h0 = r[400][2]
        if n not in base_a and all(len(r[w][2]) == len(h0) for w in W):
            for w in W:
                for a0, a in zip(h0, r[w][2]):
                    if a0 > 0 and a / a0 < 0.7 * ro[w]:
                        err.append(f'{n}: lòng co {a0:.0f} → {a:.0f} u² ở {w} ({a / a0:.2f}, o {ro[w]:.2f})'); break
                else: continue
                break
    for w in M:
        fp = os.path.join(ROOT, 'fonts', 'ttf', f'{fam}-{STY[w]}.ttf')
        if not os.path.exists(fp): continue
        S = TTFont(fp).getGlyphSet()
        for n in S.keys():
            if n not in gss[w]: continue
            a, b = shape(gss[w], n)[0], shape(S, n)[0]
            if abs(a - b) > max(30, 0.01 * b):
                (warn if b < 40000 else err).append(f'{n}: variable {w} = {a:.0f}, static {b:.0f}')
    print(f'{fam}: {len(err)} lỗi · {len(warn)} cảnh báo (variable ≠ static ở dấu nhỏ)')
    for e in err: print('  ✗', e)
    for e in warn: print('  ·', e)
    return not err


if __name__ == '__main__':
    ok = all([run(f) for f in (sys.argv[1:] or ['ZenDS', 'ZenDSDisplay'])])
    sys.exit(0 if ok else 1)
