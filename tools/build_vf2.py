"""IT8 — một file variable cho cả weight và nghiêng: fonts/variable/{PS}[slnt,wght].ttf + .woff2.

Designer 18/12: "bình thường là cài 1 file vừa kéo được weight vừa italic mà?" → "ok làm 1 file cho cả hai".
Trục wght 400–700 (mặc định 400) và slnt −10…0 (mặc định 0, Italic = −10 = IT1). Tám master: 4 weight × thẳng / nghiêng,
lấy từ out/vfdump_{PS}.pkl và out/vfdump_{PS}Italic.pkl (build_r21.py sans|rounded [italic] ghi ra).

IT8a khớp 8 master bằng compat.make_compatible (chuẩn: Bold thẳng). Glyph mà bản nghiêng lệch số contour so với bản
     thẳng (phép nghiêng có hiệu chỉnh IT3 / boolean sinh khác): master nghiêng = bản thẳng nghiêng thuần 10° (IT1),
     ghi lại trong out/build_{PS}VF2.json.
IT8b chiều contour theo master Bold thẳng (depth_flags). Chữ ghép chồng contour (R21z) giữ cờ OVERLAP.
IT8c mỗi master giữ bảng kern / feature của chính nó; varLib nội suy GPOS giữa thẳng và nghiêng.
IT8d tên: family FAMILY, instance Regular … Bold Italic (8), STAT wght + slnt (0 Upright lược bỏ, −10 Italic,
     nối 0 ↔ −10), nameID 25 = PS. File riêng {PS}[wght] / {PS}-Italic[wght] vẫn giữ.
Chạy: python3 tools/build_vf2.py sans|rounded"""
import os, sys, pickle, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
STYLE = (sys.argv[1] if len(sys.argv) > 1 else 'sans').lower()
sys.argv = [sys.argv[0], STYLE]                    # build_r21 đọc STYLE / ITALIC từ argv khi import
import build_r21 as B
import compat as CP, italic as IT
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.cu2qu import curves_to_quadratic
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools import varLib
from fontTools.otlLib.builder import buildStatTable

PS, FAMILY, WEIGHTS, K = B.PS, B.FAMILY, B.WEIGHTS, B.K
SL = -IT.ANGLE
Y0U = (276 - IT.Y0) * K                           # tâm nghiêng IT2 trong đơn vị font (y lên)


def shear_c(c, k=1):
    f = lambda p: (p[0] + k * IT.T * (p[1] - Y0U), p[1])
    st, segs = c
    return (f(st), [(s[0],) + tuple(f(q) for q in s[1:]) for s in segs])


def main():
    U = pickle.load(open(os.path.join(ROOT, 'out', f'vfdump_{PS}.pkl'), 'rb'))
    I = pickle.load(open(os.path.join(ROOT, 'out', f'vfdump_{PS}Italic.pkl'), 'rb'))
    assert U['order'] == I['order'] and U['cmap'] == I['cmap'], 'glyph order lệch giữa thẳng và nghiêng'
    order = U['order']; KEYS = [(w, s) for s in (0, 1) for w in WEIGHTS]; REF = (700, 0)
    src = {(w, 0): U['masters'][w] for w in WEIGHTS}
    # IT8e: khớp điểm trên bản nghiêng đã BỎ nghiêng (cùng hình học với bản thẳng), khớp xong nghiêng lại — khớp thẳng
    # hình nghiêng với hình đứng làm quy hoạch động ghép nhầm điểm (chân t, dấu Ö …: đúng ở 0 / −10, méo ở −5)
    src.update({(w, 1): {g: [shear_c(c, -1) for c in cs] for g, cs in I['masters'][w].items()} for w in WEIGHTS})
    M = {k: {} for k in KEYS}; sheared = []; fails = []
    overlap = U['overlap'] | I['overlap']
    for g in order:
        ms = {k: src[k][g] for k in KEYS}
        if not ms[REF]:
            for k in KEYS: M[k][g] = []
            continue
        r = None
        if g not in overlap: r = CP.make_compatible(ms, REF)
        if r is None:                                  # IT8a: bản nghiêng = bản thẳng nghiêng thuần
            ms = {k: src[(k[0], 0)][g] for k in KEYS}
            if g in overlap: r = ms                    # các master thẳng đã khớp sẵn (build_r21 R21z)
            else: r = CP.make_compatible(ms, REF)
            if r is None: fails.append(g); r = {k: src[(700, 0)][g] for k in KEYS}
            else: sheared.append(g)
        for k in KEYS:
            if k[1]: r[k] = [shear_c(c) for c in r[k]]
        if g not in overlap:                           # IT8b
            outer = B.depth_flags(r[REF])
            for i, c in enumerate(r[REF]):
                if (CP.area(c) < 0) != outer[i]:
                    for k in KEYS: r[k][i] = CP.reverse(r[k][i])
        for k in KEYS: M[k][g] = r[k]
    print(f'{PS}: {len(order)} glyph · nghiêng thuần {len(sheared)} · hỏng {len(fails)}')

    def quad_all(g):
        out = {k: [] for k in KEYS}
        for ci in range(len(M[REF][g])):
            for k in KEYS: out[k].append([])
            starts = {k: M[k][g][ci][0] for k in KEYS}; prev = dict(starts)
            for si in range(len(M[REF][g][ci][1])):
                segs = {k: M[k][g][ci][1][si] for k in KEYS}
                if segs[REF][0] == 'L':
                    for k in KEYS: out[k][-1].append(('L', [segs[k][1]])); prev[k] = segs[k][1]
                else:
                    qs = curves_to_quadratic([[prev[k], segs[k][1], segs[k][2], segs[k][3]] for k in KEYS], [1.0] * len(KEYS))
                    for k, q in zip(KEYS, qs): out[k][-1].append(('Q', [tuple(p) for p in q[1:]])); prev[k] = segs[k][3]
            for k in KEYS: out[k][-1] = (starts[k], out[k][-1])
        return out

    Q = {g: quad_all(g) for g in order}
    tmp = os.path.join(ROOT, 'out', 'masters2'); os.makedirs(tmp, exist_ok=True)
    ymax = max(U['ymax'], I['ymax']); ymin = min(U['ymin'], I['ymin'])
    ds = DesignSpaceDocument()
    for tag, name, lo, df, hi in (('wght', 'Weight', 400, 400, 700), ('slnt', 'Slant', SL, 0, 0)):
        ax = AxisDescriptor(); ax.tag, ax.name, ax.minimum, ax.default, ax.maximum = tag, name, lo, df, hi; ds.addAxis(ax)
    for (w, s) in KEYS:
        D = I if s else U; style = WEIGHTS[w]
        glyphs = {}
        for g in order:
            pen = TTGlyphPen(None)
            for st, segs in Q[g][(w, s)]:
                pen.moveTo((round(st[0]), round(st[1])))
                for kind, pts in segs:
                    pts = [(round(p[0]), round(p[1])) for p in pts]
                    pen.lineTo(pts[0]) if kind == 'L' else pen.qCurveTo(*pts)
                pen.closePath()
            glyphs[g] = pen.glyph()
        fb = FontBuilder(1000, isTTF=True)
        fb.setupGlyphOrder(order); fb.setupCharacterMap(U['cmap']); fb.setupGlyf(glyphs)
        gl = fb.font['glyf']; bounds = {}
        for g in overlap:
            if gl[g].numberOfContours > 0: gl[g].flags[0] |= 0x40
        for g in order:
            gg = gl[g]
            if gg.numberOfContours: gg.recalcBounds(gl)
            bounds[g] = (gg.xMin, gg.yMin, gg.xMax, gg.yMax) if gg.numberOfContours else None
        B.ITALIC = bool(s)
        B.setup_common(fb, w, order, U['cmap'], D['adv'][w], bounds, D['fea'][w], ymax, ymin, variable=True)
        fn = os.path.join(tmp, f'{PS}-{w}-{s}.ttf'); fb.save(fn)
        sd = SourceDescriptor(); sd.path = fn; sd.location = {'Weight': w, 'Slant': SL if s else 0}
        if (w, s) == (400, 0): sd.copyInfo = sd.copyLib = sd.copyGroups = sd.copyFeatures = True
        ds.addSource(sd)
    B.ITALIC = False
    for s in (0, 1):
        for w, style in WEIGHTS.items():
            sn = B.SN(style) if not s else ('Italic' if style == 'Regular' else f'{style} Italic')
            ins = InstanceDescriptor(); ins.familyName = FAMILY; ins.styleName = sn
            ins.location = {'Weight': w, 'Slant': SL if s else 0}
            ins.postScriptFontName = f'{PS}-Variable-{sn.replace(" ", "")}'; ds.addInstance(ins)
    vf, _, _ = varLib.build(ds, exclude=['MVAR'])
    # IT8d
    wv = [dict(value=w, name=s, flags=(2 if w == 400 else 0), **({'linkedValue': 700} if w == 400 else {}))
          for w, s in WEIGHTS.items()]
    sv = [dict(value=0, name='Upright', flags=2, linkedValue=SL), dict(value=SL, name='Italic')]
    buildStatTable(vf, [dict(tag='wght', name='Weight', values=wv), dict(tag='slnt', name='Slant', values=sv)],
                   elidedFallbackName='Regular')
    n = vf['name']
    n.setName(FAMILY, 1, 3, 1, 0x409); n.setName('Regular', 2, 3, 1, 0x409)
    n.setName(f'{FAMILY} Variable', 4, 3, 1, 0x409); n.setName(f'{PS}-Variable', 6, 3, 1, 0x409)
    n.setName(PS, 25, 3, 1, 0x409)
    vd = os.path.join(ROOT, 'fonts', 'variable')
    vf.save(os.path.join(vd, f'{PS}[slnt,wght].ttf'))
    vf.flavor = 'woff2'; vf.save(os.path.join(vd, f'{PS}[slnt,wght].woff2'))
    print(f'→ fonts/variable/{PS}[slnt,wght].ttf / .woff2')
    json.dump(dict(glyphs=len(order), sheared=sheared, fallback=fails),
              open(os.path.join(ROOT, 'out', f'build_{PS}VF2.json'), 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
