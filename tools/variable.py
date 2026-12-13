#!/usr/bin/env python3
"""R19 — font variable TUDO[wght] 100–700 (mặc định Bold 700 = bản vẽ) + các bản tĩnh.

    python3 tools/variable.py        (chạy sau tools/build.py)

Master Bold = fonts/otf/TUDO-Bold.otf (bậc ba). Master Thin = tools/weight.py dựng từ chính outline đó,
cùng cấu trúc điểm. Hai master đổi sang bậc hai CÙNG LÚC (cu2qu curves_to_quadratic cho từng cặp đoạn) để
số điểm khớp nhau. Bảng GSUB / GPOS / GDEF / cmap lấy từ TUDO-Bold.ttf (kerning dùng chung).
avar: nét thân theo weight 100:40 200:54 300:70 400:86 500:104 600:122 700:140 (đậm dần không tuyến tính).
"""
import copy, math, os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.cu2qu import curves_to_quadratic
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools import varLib
from fontTools.varLib import instancer
import weight as W

STEMS = {100: 40, 200: 54, 300: 70, 400: 86, 500: 104, 600: 122, 700: 140}
NAMES = {100: 'Thin', 200: 'ExtraLight', 300: 'Light', 400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold'}


def masters():
    otf = TTFont(os.path.join(ROOT, 'fonts', 'otf', 'TUDO-Bold.otf')); gs = otf.getGlyphSet()
    cmap = otf.getBestCmap(); rev = {g: c for c, g in cmap.items()}
    bold, thin, adv_b = {}, {}, {}
    for g in otf.getGlyphOrder():
        rp = RecordingPen(); gs[g].draw(ReverseContourPen(rp))
        bold[g] = W.contours(rp.value); thin[g] = W.thin_glyph(rp.value) if bold[g] else []
        adv_b[g] = gs[g].width
    # khoảng chữ: lề Bold + 15 mỗi bên; chữ có dấu theo đúng chữ gốc NFD
    shift, adv_t = {}, {}
    for g in otf.getGlyphOrder():
        bb, bt = W.bounds(bold[g]), W.bounds(thin[g])
        if not bb or adv_b[g] == 0: shift[g] = 0.0; adv_t[g] = adv_b[g]; continue
        dx = (bb[0] + W.SB_ADD) - bt[0]
        shift[g] = dx; adv_t[g] = round(adv_b[g] - (bb[1] - bb[0]) + (bt[1] - bt[0]) + 2 * W.SB_ADD)
    for g in otf.getGlyphOrder():
        c = rev.get(g)
        if c is None: continue
        nfd = unicodedata.normalize('NFD', chr(c))
        if len(nfd) > 1 and ord(nfd[0]) in cmap and cmap[ord(nfd[0])] != g:
            base = cmap[ord(nfd[0])]
            shift[g] = shift[base]; adv_t[g] = adv_b[g] + (adv_t[base] - adv_b[base])
    for g in thin:                                         # dấu tổ hợp rộng 0: giữ tâm
        if adv_b[g] == 0 and thin[g]:
            bb, bt = W.bounds(bold[g]), W.bounds(thin[g]); shift[g] = (bb[0] + bb[1]) / 2 - (bt[0] + bt[1]) / 2
    return otf, bold, thin, adv_b, adv_t, shift


def quad_pair(cb, ct, dx):
    """hai contour bậc ba cùng cấu trúc → hai danh sách lệnh bậc hai cùng số điểm"""
    out_b, out_t = [], []
    for (sb, segs_b), (st, segs_t) in zip(cb, ct):
        st = (st[0] + dx, st[1])
        cmd_b, cmd_t = [('M', sb)], [('M', st)]
        pb, pt = sb, st
        for s_b, s_t in zip(segs_b, segs_t):
            if s_b[0] == 'L':
                q = (s_t[1][0] + dx, s_t[1][1]); cmd_b.append(('L', s_b[1])); cmd_t.append(('L', q)); pb, pt = s_b[1], q
            else:
                c_t = [pt] + [(q[0] + dx, q[1]) for q in s_t[1:]]
                qb, qt = curves_to_quadratic([[pb, s_b[1], s_b[2], s_b[3]], c_t], [0.6, 0.6])
                cmd_b.append(('Q', qb[1:])); cmd_t.append(('Q', qt[1:])); pb, pt = s_b[3], c_t[3]
        out_b.append(cmd_b); out_t.append(cmd_t)
    return out_b, out_t


def ttglyph(cmds):
    pen = TTGlyphPen(None)
    for c in cmds:
        for op in c:
            if op[0] == 'M': pen.moveTo(op[1])
            elif op[0] == 'L': pen.lineTo(op[1])
            else: pen.qCurveTo(*op[1])
        # đoạn đóng: lệnh cuối về điểm đầu → bỏ để không trùng điểm
        pen.closePath()
    return pen.glyph()


def main():
    otf, bold, thin, adv_b, adv_t, shift = masters()
    tmpl = TTFont(os.path.join(ROOT, 'fonts', 'ttf', 'TUDO-Bold.ttf'))
    fb, ft = copy.deepcopy(tmpl), copy.deepcopy(tmpl)
    for g in otf.getGlyphOrder():
        cb = [(s, segs[:-1] if segs and segs[-1][0] == 'L' and math.dist(segs[-1][1], s) < 1e-6 else segs) for s, segs in bold[g]]
        ct = [(s, segs[:len(cb_[1])]) for (s, segs), cb_ in zip(thin[g], cb)]
        qb, qt = quad_pair(cb, ct, shift[g])
        fb['glyf'][g] = ttglyph(qb); ft['glyf'][g] = ttglyph(qt)
        for f_, a in ((fb, adv_b[g]), (ft, adv_t[g])):
            gl = f_['glyf'][g]; gl.recalcBounds(f_['glyf'])
            f_['hmtx'][g] = (a, getattr(gl, 'xMin', 0) if gl.numberOfContours else 0)
    ft['OS/2'].usWeightClass = 100
    for f_ in (fb, ft):
        f_['maxp'].recalc(f_); f_['head'].recalc = True
    ds = DesignSpaceDocument()
    ax = AxisDescriptor(); ax.tag = 'wght'; ax.name = 'Weight'; ax.minimum, ax.default, ax.maximum = 100, 700, 700
    lo, hi = STEMS[100], STEMS[700]
    ax.map = [(w, 100 + (s - lo) / (hi - lo) * 600) for w, s in sorted(STEMS.items())]
    ds.addAxis(ax)
    for f_, w, nm in ((ft, 100, 'Thin'), (fb, 700, 'Bold')):
        src = SourceDescriptor(); src.font = f_; src.location = {'Weight': w}; src.styleName = nm; src.name = nm
        ds.addSource(src)
    for w, nm in NAMES.items():
        ins = InstanceDescriptor(); ins.familyName = 'TUDO'; ins.styleName = nm; ins.location = {'Weight': w}; ds.addInstance(ins)
    vf, _, _ = varLib.build(ds)
    name = vf['name']
    for nid, val in ((1, 'TUDO'), (2, 'Regular'), (4, 'TUDO Variable'), (6, 'TUDO-Variable'), (16, 'TUDO'), (17, 'Bold')):
        name.setName(val, nid, 3, 1, 0x409)
    od = os.path.join(ROOT, 'fonts', 'variable'); os.makedirs(od, exist_ok=True)
    fn = os.path.join(od, 'TUDO[wght].ttf'); vf.save(fn); print('→', os.path.relpath(fn, ROOT))
    v2 = TTFont(fn); v2.flavor = 'woff2'; v2.save(os.path.join(od, 'TUDO[wght].woff2')); print('→ fonts/variable/TUDO[wght].woff2')
    # bản tĩnh
    for w, nm in NAMES.items():
        if w == 700: continue
        st = instancer.instantiateVariableFont(TTFont(fn), {'wght': w})
        st['OS/2'].usWeightClass = w
        st['OS/2'].fsSelection = (st['OS/2'].fsSelection & ~0x61) | (0x40 if w == 400 else 0)
        st['head'].macStyle = 0
        n = st['name']
        fam, sty = ('TUDO', nm) if w == 400 else ('TUDO ' + nm, 'Regular')
        for nid, val in ((1, fam), (2, sty), (4, 'TUDO ' + nm), (6, 'TUDO-' + nm), (16, 'TUDO'), (17, nm),
                         (3, f'{name.getDebugName(5) or ""};TUDO-{nm}')):
            n.setName(val, nid, 3, 1, 0x409)
        p = os.path.join(ROOT, 'fonts', 'ttf', f'TUDO-{nm}.ttf'); st.save(p)
        st.flavor = 'woff2'; st.save(os.path.join(ROOT, 'fonts', 'woff2', f'TUDO-{nm}.woff2'))
        print('→ fonts/ttf/TUDO-%s.ttf' % nm)


if __name__ == '__main__':
    main()
