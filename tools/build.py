#!/usr/bin/env python3
"""TUDO — dựng font từ hình học Figma (frame 2496:1892, file Đìzai Serif - WIP).

    python3 tools/build.py            → fonts/otf, fonts/ttf, fonts/woff2 + out/glyphs.json

Luật (docs/01-rule-book.md):
- R1 lưới: 1 px Figma = 2.5 u (UPM 1000). Đường chân hàng 1 = y 423, hàng 2 = y 808 (Figma).
- R2 chữ = union mọi hình trong nhóm cấp 1 của frame (hình học Figma giữ nguyên, chỉ đổi đơn vị).
- R9 dấu: lấy từ hàng chữ A có dấu designer đã vẽ; giữ nguyên độ lệch so với tâm chữ gốc và độ cao so với đường
  chữ hoa; chữ thường hạ chênh lệch cap → x-height (68 px) trừ 2 px cho dấu xa thân hơn (R9b).
- R10 spacing: lề theo loại cạnh (S thẳng, R tròn, D chéo, O mở) — bảng SB dưới đây.
"""
import json, os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.agl import UV2AGL
from fontTools.ttLib import TTFont
import figma_geo as G

FAMILY, PS, VENDOR, VERSION = 'TUDO', 'TUDO', 'DZAI', (0, 100)
K = 2.5                          # R1: px → u
CAP_PX, XH_PX = 276, 208         # chữ hoa 147→423, x-height 215→423
ROW1_BASE, ROW2_BASE, ROW2_CAP = 423, 808, 532
SRC = os.path.join(ROOT, 'source', 'figma_2496-1892.json')
BY_TOP, BY_ID = G.load(SRC)

# ---------- R2: glyph gốc = nhóm cấp 1 trong frame ----------
# R14 ký hiệu designer đã vẽ (cuối hàng 1, 13/12) — build lấy nguyên hình, thay bản dựng theo luật
FIGMA_SYM = {'$': ['2501:7977'], '¢': ['2501:7978', '2501:7985', '2501:7987'], '&': ['2501:8034', '2501:8052'],
             '§': ['2501:8071', '2501:8044', '2501:8072'], '@': ['2501:8097'],
             '£': ['2501:8098', '2501:8102'], '€': ['2501:8104', '2501:8115'],
             '?': ['2516:9086', '2516:9087', '2516:9088']}   # R12c ? designer vẽ (frame mới 2501:8157, 13/12)
SYM_TOPS = {i for v in FIGMA_SYM.values() for i in v}

def _row1():
    """hàng 1 (đường chân y 423): nhận chữ theo VỊ TRÍ từ trái sang phải — 26 hoa · 10 số · 26 thường.
    Không gắn ID: designer vẽ lại một chữ (ID mới) thì build vẫn đúng."""
    tops = [(G.bbox(v), k) for k, v in BY_TOP.items()]
    row = sorted((b[0], k) for b, k in tops if b[1] < 440 and b[3] - b[1] > 150)
    ks = [k for _, k in row]
    ks = [k for k in ks if k not in SYM_TOPS]
    if len(ks) != 63: raise SystemExit(f'hàng 1 có {len(ks)} nhóm, cần 63 (26 hoa + Đ + 10 số + 26 thường)')
    up, dg, lo = 'ABCDEFGHIJKLMNOPQRSTUVWXYZĐ', '0123456789', 'abcdefghijklmnopqrstuvwxyz'
    return dict(zip(up, ks[:27])), dict(zip(dg, ks[27:37])), dict(zip(lo, ks[37:]))
CAPS, DIGITS, LOWER = _row1()

# R13 chữ ghép (designer vẽ ở hàng 2, đường chân y 808): f+t, t+t, t+f liền nét
LIGA = {'f_t': ['2501:7724', '2501:7727'], 't_t': ['2501:7730', '2501:7733'], 't_f': ['2501:7739', '2501:7736'],
        'T_T': ['2501:8142', '2501:8147']}   # TT designer vẽ trong chữ mẫu LATTE (hàng 2): hai T cách 96, thanh nối liền
DLIG = {'T_T'}   # R13: TT là chữ ghép tuỳ chọn — chỉ hiện khi bật dlig (Discretionary Ligatures)

# ---------- R9: mẫu dấu (id hình, tâm chữ A gốc mà designer đặt dấu lên) ----------
MARK = {  # key: (ids, ref_x_center) — đặt so với đường chữ hoa hàng 2 (y 532)
    'grave': (['2496:2077'], 239), 'acute': (['2496:2080'], 407), 'hook': (['2496:2137'], 1091),
    'tilde': (['2496:2083'], 923), 'circ': (['2496:2105'], 1262), 'breve': (['2496:2150'], 1595),
    'circ+grave': (['2496:2087'], 581), 'circ+acute': (['2496:2126'], 752),
    'circ+hook': (['2496:2105', '2496:2143'], 1262), 'circ+tilde': (['2496:2112', '2496:2085'], 1428),
    'breve+grave': (['2496:2152', '2496:2158'], 1928), 'breve+acute': (['2496:2151', '2496:2155'], 1762),
    'breve+hook': (['2496:2153', '2496:2146'], 2102), 'breve+tilde': (['2496:2154', '2496:2086'], 2274),
}
# R9f: mẫu dấu CHỮ THƯỜNG designer vẽ ở hàng 2 (13/12) — đặt so với x-height hàng 2 (y 600)
ROW2_XH = ROW2_BASE - XH_PX
MARK_LC = {  # key: (ids, tâm chữ gốc)
    'grave': (['2501:7619'], 6817), 'acute': (['2501:7630'], 7013), 'hook': (['2501:7695'], 7928),
    'breve': (['2501:7706'], 8107), 'breve+acute': (['2501:7706', '2501:7707'], 8107),
    'circ+grave': (['2501:7640'], 7197), 'circ+acute': (['2501:7659'], 7383),
}
CAP_MARK_LIFT = 5                # R9g (13/12): dấu trên chữ HOA nâng thêm 5 px (12.5 u) so với mẫu hàng 2
LC_MARK_LIFT = 3                 # R9b: dấu chữ thường chưa có mẫu = mẫu chữ hoa nâng thêm 3 px (đo từ mẫu designer)
YDOT = (['2501:7949'], ['2501:7940'])  # R9d: ỵ — dấu đặt như mẫu designer (dấu, chữ y mẫu ở hàng 2)
DOTBELOW = (['2501:7965'], 3641, ROW2_BASE)          # Ệ: tâm E, đỉnh dấu = đường chân + 16 px
HORN = {'O': (['2496:2070'], 3384), 'U': (['2496:2064'], 4037)}   # mép phải thân chữ gốc (Ơ, Ư)
COMB = {'̀': 'grave', '́': 'acute', '̉': 'hook', '̃': 'tilde', '̣': 'dotbelow',
        '̂': 'circ', '̆': 'breve', '̛': 'horn'}

# ---------- R10: spacing — lề trái / phải (px Figma) ----------
S, R, D, O = 10, 7, 2.5, 4       # thẳng · tròn · chéo · mở
SB = dict(A=(D, D), B=(S, R), C=(R, 5), D=(S, R), E=(S, 5), F=(S, 5), G=(R, 8), H=(S, S), I=(S, S), J=(5, S),
          K=(S, D), L=(S, O), M=(S, S), N=(S, S), O=(R, R), P=(S, R), Q=(R, D), R=(S, D), S=(6, 6), T=(3, 3),
          U=(9, 9), V=(D, D), W=(D, D), X=(D, D), Y=(D, D), Z=(O, O),
          a=(R, S), b=(S, R), c=(R, 5), d=(R, S), e=(R, 5), f=(3, 3), g=(R, S), h=(S, S), i=(S, S), j=(-28, S),
          k=(S, D), l=(S, S), m=(S, S), n=(S, S), o=(R, R), p=(S, R), q=(R, S), r=(S, 3), s=(6, 6), t=(3, 3),
          u=(S, S), v=(D, D), w=(D, D), x=(D, D), y=(D, D), z=(O, O))
SB['Đ'] = (O, R)
SB.update({'0': (R, R), '1': (5, S), '2': (7, 6), '3': (6, 7), '4': (3, O), '5': (6, 7), '6': (R, R), '7': (5, 3),
           '8': (R, R), '9': (R, R)})
SPACE_U = 180
from fontTools.misc.timeTools import timestampFromString
TS = timestampFromString('Sun Dec 13 00:00:00 2026')

def shapes_of(ids):
    out = []
    for i in ids: out += BY_TOP.get(i) or BY_ID[i]
    return out

class Draft:
    """glyph đang dựng: hình (toạ độ Figma px), đường chân, thân (để tính spacing / tâm dấu)"""
    def __init__(self, shapes, base_y, sb, xc=None):
        self.shapes, self.base_y, self.sb = list(shapes), base_y, sb
        self.body = G.bbox(self.shapes); self.xc = xc if xc is not None else (self.body[0] + self.body[2]) / 2
    def add(self, shapes): self.shapes += shapes

def base_draft(ch):
    if ch in CAPS: return Draft(shapes_of([CAPS[ch]]), ROW1_BASE, SB[ch])
    if ch in LOWER:
        d = Draft(shapes_of([LOWER[ch]]), ROW1_BASE, SB[ch])
        return d
    if ch in DIGITS: return Draft(shapes_of([DIGITS[ch]]), ROW1_BASE, SB[ch])
    raise KeyError(ch)

def dotless_i():
    d = base_draft('i'); sh = d.shapes[0]
    keep = [c for c in sh.contours if G.bbox([G.Shape('NONZERO', [c])])[3] - G.bbox([G.Shape('NONZERO', [c])])[1] > 100]   # bỏ chấm (cao 36)
    d.shapes = [G.Shape(sh.wind, keep)]; return d

def rect(x0, y0, x1, y1):
    return G.Shape('NONZERO', [[('M', (x0, y0)), ('L', (x1, y0)), ('L', (x1, y1)), ('L', (x0, y1))]])

def place_mark(d, key, lower):
    if lower and key in MARK_LC:
        ids, ref = MARK_LC[key]
        d.add([s.moved(d.xc - ref, (ROW1_BASE - XH_PX) - ROW2_XH) for s in shapes_of(ids)]); return
    ids, ref = MARK[key]
    dy = (CAP_PX - XH_PX - LC_MARK_LIFT) if lower else -CAP_MARK_LIFT   # R9g: hoa nâng 5 px   # chữ thường: hạ 68 − 3 = 65 px (R9b)
    d.add([s.moved(d.xc - ref, (ROW1_BASE - CAP_PX) - ROW2_CAP + dy) for s in shapes_of(ids)])

def place_dotbelow(d, base_ch):
    ids, ref, base = DOTBELOW
    sh = shapes_of(ids); x0 = G.bbox(sh)[0]
    if base_ch == 'y':               # ỵ: theo mẫu designer — dấu bên phải đuôi, cùng độ cao dấu nặng
        dot, sample = shapes_of(YDOT[0]), shapes_of(YDOT[1])
        off = G.bbox(dot)[0] - G.bbox(sample)[0]                 # mép trái dấu − mép trái y mẫu
        d.add([s.moved(d.body[0] + off - G.bbox(dot)[0], d.base_y - base) for s in dot])
    else:
        d.add([s.moved(d.xc - ref, d.base_y - base) for s in sh])

def place_horn(d, kind, lower):
    """R9h (13/12, designer chọn lại): râu bản cũ 58 × 48 — chữ thường dùng râu chữ hoa hạ chênh lệch cap → x-height"""
    ids, ref_right = HORN[kind]
    dy = (ROW1_BASE - CAP_PX) - ROW2_CAP + ((CAP_PX - XH_PX) if lower else 0)
    hs = [s.moved(d.body[2] - ref_right, dy) for s in shapes_of(ids)]
    d.add(hs); d.body = G.bbox(d.shapes)                 # spacing tính cả râu (râu thò ra phải)

def compose(ch):
    """chữ tiếng Việt từ NFD: chữ gốc + dấu phụ (râu / mũ / trăng) + dấu thanh"""
    nfd = unicodedata.normalize('NFD', ch); base, marks = nfd[0], [COMB[m] for m in nfd[1:]]
    lower = base.islower()
    above = [m for m in marks if m != 'dotbelow']
    d = dotless_i() if base == 'i' and above else base_draft(base)   # R9c: ị giữ chấm, chỉ bỏ chấm khi có dấu trên
    xc0 = d.xc
    if 'horn' in marks: place_horn(d, 'O' if base in 'Oo' else 'U', lower); d.xc = xc0
    mod = next((m for m in marks if m in ('circ', 'breve')), None)
    tone = next((m for m in marks if m in ('grave', 'acute', 'hook', 'tilde')), None)
    key = '+'.join(x for x in (mod, tone) if x)
    if key: place_mark(d, key, lower)
    if 'dotbelow' in marks: place_dotbelow(d, base)
    return d

BAR_D = 36      # R11: thanh Đ (designer vẽ 13/12) dày 36, nhô ra hai phía thân 20 px
D_FIGMA = ['2501:7742']   # đ designer vẽ ở hàng 2 (đường chân y 808)
def d_stroke(ch):
    """R11 đ (designer vẽ 13/12): lấy nguyên hình hàng 2 — thanh 48 × 36 chỉ nhô sang TRÁI thân, mép trên
    cách đỉnh thân 16 px. Lề như d: trái tròn, phải thẳng."""
    return Draft(shapes_of(D_FIGMA), ROW2_BASE, SB['d'])

def liga(name):
    sh = shapes_of(LIGA[name]); a, b = name.split('_')
    return Draft(sh, ROW2_BASE, (SB[a][0], SB[b][1]))

# ---------- dựng outline đơn vị font ----------
FT = {'NONZERO': pathops.FillType.WINDING, 'EVENODD': pathops.FillType.EVEN_ODD}

def to_path(d):
    x0 = d.body[0]; lsb = d.sb[0] * K
    acc = pathops.Path()
    for sh in d.shapes:
        p = pathops.Path(); p.fillType = FT[sh.wind]; pen = p.getPen()
        f = lambda q: ((q[0] - x0) * K + lsb, (d.base_y - q[1]) * K)
        for c in sh.contours:
            for seg in c:
                if seg[0] == 'M': pen.moveTo(f(seg[1]))
                elif seg[0] == 'L': pen.lineTo(f(seg[1]))
                elif seg[0] == 'Q': pen.qCurveTo(f(seg[1]), f(seg[2]))
                else: pen.curveTo(*(f(q) for q in seg[1:]))
            pen.closePath()
        p = pathops.simplify(p, fix_winding=True, clockwise=True)   # TrueType: viền ngoài cùng chiều kim đồng hồ
        acc.addPath(p)
    acc.fillType = pathops.FillType.WINDING
    acc = pathops.simplify(acc, fix_winding=True, clockwise=True)
    # R18 làm gọn outline rồi làm tròn toạ độ về lưới 1 u
    import simplify
    out = pathops.Path(); pen = out.getPen()
    simplify.draw(simplify.simplify(acc.segments), pen, lambda q: (round(q[0]), round(q[1])))
    # làm tròn có thể làm hai contour chạm cạnh (z, x: khe 0.4 u thành 0) → hợp lại lần nữa để mỗi nét là một
    # contour (master Light dời viền theo contour: hai mảnh rời sẽ tách nhau — R19)
    u = pathops.simplify(out, fix_winding=True, clockwise=True)
    if len(list(u.contours)) != len(list(out.contours)):
        out = pathops.Path(); pen = out.getPen()
        simplify.draw(simplify.simplify(u.segments), pen, lambda q: (round(q[0]), round(q[1])))
    adv = round((d.body[2] - d.body[0]) * K + (d.sb[0] + d.sb[1]) * K)
    return out, adv

def vn_chars():
    out = []
    for b in 'AĂÂEÊIOÔƠUƯYaăâeêioôơuưy':
        for t in ('', '̀', '́', '̉', '̃', '̣'):
            c = unicodedata.normalize('NFC', unicodedata.normalize('NFD', b) + t)
            if len(c) == 1 and c not in out: out.append(c)
    return out

def gname(c):
    if len(c) > 1: return c            # chữ ghép, bản .case
    if c == ' ': return 'space'
    return UV2AGL.get(ord(c)) or 'uni%04X' % ord(c)

def build_all():
    drafts = {}
    for c in list(CAPS) + list(LOWER) + list(DIGITS): drafts[c] = base_draft(c)
    for c in vn_chars():
        if c not in drafts: drafts[c] = compose(c)
    drafts['đ'] = d_stroke('đ')
    import symbols
    sym, case, calt = symbols.make(sys.modules[__name__])
    drafts.update(sym)
    global CASE, CALT; CASE, CALT = {}, calt
    for ch, (d, dy) in case.items(): drafts[gname(ch) + '.case'] = d; CASE[ch] = gname(ch) + '.case'
    for n in LIGA: drafts[n] = liga(n)
    import latin                                          # R17 Latin mở rộng
    drafts.update(latin.make(sys.modules[__name__], symbols, drafts))
    return drafts

def features(drafts):
    """liga (R13) · case (R15: bản chữ hoa) · calt (R15: tự đổi .case khi đứng cạnh chữ hoa / số)"""
    uc = [gname(c) for c in drafts if len(c) == 1 and (c.isupper() or c.isdigit())]
    fea = 'languagesystem DFLT dflt;\nlanguagesystem latn dflt;\n'
    fea += '@UC = [%s];\n' % ' '.join(uc)
    fea += '@P = [%s];\n@PC = [%s];\n' % (' '.join(gname(c) for c in CALT), ' '.join(CASE[c] for c in CALT))
    fea += 'feature liga {\n' + ''.join(f'  sub {n.replace("_", " ")} by {n};\n' for n in LIGA if n not in DLIG) + '} liga;\n'
    fea += 'feature dlig {\n' + ''.join(f'  sub {n.replace("_", " ")} by {n};\n' for n in DLIG) + '} dlig;\n'
    fea += 'feature case {\n' + ''.join(f'  sub {gname(c)} by {g};\n' for c, g in CASE.items()) + '} case;\n'
    marks = [gname(c) for c in drafts if len(c) == 1 and unicodedata.category(c) == 'Mn']
    if marks: fea += 'table GDEF {\n  GlyphClassDef , , [%s], ;\n} GDEF;\n' % ' '.join(marks)
    fea += 'feature calt {\n  sub [@UC @PC] @P\' by @PC;\n  sub @P\' [@UC @PC] by @PC;\n} calt;\n'
    return fea

def main():
    drafts = build_all()
    order = ['.notdef', 'space'] + [gname(c) for c in drafts]
    cmap = {32: 'space', 0xA0: 'space'}; cmap.update({ord(c): gname(c) for c in drafts if len(c) == 1}); cmap[0xAD] = gname('-')
    paths, adv = {}, {'.notdef': 500, 'space': SPACE_U}
    for c, d in drafts.items(): paths[gname(c)], adv[gname(c)] = to_path(d)
    nd = pathops.Path(); p = nd.getPen()
    for (a, b, c2, d2) in ((50, 0, 450, 690), (100, 50, 400, 640)):
        pts = [(a, b), (a, d2), (c2, d2), (c2, b)] if a == 50 else [(a, b), (c2, b), (c2, d2), (a, d2)]
        p.moveTo(pts[0]); [p.lineTo(q) for q in pts[1:]]; p.closePath()
    paths['.notdef'] = nd; paths['space'] = pathops.Path()

    lsb = {}
    bounds = {}
    for g in order:
        bp = BoundsPen(None); paths[g].draw(bp); bounds[g] = bp.bounds
        lsb[g] = bounds[g][0] if bounds[g] else 0
    ymax = max(b[3] for b in bounds.values() if b); ymin = min(b[1] for b in bounds.values() if b)
    meta = dict(ymax=ymax, ymin=ymin)
    import kern                                             # R16
    KERN, kst = kern.compute({c: (gname(c), paths[gname(c)], adv[gname(c)]) for c in drafts if len(c) == 1 and unicodedata.category(c) != 'Mn'})
    json.dump(dict(stats=dict(base_pairs=kst['base_pairs'], exceptions=kst['exceptions'], ref=list(kst['ref'].values())),
                   pairs=kst['base']), open(os.path.join(ROOT, 'out', 'kern.json'), 'w'), ensure_ascii=False, indent=0)
    open(os.path.join(ROOT, 'out', 'kern.fea'), 'w').write(kern.fea(KERN))
    print('kern: %(base_pairs)d cặp theo lớp, %(exceptions)d cặp ngoại lệ' % kst)
    os.makedirs(os.path.join(ROOT, 'out'), exist_ok=True)
    json.dump({g: dict(adv=adv[g], bounds=bounds[g]) for g in order}, open(os.path.join(ROOT, 'out', 'glyphs.json'), 'w'), indent=0)

    for flavor in ('otf', 'ttf'):
        fb = FontBuilder(1000, isTTF=(flavor == 'ttf'))
        fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap)
        if flavor == 'ttf':
            glyphs = {}
            for g in order:
                pen = TTGlyphPen(None); paths[g].draw(Cu2QuPen(pen, max_err=0.5, reverse_direction=False)); glyphs[g] = pen.glyph()
            fb.setupGlyf(glyphs)
        else:
            cs = {}
            for g in order:
                pen = T2CharStringPen(adv[g], None); paths[g].draw(ReverseContourPen(pen)); cs[g] = pen.getCharString()
            fb.setupCFF(PS + '-Bold', {'FullName': FAMILY + ' Bold', 'Weight': 'Bold'}, cs, {})
        fb.setupHorizontalMetrics({g: (adv[g], lsb[g]) for g in order})
        fb.setupHorizontalHeader(ascent=880, descent=-240)
        ver = '%d.%03d' % VERSION
        fb.setupNameTable(dict(familyName=FAMILY, styleName='Bold', uniqueFontIdentifier=f'{ver};{VENDOR};{PS}-Bold',
                               fullName=FAMILY + ' Bold', psName=PS + '-Bold', version='Version ' + ver,
                               copyright='© 2026 Đìzai Studio', manufacturer='Đìzai Studio', designer='Đìzai Studio'))
        fb.setupOS2(sTypoAscender=880, sTypoDescender=-240, sTypoLineGap=0, usWinAscent=max(880, round(ymax)),
                    usWinDescent=max(240, -round(ymin)), sxHeight=round(XH_PX * K), sCapHeight=round(CAP_PX * K),
                    achVendID=VENDOR, fsType=0, version=4, usWeightClass=700, fsSelection=0x20 | 0x80)   # bản vẽ = Bold 700 (stem / cap 0.203)
        fb.addOpenTypeFeatures(features(drafts) + kern.fea(KERN))
        fb.setupPost(); fb.setupHead(unitsPerEm=1000, fontRevision=VERSION[0] + VERSION[1] / 1000, created=TS, modified=TS, macStyle=1)
        od = os.path.join(ROOT, 'fonts', flavor); os.makedirs(od, exist_ok=True)
        fn = os.path.join(od, f'{PS}-Bold.{flavor}'); fb.save(fn); print('→', os.path.relpath(fn, ROOT), len(order), 'glyph')
        if flavor == 'ttf':
            f = TTFont(fn); f.flavor = 'woff2'; wd = os.path.join(ROOT, 'fonts', 'woff2'); os.makedirs(wd, exist_ok=True)
            f.save(os.path.join(wd, f'{PS}-Bold.woff2')); print('→ fonts/woff2/%s-Bold.woff2' % PS)

if __name__ == '__main__':
    main()
