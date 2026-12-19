#!/usr/bin/env python3
"""ZenDS Display / ZenDS Sans (trước là TUDO) — build R23: font tĩnh 400 / 500 / 600 / 700 và font variable {PS}[wght] 400–700,
dựng thẳng từ phép dựng có tham số (construct.py, R21) — mỗi weight vẽ lại từ luật, không gọt từ Bold.

    python3 tools/build_r21.py

Ra: fonts/ttf, fonts/otf, fonts/woff2 ({PS}-Regular / Medium / SemiBold / Bold),
    fonts/variable/{PS}[wght].ttf + .woff2 (mặc định Regular 400; bốn master 400 / 500 / 600 / 700).
Kerning (R16) đo trên Bold, dùng chung cho mọi weight (weight nhẹ thưa hơn nên không va).
"""
import os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.cu2qu import curves_to_quadratic
from fontTools.agl import UV2AGL
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph as TTGlyph, GlyphCoordinates
from fontTools.misc.timeTools import timestampFromString
import glyphset as GS, compat as CP, kern as KR

# R23: hai family dùng chung chữ, khác bộ dấu — python3 tools/build_r21.py [display|sans]
STYLE = (sys.argv[1] if len(sys.argv) > 1 else 'display').lower()
assert STYLE in ('display', 'sans', 'rounded'), STYLE
import construct as _C; _C.set_style('sans')   # DS1: Display v2 dùng bộ dấu ZenDS (designer 18/12)
if STYLE == 'display': import display2 as _D2; _D2.install()     # DS (docs/07-display2.md): chữ hoa + số theo Figma 2496:1347
if STYLE == 'rounded': import rounded as _RD; _RD.install()          # RD7: dấu phẩy đầu tròn
ITALIC = len(sys.argv) > 2 and sys.argv[2].lower() == 'italic'    # IT (docs/06-italic.md): build_r21.py sans|rounded italic
assert not (ITALIC and STYLE == 'display'), 'IT: italic chỉ cho ZenDS / ZenDS Rounded'
import italic as IT
if ITALIC and STYLE == 'rounded': _RD.ITALIC = True               # IT3: chấm / đầu phẩy dựng sẵn nghiêng ngược
FAMILY, PS = {'display': ('ZenDS Display', 'ZenDSDisplay'), 'sans': ('ZenDS', 'ZenDS'),
              'rounded': ('ZenDS Rounded', 'ZenDSRounded')}[STYLE]   # RD (docs/04-rounded.md): ZenDS + bo góc nhẹ
VENDOR, VERSION = 'DZAI', (0, 301)
K = 2.5
WEIGHTS = {400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold'}
ASC, DESC = 905, -215          # R44: chữ hoa giữa hộp dòng (905 − 690 = 215); tổng 1120 giữ nguyên (R14: 880 / −240)
TS = timestampFromString('Sun Dec 13 00:00:00 2026')


def SN(style):
    """tên kiểu: Regular / Bold … (đứng); Italic / Bold Italic / Medium Italic … (IT5)"""
    if not ITALIC: return style
    return 'Italic' if style == 'Regular' else style + ' Italic'


def FS(style):
    """đuôi tên file / PostScript: Regular, Bold … ; Italic, BoldItalic, MediumItalic …"""
    return SN(style).replace(' ', '')
SPACE_U = 180


def gname(c):
    if len(c) > 1:
        for suf in ('.case', '.ss01'):
            if c.endswith(suf): return gname(c[:-len(suf)]) + suf
        return c
    if c == ' ': return 'space'
    return UV2AGL.get(ord(c)) or 'uni%04X' % ord(c)


def to_units(g):
    """Glyph (px, y xuống) → (contours đơn vị font y lên, advance)"""
    x0, x1 = g.body; l, r = g.sb
    f = lambda p: ((p[0] - x0 + l) * K, (276 - p[1]) * K)
    cs = []
    for st, segs in CP.contours(g.path):
        cs.append((f(st), [(s[0],) + tuple(f(q) for q in s[1:]) for s in segs]))
    adv = round((x1 - x0 + l + r) * K)
    return cs, adv


def draw(cs, pen, rnd=True):
    R = (lambda p: (round(p[0]), round(p[1]))) if rnd else (lambda p: p)
    for st, segs in cs:
        pen.moveTo(R(st))
        for s in segs:
            if s[0] == 'L': pen.lineTo(R(s[1]))
            else: pen.curveTo(R(s[1]), R(s[2]), R(s[3]))
        pen.closePath()


def as_path(cs):
    p = pathops.Path(); draw(cs, p.getPen(), rnd=False); return p


def tt_clean(cs):
    """chiều contour TrueType (ngoài cùng chiều kim đồng hồ) + làm tròn, qua pathops"""
    p = pathops.simplify(as_path(cs), fix_winding=True, clockwise=True)
    out = pathops.Path(); pen = out.getPen(); draw(CP.contours(p), pen)
    out = pathops.simplify(out, fix_winding=True, clockwise=True)
    if STYLE == 'rounded': out = GS.drop_slivers(out, 30.0)     # RD: mảnh vụn < 30 u² do làm tròn toạ độ cung bo nhỏ
    return CP.contours(out)


def depth_flags(cs):
    """mỗi contour: True nếu là viền ngoài (lồng chẵn lần)"""
    def inside(pt, c):
        st, segs = c; poly = [st]; x, y = pt; n = 0                  # DS26: làm phẳng cả đoạn cong (vòng oval 4 điểm ≠ hình thoi)
        for sg in segs:
            if sg[0] == 'C':
                p0, (p1, p2, p3) = poly[-1], sg[1:4]
                for k in range(1, 9):
                    t = k / 8; m = 1 - t
                    poly.append(tuple(m**3 * a + 3 * m * m * t * b + 3 * m * t * t * c_ + t**3 * d for a, b, c_, d in zip(p0, p1, p2, p3)))
            else: poly.append(sg[-1])
        for i in range(len(poly)):
            (x1, y1), (x2, y2) = poly[i - 1], poly[i]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): n += 1
        return n % 2 == 1
    out = []
    for i, c in enumerate(cs):
        mids = [c[1][0][-1]] if c[1] else [c[0]]
        dep = sum(1 for j, o in enumerate(cs) if j != i and inside(mids[0], o) and abs(CP.area(o)) > abs(CP.area(c)))
        out.append(dep % 2 == 0)
    return out


def ss01_fea(src):
    """TC: ss01 — chữ hoa có dấu thụt xuống, đỉnh dấu ở đường chữ hoa"""
    if not src: return ''
    # TC7b: tên mặc định tiếng Anh (0x0409), kèm bản tiếng Việt (0x042A)
    vi = ''.join(ch if ord(ch) < 128 else '\\%04x' % ord(ch) for ch in 'Thụt dấu chữ hoa')
    return ('feature ss01 {\n  featureNames {\n    name 3 1 0x0409 "Tucked capital accents";\n'
            '    name 3 1 0x042A "%s";\n  };\n' % vi
            + ''.join(f'  sub {gname(c)} by {gname(c)}.ss01;\n' for c in src) + '} ss01;\n')


def features(names, has):
    uc = [gname(c) for c in has if len(c) == 1 and (c.isupper() or c.isdigit())]
    fea = 'languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nlanguagesystem latn ROM;\nlanguagesystem latn MOL;\n'
    import cyrillic as CY
    cy_l = {l: [(c, CY.alt(c, l)) for c in cs if c in has and CY.alt(c, l) in has] for l, cs in CY.LOCL.items()}
    cy_l = {l: v for l, v in cy_l.items() if v}
    if cy_l: fea += 'languagesystem cyrl dflt;\n' + ''.join(f'languagesystem cyrl {l};\n' for l in cy_l)
    fea += '@UC = [%s];\n' % ' '.join(uc)
    calt = [c for c in GS.CALT if c + '.case' in has]
    fea += '@P = [%s];\n@PC = [%s];\n' % (' '.join(gname(c) for c in calt), ' '.join(gname(c) + '.case' for c in calt))
    # R22e locl Romania / Moldova: Ş ş Ţ ţ (móc) → Ș ș Ț ț (phẩy dưới); S/T + U+0327 qua NFC
    ro = [(a, b) for a, b in zip('ŞşŢţ', 'ȘșȚț') if a in has and b in has]
    if ro:
        body = ''.join(f'    sub {gname(a)} by {gname(b)};\n' for a, b in ro)
        # S/T + U+0327: HarfBuzz ghép NFC thành Ş Ţ (cmap có) → luật trên lo luôn
        fea += 'feature locl {\n  script latn;\n' + ''.join(
            f'  language {l} exclude_dflt;\n  lookup locl_{l} {{\n{body}  }} locl_{l};\n' for l in ('ROM', 'MOL')) + '} locl;\n'
    if cy_l:   # R24d locl Cyrillic (Bulgaria …)
        fea += 'feature locl {\n  script cyrl;\n' + ''.join(
            f'  language {l} exclude_dflt;\n  lookup locl_{l} {{\n' + ''.join(f'    sub {gname(a)} by {b};\n' for a, b in v)
            + f'  }} locl_{l};\n' for l, v in cy_l.items()) + '} locl;\n'
    # R27 gõ <-> <- -> thành ↔ ← → (liga, bật sẵn; tắt liga để giữ ký tự gốc)
    arw = [(a, b) for a, b in (('<->', '↔'), ('<-', '←'), ('->', '→')) if b in has]
    fea += ('feature liga {\n' + ''.join(f'  sub {n.replace("_", " ")} by {n};\n' for n in GS.LIGA if n not in GS.DLIG)
            + ''.join(f'  sub {" ".join(gname(c) for c in a)} by {gname(b)};\n' for a, b in arw)
            # R39 gõ :zen: → logo (U+E000); :ZEN: → bản hoa U+E001; :Zen: → U+E000
            + ''.join(f'  sub {" ".join(gname(c) for c in a)} by {b};\n'
                      for a, b in ((':zen:', 'uniE000'), (':Zen:', 'uniE000'), (':ZEN:', 'uniE001'))
                      if '\ue000' in has and all(c in has for c in a))
            + '} liga;\n')
    if STYLE == 'display' and 'ß' in has and 'S' in has:   # DS21: ß → SS
        fea += 'feature ccmp {\n  sub germandbls by S S;\n} ccmp;\n'
    fea += 'feature dlig {\n' + ''.join(f'  sub {n.replace("_", " ")} by {n};\n' for n in GS.DLIG) + '} dlig;\n'
    fea += 'feature case {\n' + ''.join(f'  sub {gname(c)} by {gname(c)}.case;\n' for c in GS.CASE if c + '.case' in has)
    fea += '  sub uniE000 by uniE001;\n} case;\n'
    marks = [gname(c) for c in has if len(c) == 1 and unicodedata.category(c) == 'Mn']
    if marks: fea += 'table GDEF {\n  GlyphClassDef , , [%s], ;\n} GDEF;\n' % ' '.join(marks)
    # R15b calt: thuận (sau hoa) + ngược rsub (trước hoa, lan qua chuỗi mở «( ¿), gạch cách khoảng giữa hoa/số, bỏ qua dấu tổ hợp
    inv = [c for c in '¡¿' if c + '.case' in has]
    dash = [c for c in '-–—' if c + '.case' in has]
    fea += '@I = [%s];\n@IC = [%s];\n' % (' '.join(gname(c) for c in inv), ' '.join(gname(c) + '.case' for c in inv))
    fea += '@D = [%s];\n@DC = [%s];\n' % (' '.join(gname(c) for c in dash), ' '.join(gname(c) + '.case' for c in dash))
    # R53 (designer 18/12: "dấu ' mặc định nhận lúc gõ là dấu kia"): Figma / web không tự đổi nháy thẳng → calt đổi
    # ' sau chữ, số, dấu đóng thành ’ (DON’T, it’s, 5’), còn lại (đầu từ) thành ‘. Tắt calt để giữ ' thẳng.
    apos = ''
    if all(c in has for c in "'’‘"):
        w = sorted({gname(c) for c in has if c[0].isalnum() or c[0] in '.,!?)]}»’”%'})
        dq = ('    sub [%s] quotedbl\' by quotedblright;\n    sub quotedbl\' by quotedblleft;\n' % ' '.join(w)
              if all(c in has for c in '"”“') else '')     # R53b (designer 18/12): " → ” / “ cùng luật
        apos = ('  lookup calt_apos {\n    lookupflag IgnoreMarks;\n'
                '    sub [%s] quotesingle\' by quoteright;\n    sub quotesingle\' by quoteleft;\n' % ' '.join(w)
                + dq + '  } calt_apos;\n')
    fea += ('feature calt {\n' + apos +
            '  lookup calt_fwd {\n    lookupflag IgnoreMarks;\n    sub [@UC @PC] @P\' by @PC;\n'
            '    sub @UC space @D\' space @UC by @DC;\n  } calt_fwd;\n'
            '  lookup calt_rev {\n    lookupflag IgnoreMarks;\n    rsub @P\' [@UC @PC] by @PC;\n'
            + ('    rsub @I\' [@UC @PC] @UC by @IC;\n' if inv else '') + '  } calt_rev;\n'
            '} calt;\n')
    return fea


def notdef():
    return [((50, 0), [('L', (50, 690)), ('L', (450, 690)), ('L', (450, 0)), ('L', (50, 0))]),
            ((100, 50), [('L', (400, 50)), ('L', (400, 640)), ('L', (100, 640)), ('L', (100, 50))])]


# R26 license: giữ toàn quyền (designer 14/12: "ghi all rights reserved trước")
LICENSE = ('© 2026 Đìzai Studio. All rights reserved. This font software is not licensed for use, copying, '
           'modification or distribution without prior written permission from Đìzai Studio. '
           'Licensing: hello@dizai.studio')   # R26c


def setup_common(fb, w, order, cmap, adv, bounds, fea, ymax, ymin, variable=False):
    style = WEIGHTS[w]; ribbi = style in ('Regular', 'Bold'); sn = SN(style)
    fb.setupHorizontalMetrics({g: (adv[g], bounds[g][0] if bounds[g] else 0) for g in order})
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC)
    ver = '%d.%03d' % VERSION
    names = dict(familyName=FAMILY if ribbi else f'{FAMILY} {style}',
                 styleName=sn if ribbi else ('Italic' if ITALIC else 'Regular'),
                 uniqueFontIdentifier=f'{ver};{VENDOR};{PS}-{FS(style)}', fullName=f'{FAMILY} {sn}',
                 psName=f'{PS}-{FS(style)}', version='Version ' + ver, copyright='© 2026 Đìzai Studio. All rights reserved.',
                 licenseDescription=LICENSE, licenseInfoURL='mailto:hello@dizai.studio',
                 manufacturer='Đìzai Studio', designer='Đìzai Studio')
    if not ribbi: names.update(typographicFamily=FAMILY, typographicSubfamily=sn)
    fb.setupNameTable(names)
    fsel = (0x20 if style == 'Bold' else (0 if ITALIC else 0x40)) | 0x80 | (0x01 if ITALIC else 0)   # IT5: bit italic
    fb.setupOS2(sTypoAscender=ASC, sTypoDescender=DESC, sTypoLineGap=0, usWinAscent=max(ASC, round(ymax)),
                usWinDescent=max(-DESC, -round(ymin)), sxHeight=round(208 * K), sCapHeight=round(276 * K),
                achVendID=VENDOR, fsType=0, version=4, usWeightClass=w, fsSelection=fsel)
    fb.addOpenTypeFeatures(fea)
    fb.setupPost(italicAngle=-IT.ANGLE if ITALIC else 0)
    if ITALIC:                                             # IT5: con trỏ nghiêng theo chữ
        fb.font['hhea'].caretSlopeRise = 1000; fb.font['hhea'].caretSlopeRun = round(1000 * IT.T)
    fb.setupHead(unitsPerEm=1000, fontRevision=VERSION[0] + VERSION[1] / 1000, created=TS, modified=TS,
                 macStyle=(1 if style == 'Bold' else 0) | (2 if ITALIC else 0))


def main():
    print('dựng glyph…')
    GG = {w: GS.glyphs(w) for w in WEIGHTS}
    SS01 = []; ALIAS = {}
    if STYLE == 'display':                                 # DS21: chỉ chữ hoa — mã chữ thường trỏ vào glyph chữ hoa
        for w in WEIGHTS: ALIAS = _D2.caps_only(GG[w])
    import tucap as TC                                     # TC (docs/05-tucap.md): ss01 thụt chữ hoa có dấu (DS22: cả Display)
    for w in WEIGHTS: SS01 = TC.add_ss01(GG[w], _C.P(w))
    if STYLE == 'rounded':
        import rounded as RD
        for w in WEIGHTS:
            V = _C.P(w).V
            done = set()                                   # Glyph dùng chung (A / А …): chỉ bo một lần
            for c, g in GG[w].items():
                if c in ("\ue000", "\ue001") or id(g) in done: continue   # logo giữ nguyên
                g.path = RD.round_path(g.path, V); done.add(id(g))
    if ITALIC:                                             # IT1–IT4: nghiêng sau cùng (sau ss01, sau bo góc)
        for w in WEIGHTS: IT.apply(GG[w])
    chars = list(GG[700])
    order = ['.notdef', 'space'] + [gname(c) for c in chars]
    cmap = {32: 'space', 0xA0: 'space'}
    cmap.update({ord(c): gname(c) for c in chars if len(c) == 1})
    cmap.update({ord(c): gname(u) for c, u in ALIAS.items()})   # DS21
    cmap[0xAD] = gname('-')
    U = {w: {} for w in WEIGHTS}; ADV = {w: {} for w in WEIGHTS}
    for w in WEIGHTS:
        for c in chars:
            U[w][gname(c)], ADV[w][gname(c)] = to_units(GG[w][c])
        U[w]['.notdef'] = notdef(); ADV[w]['.notdef'] = 500
        U[w]['space'] = []; ADV[w]['space'] = SPACE_U

    # R16 kerning đo trên TỪNG master (dấu giữ bề ngang, chữ hẹp lại → weight nhẹ cần kern nông hơn),
    # gộp về cùng một bộ cặp để nội suy được
    print('kern…')
    KW = {}
    import figures as FG
    R25 = set(FG.chars())                                  # R25: số trên/dưới, phân số, khoanh tròn… không kern
    for w in WEIGHTS:
        kin = {c: (gname(c), as_path(tt_clean(U[w][gname(c)])), ADV[w][gname(c)])
               for c in chars if c not in R25 and ((len(c) == 1 and unicodedata.category(c) != 'Mn') or (c.endswith('.case') and len(c) == 6) or c.endswith('.ss01'))}
        KW[w], kst = KR.compute(kin)
        print('  %d: %d cặp theo lớp, %d ngoại lệ' % (w, kst['base_pairs'], kst['exceptions']))
    gl = KW[700][2]
    base_of = {g: b for b, gs in gl.items() for g in gs}
    cls_keys = sorted(set().union(*(set(KW[w][0]) for w in WEIGHTS)))
    exc_keys = sorted(set().union(*(set(KW[w][1]) for w in WEIGHTS)))
    FEA = {}
    for w in WEIGHTS:
        cls, exc, _ = KW[w]
        c2 = {k: cls.get(k, 0) for k in cls_keys}
        e2 = {k: exc.get(k, cls.get((base_of.get(k[0]), base_of.get(k[1])), 0)) for k in exc_keys}
        FEA[w] = features(order, chars) + KR.fea((c2, e2, gl), [g for g in GS.LIGA if g in order]) + ss01_fea(SS01)
    fea = None

    # metrics dọc chung cho cả họ
    ymax = ymin = 0
    for w in WEIGHTS:
        for g in order:
            for st, segs in U[w][g]:
                for s in segs:
                    for q in s[1:]: ymax = max(ymax, q[1]); ymin = min(ymin, q[1])
    os.makedirs(os.path.join(ROOT, 'out'), exist_ok=True)

    # ---------- font tĩnh ----------
    for w, style in WEIGHTS.items():
        clean = {g: tt_clean(U[w][g]) if U[w][g] else [] for g in order}
        bounds = {}
        for g in order:
            bp = BoundsPen(None); draw(clean[g], bp); bounds[g] = bp.bounds
        for flavor in ('ttf', 'otf'):
            fb = FontBuilder(1000, isTTF=(flavor == 'ttf'))
            fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap)
            if flavor == 'ttf':
                glyphs = {}
                for g in order:
                    pen = TTGlyphPen(None); draw(clean[g], Cu2QuPen(pen, max_err=1.0, reverse_direction=False)); glyphs[g] = pen.glyph()
                fb.setupGlyf(glyphs)
                # lsb TTF = xMin của glyf (điểm quadratic), không phải bao cubic: trình hiển thị căn glyph theo lsb,
                # lệch nhau (cung bo bản Rounded: 3–6 u) là dời cả glyph — Ibreve, Itilde, × * từng lệch
                gl = fb.font['glyf']; tb = dict(bounds)
                for g in order:
                    gg = gl[g]
                    if gg.numberOfContours: gg.recalcBounds(gl); tb[g] = (gg.xMin, gg.yMin, gg.xMax, gg.yMax)
            else:
                tb = bounds
                cs = {}
                for g in order:
                    pen = T2CharStringPen(ADV[w][g], None); draw(clean[g], ReverseContourPen(pen)); cs[g] = pen.getCharString()
                fb.setupCFF(f'{PS}-{FS(style)}', {'FullName': f'{FAMILY} {SN(style)}', 'Weight': style}, cs, {})
            setup_common(fb, w, order, cmap, ADV[w], tb, FEA[w], ymax, ymin)
            od = os.path.join(ROOT, 'fonts', flavor); os.makedirs(od, exist_ok=True)
            fn = os.path.join(od, f'{PS}-{FS(style)}.{flavor}'); fb.save(fn)
            if flavor == 'ttf':
                f = TTFont(fn); f.flavor = 'woff2'; wd = os.path.join(ROOT, 'fonts', 'woff2'); os.makedirs(wd, exist_ok=True)
                f.save(os.path.join(wd, f'{PS}-{FS(style)}.woff2'))
        print('→', SN(style), len(order), 'glyph')

    # ---------- variable ----------
    print('variable…')
    masters = {w: {} for w in WEIGHTS}; fails = []; OVERLAP = set()
    for g in order:
        ms = {w: U[w][g] for w in WEIGHTS}
        if not U[700][g]:
            for w in WEIGHTS: masters[w][g] = []
            continue
        r = CP.make_compatible(ms, 700)
        if r is None and g in GS.LIGA and g not in GS.DLIG:
            # R21z: chữ ghép = hai chữ rời đặt sát (ft tt tf ff) — chỗ chạm góc ở Bold tạo thêm lòng nên số contour
            # lệch giữa các weight. Bản variable giữ hai chữ thành contour riêng chồng nhau (cờ OVERLAP), mỗi chữ
            # tự khớp giữa các master; chiều contour lấy theo từng chữ.
            a, b = g.split('_'); parts = []
            for comp, off_px in ((a, lambda w: 0), (b, lambda w: _C.LIG_OFF(w))):
                cm = {}
                for w in WEIGHTS:
                    L, A, Bc = GG[w][g], GG[w][a], GG[w][comp]
                    dx = (off_px(w) - L.body[0] + L.sb[0] + Bc.body[0] - Bc.sb[0]) * K
                    cm[w] = [((st[0] + dx, st[1]), [(sg[0],) + tuple((q[0] + dx, q[1]) for q in sg[1:]) for sg in segs])
                             for st, segs in U[w][gname(comp)]]
                rc = CP.make_compatible(cm, 700)
                if rc is None: break
                outer = depth_flags(rc[700])
                for i, c in enumerate(rc[700]):
                    if (CP.area(c) < 0) != outer[i]:
                        for w in WEIGHTS: rc[w][i] = CP.reverse(rc[w][i])
                parts.append(rc)
            if len(parts) == 2:
                for w in WEIGHTS: masters[w][g] = parts[0][w] + parts[1][w]
                OVERLAP.add(g); continue
        if r is None:                      # số contour lệch: dùng hình Bold co theo bề rộng (ghi lại để sửa phép dựng)
            fails.append(g); r = {w: U[700][g] for w in WEIGHTS}
        # chiều contour theo master Bold
        outer = depth_flags(r[700])
        for i, c in enumerate(r[700]):
            cw = CP.area(c) < 0
            if cw != outer[i]:
                for w in WEIGHTS: r[w][i] = CP.reverse(r[w][i])
        for w in WEIGHTS: masters[w][g] = r[w]
    if fails: print('  ⚠ glyph không khớp contour giữa các weight:', fails)
    import pickle                                           # IT8: dữ liệu master cho bản variable gộp thẳng + nghiêng (build_vf2.py)
    pickle.dump(dict(masters=masters, overlap=OVERLAP, order=order, cmap=cmap, adv=ADV, fea=FEA, ymax=ymax, ymin=ymin),
                open(os.path.join(ROOT, 'out', f'vfdump_{PS}{"Italic" if ITALIC else ""}.pkl'), 'wb'))

    # đổi sang bậc hai cùng lúc cho mọi master
    def quad_all(g):
        out = {w: [] for w in WEIGHTS}
        for ci in range(len(masters[700][g])):
            for w in WEIGHTS: out[w].append([])
            starts = {w: masters[w][g][ci][0] for w in WEIGHTS}
            prev = dict(starts)
            for si in range(len(masters[700][g][ci][1])):
                segs = {w: masters[w][g][ci][1][si] for w in WEIGHTS}
                if segs[700][0] == 'L':
                    for w in WEIGHTS: out[w][-1].append(('L', [segs[w][1]])); prev[w] = segs[w][1]
                else:
                    curves = [[prev[w], segs[w][1], segs[w][2], segs[w][3]] for w in WEIGHTS]
                    qs = curves_to_quadratic(curves, [1.0] * len(curves))
                    for w, q in zip(WEIGHTS, qs):
                        out[w][-1].append(('Q', [tuple(p) for p in q[1:]])); prev[w] = segs[w][3]
            for w in WEIGHTS: out[w][-1] = (starts[w], out[w][-1])
        return out

    from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
    from fontTools import varLib
    tmp = os.path.join(ROOT, 'out', 'masters'); os.makedirs(tmp, exist_ok=True)
    Q = {g: quad_all(g) for g in order}
    for w, style in WEIGHTS.items():
        glyphs = {}; bounds = {}
        for g in order:
            pen = TTGlyphPen(None)
            for st, segs in Q[g][w]:
                pen.moveTo((round(st[0]), round(st[1])))
                for kind, pts in segs:
                    pts = [(round(p[0]), round(p[1])) for p in pts]
                    if kind == 'L': pen.lineTo(pts[0])
                    else: pen.qCurveTo(*pts)
                pen.closePath()
            glyphs[g] = pen.glyph()
            bp = BoundsPen(None); pen2 = bp
            bounds[g] = None
        fb = FontBuilder(1000, isTTF=True)
        fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs)
        gl = fb.font['glyf']
        for g in OVERLAP:                                  # R21z: báo contour chồng cho trình hiển thị
            gg = gl[g]
            if gg.numberOfContours > 0: gg.flags[0] |= 0x40
        for g in order:
            gg = gl[g]; gg.recalcBounds(gl) if gg.numberOfContours else None
            bounds[g] = (gg.xMin, gg.yMin, gg.xMax, gg.yMax) if gg.numberOfContours else None
        setup_common(fb, w, order, cmap, ADV[w], bounds, FEA[w], ymax, ymin, variable=True)
        fb.save(os.path.join(tmp, f'{PS}-{FS(style)}.ttf'))
    ds = DesignSpaceDocument()
    ax = AxisDescriptor(); ax.tag, ax.name, ax.minimum, ax.default, ax.maximum = 'wght', 'Weight', 400, 400, 700
    ds.addAxis(ax)
    for w, style in WEIGHTS.items():
        s = SourceDescriptor(); s.path = os.path.join(tmp, f'{PS}-{FS(style)}.ttf'); s.location = {'Weight': w}
        if w == 400: s.copyInfo = s.copyLib = s.copyGroups = s.copyFeatures = True
        ds.addSource(s)
        i = InstanceDescriptor(); i.familyName = FAMILY; i.styleName = SN(style); i.location = {'Weight': w}
        i.postScriptFontName = f'{PS}-{FS(style)}'; ds.addInstance(i)
    vf, _, _ = varLib.build(ds, exclude=['MVAR'])
    vf_names(vf, FAMILY, PS, ITALIC, WEIGHTS)
    vx = '-Italic' if ITALIC else ''
    vd = os.path.join(ROOT, 'fonts', 'variable'); os.makedirs(vd, exist_ok=True)
    vf.save(os.path.join(vd, f'{PS}{vx}[wght].ttf'))
    vf.flavor = 'woff2'; vf.save(os.path.join(vd, f'{PS}{vx}[wght].woff2'))
    print(f'→ fonts/variable/{PS}{vx}[wght].ttf / .woff2 (master 400 / 500 / 600 / 700)')
    import json
    json.dump(dict(glyphs=len(order), variable_fallback=fails), open(os.path.join(ROOT, 'out', f'build_{PS}{"Italic" if ITALIC else ""}.json'), 'w'), ensure_ascii=False)



def vf_names(vf, FAMILY, PS, ITALIC, WEIGHTS):
    """IT7 (designer 18/12: "italic sao không variable"): bản variable nghiêng phải tự nhận là nghiêng trong app (Figma,
    macOS, Adobe) — STAT có thêm trục ital (thẳng: Roman 0 lược bỏ, nối tới 1; nghiêng: Italic 1), tên PS biến thể
    (nameID 25) riêng cho từng file. Thiếu trục ital, app gộp hai file variable cùng family và chỉ giữ một bản."""
    from fontTools.otlLib.builder import buildStatTable
    wv = [dict(value=w, name=s, flags=(2 if w == 400 else 0), **({'linkedValue': 700} if w == 400 else {}))
          for w, s in WEIGHTS.items()]
    iv = [dict(value=1, name='Italic')] if ITALIC else [dict(value=0, name='Roman', flags=2, linkedValue=1)]
    buildStatTable(vf, [dict(tag='wght', name='Weight', values=wv), dict(tag='ital', name='Italic', values=iv)],
                   elidedFallbackName='Italic' if ITALIC else 'Regular')
    n = vf['name']
    vs = 'Italic' if ITALIC else 'Regular'; vx = '-Italic' if ITALIC else ''
    n.setName(FAMILY, 1, 3, 1, 0x409); n.setName(vs, 2, 3, 1, 0x409)
    n.setName(f'{PS}{vx}-Variable', 6, 3, 1, 0x409); n.setName(f'{FAMILY} {vs} Variable' if ITALIC else f'{FAMILY} Variable', 4, 3, 1, 0x409)
    n.setName(f'{PS}Italic' if ITALIC else PS, 25, 3, 1, 0x409)
    if ITALIC:
        for ins in vf['fvar'].instances:                   # tên PS instance khác font tĩnh để app không coi là trùng
            nm = n.getDebugName(ins.subfamilyNameID).replace(' ', '')
            ins.postscriptNameID = n.addName(f'{PS}Italic-Variable-{nm}')


if __name__ == '__main__':
    main()
