"""R12 dấu câu · R14 ký hiệu · R15 bản chữ hoa (.case) — dựng theo luật từ module của TUDO.

Toạ độ trong file này: px Figma, trục y hướng LÊN, gốc = đường chân, x = 0 ở mép trái hình.
(1 px = 2.5 u.) Mọi hình là hình học: chữ nhật, đa giác, siêu elip của O (R4), lòng con nhộng (R3).
Chữ có sẵn (2 S c 8 C f Y T M R s, d) được dùng lại làm phần của ký hiệu (? $ ¢ & € £ ¥ ™ ® § ₫).
"""
import pathops
from pathops import Path, PathOp
import figma_geo as G

CAP, XH, DESC = 276, 208, -72
ST, BAR, THIN, DOT = 56, 48, 36, 56          # thân · thanh · thanh mảnh (f t Đ) · chấm vuông
XC, CC = XH / 2, CAP / 2                      # tâm x-height 104 · tâm chữ hoa 138 (trục toán)
CASE_X = CC - XC                              # 34: dấu canh giữa x-height → canh giữa chữ hoa
CASE_B = 20                                   # ngoặc: nâng 20 px để tâm 118 → 138
KX, KY = 0.819, 0.5406                        # tay đòn Bézier của vòng O (R4): ngang ở đỉnh, dọc ở hông


# ---------------- hình cơ bản ----------------
def poly(*pts):
    p = Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p

def rect(x0, y0, x1, y1): return poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))

def se(x0, y0, x1, y1):
    """siêu elip của O (R4) trong hộp"""
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    a, b = KX * rx, KY * ry
    p = Path(); p.moveTo(cx, y1)
    p.cubicTo(cx + a, y1, x1, cy + b, x1, cy); p.cubicTo(x1, cy - b, cx + a, y0, cx, y0)
    p.cubicTo(cx - a, y0, x0, cy - b, x0, cy); p.cubicTo(x0, cy + b, cx - a, y1, cx, y1)
    p.close(); return p

def circle(cx, cy, r):
    k = 0.5523 * r; p = Path(); p.moveTo(cx, cy + r)
    p.cubicTo(cx + k, cy + r, cx + r, cy + k, cx + r, cy); p.cubicTo(cx + r, cy - k, cx + k, cy - r, cx, cy - r)
    p.cubicTo(cx - k, cy - r, cx - r, cy - k, cx - r, cy); p.cubicTo(cx - r, cy + k, cx - k, cy + r, cx, cy + r)
    p.close(); return p

def capsule(x0, y0, x1, y1):
    """lòng chữ nhật bo tròn hai đầu (R3), bán kính = nửa bề ngang"""
    r = (x1 - x0) / 2; k = 0.5523 * r; cx = x0 + r
    p = Path(); p.moveTo(x1, y0 + r); p.lineTo(x1, y1 - r)
    p.cubicTo(x1, y1 - r + k, cx + k, y1, cx, y1); p.cubicTo(cx - k, y1, x0, y1 - r + k, x0, y1 - r)
    p.lineTo(x0, y0 + r)
    p.cubicTo(x0, y0 + r - k, cx - k, y0, cx, y0); p.cubicTo(cx + k, y0, x1, y0 + r - k, x1, y0 + r)
    p.close(); return p

def op(a, b, o):
    return pathops.op(a, b, o, fix_winding=True, keep_starting_points=False)

def union(*ps):
    acc = Path()
    for p in ps: acc = op(acc, p, PathOp.UNION)
    return acc

def diff(a, *bs):
    for b in bs: a = op(a, b, PathOp.DIFFERENCE)
    return a

def inter(a, b): return op(a, b, PathOp.INTERSECTION)

def ring(x0, y0, x1, y1, sx, sy, inner='cap'):
    """vòng = siêu elip ngoài trừ lòng (con nhộng như O, hoặc siêu elip thu vào)"""
    i = capsule if inner == 'cap' else se
    return diff(se(x0, y0, x1, y1), i(x0 + sx, y0 + sy, x1 - sx, y1 - sy))

def xf(p, a=1, b=0, c=0, d=1, e=0, f=0):
    """biến đổi affine (x', y') = (a x + c y + e, b x + d y + f)"""
    q = Path(); pen = q.getPen(); m = lambda t: (a * t[0] + c * t[1] + e, b * t[0] + d * t[1] + f)
    for verb, pts in p.segments:
        if verb == 'moveTo': pen.moveTo(m(pts[0]))
        elif verb == 'lineTo': pen.lineTo(m(pts[0]))
        elif verb == 'curveTo': pen.curveTo(*map(m, pts))
        elif verb == 'qCurveTo': pen.qCurveTo(*map(m, pts))
        elif verb == 'closePath': pen.closePath()
    return pathops.simplify(q, fix_winding=True)

def move(p, dx=0, dy=0): return xf(p, e=dx, f=dy)
def bounds(p): return p.bounds
def mirror(p):
    x0, _, x1, _ = p.bounds; return xf(p, a=-1, e=x0 + x1)
def rot180(p):
    x0, y0, x1, y1 = p.bounds; return xf(p, a=-1, d=-1, e=x0 + x1, f=y0 + y1)
def scale(p, s, cx, cy, sy=None):
    """co giãn quanh tâm hộp hình, đặt tâm mới ở (cx, cy)"""
    sy = s if sy is None else sy
    x0, y0, x1, y1 = p.bounds; ox, oy = (x0 + x1) / 2, (y0 + y1) / 2
    return xf(p, a=s, d=sy, e=cx - s * ox, f=cy - sy * oy)
def rotated_bar(cx, cy, length, thick, deg):
    import math
    t = math.radians(deg); c, s = math.cos(t), math.sin(t)
    return xf(rect(-length / 2, -thick / 2, length / 2, thick / 2), a=c, b=s, c=-s, d=c, e=cx, f=cy)


# ---------------- nối với build.py ----------------
FT = {'NONZERO': pathops.FillType.WINDING, 'EVENODD': pathops.FillType.EVEN_ODD}

def from_draft(d):
    """glyph đã dựng (toạ độ Figma) → Path y-lên, mép trái thân = 0"""
    x0 = d.body[0]; m = lambda q: (q[0] - x0, d.base_y - q[1]); acc = Path()
    for sh in d.shapes:
        p = Path(); p.fillType = FT[sh.wind]; pen = p.getPen()
        for c in sh.contours:
            for seg in c:
                if seg[0] == 'M': pen.moveTo(m(seg[1]))
                elif seg[0] == 'L': pen.lineTo(m(seg[1]))
                elif seg[0] == 'Q': pen.qCurveTo(m(seg[1]), m(seg[2]))
                else: pen.curveTo(*map(m, seg[1:]))
            pen.closePath()
        acc = union(acc, pathops.simplify(p, fix_winding=True))
    return acc

def to_shape(p, base_y):
    """Path y-lên → G.Shape toạ độ Figma (đường chân = base_y)"""
    cs, cur = [], None; m = lambda q: (q[0], base_y - q[1])
    for verb, pts in p.segments:
        if verb == 'moveTo': cur = [('M', m(pts[0]))]
        elif verb == 'lineTo': cur.append(('L', m(pts[0])))
        elif verb == 'curveTo': cur.append(('C',) + tuple(map(m, pts)))
        elif verb == 'qCurveTo':
            for i in range(len(pts) - 1):              # chuỗi quad có điểm ngầm
                end = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
                cur.append(('Q', m(pts[i]), m(end)))
        elif verb == 'closePath': cs.append(cur); cur = None
    return G.Shape('NONZERO', cs)


# ---------------- bảng dựng ----------------
def make(B):
    """→ (drafts: ký tự → Draft, case: tên .case → (ký tự gốc, độ nâng px), calt: các ký tự dùng calt)"""
    src = lambda ch: from_draft(B.base_draft(ch))
    two, S, c, eight, C, f, Y, T, M, R, s = map(src, ['2', 'S', 'c', '8', 'C', 'f', 'Y', 'T', 'M', 'R', 's'])

    g = {}
    period = rect(0, 0, DOT, DOT)
    comma = union(period, poly((14, 0), (56, 0), (34, -44), (-8, -44)))
    xdot = rect(0, XH - DOT, DOT, XH)                                   # chấm trên ở x-height
    g['.'] = period
    g[','] = comma
    g[':'] = union(period, xdot)
    g[';'] = union(comma, xdot)
    g['…'] = union(*(move(period, k * (DOT + 32)) for k in range(3)))
    g['!'] = union(period, rect(0, DOT + 32, ST, CAP))
    g['¡'] = move(rot180(g['!']), 0, XH - CAP)                          # đỉnh ở x-height, thò xuống dưới
    # ? = vòng + chéo số 2 + thân 56 + chấm — cùng đầu nét, cùng vòng với 2
    # R12c (13/12, sửa bậc / khấc ở chỗ nối): giữ nguyên vòng 2 trên y 186 (đầu nét trái); dưới đó chỉ giữ phần chéo
    # nằm bên phải mép trái thân (x ≥ 47) → chéo chạy thẳng vào thân, mép trái thân là một đường đứng liền tới đỉnh chéo,
    # mép phải thân gặp mép dưới chéo thành góc trong. Không cắt ngang (cắt ngang để lại bậc + khấc).
    q = union(inter(two, union(rect(-10, 186, 300, 400), rect(47, DOT + 32, 300, 400))),
              rect(47, DOT + 32, 103, 118), rect(47, 0, 103, DOT))   # đỉnh thân 118: dưới mép trên chéo (124), trên mép dưới (102)
    g['?'] = q
    g['¿'] = move(rot180(q), 0, XH - q.bounds[3])

    # nháy (R12b, designer vẽ 13/12, Figma 2501:8116 / 8118): NÊM — mép phải đứng, mép trái vát vào;
    # Designer vẽ 68 / 48 cao 120. Rút còn 92 (13/12, dài quá) và chỉnh độ dày (13/12): dày TRUNG BÌNH = nét thân 56,
    # đáy = thanh ngang 48 → đầu trên 64. Mép trái vát 16 / 92. Cặp đôi cách nhau 19, đỉnh ở đường chữ hoa.
    QT, QB, QH, QG = 64, 48, 92, 19
    wedge = lambda y1: poly((0, y1), (QT, y1), (QT, y1 - QH), (QT - QB, y1 - QH))
    pair = lambda w: union(w, move(w, QT + QG))
    rq = wedge(CAP)                                                    # ’ ' : nêm nhọn xuống-trái
    lq = rot180(rq)                                                    # ‘ : xoay 180°
    g["'"], g['’'], g['‘'] = rq, rq, lq
    g['"'], g['”'], g['“'] = pair(rq), pair(rq), pair(lq)
    lo = wedge(QH - 44)                                                # ‚ „ : nêm hạ xuống, đáy −44 như dấu phẩy
    g['‚'] = lo; g['„'] = pair(lo)

    # gạch: dày 48, tâm ở giữa x-height (104)
    hy = lambda w: rect(0, XC - BAR / 2, w, XC + BAR / 2)
    g['-'], g['–'], g['—'] = hy(80), hy(150), hy(300)
    g['_'] = rect(0, DESC, 150, DESC + BAR)

    # ngoặc: cao −48 … 284 (tâm 118), nét 56, tay 48
    T0, T1 = -48, CAP + 8
    g['['] = union(rect(0, T0, ST, T1), rect(0, T1 - BAR, 100, T1), rect(0, T0, 100, T0 + BAR))
    W, mid, ry = 92, (T0 + T1) / 2, (T1 - T0) / 2
    ri, rx = ry - BAR, W - ST
    p = Path(); p.moveTo(W, T1)
    p.cubicTo(W - KX * W, T1, 0, mid + KY * ry, 0, mid); p.cubicTo(0, mid - KY * ry, W - KX * W, T0, W, T0)
    p.lineTo(W, T0 + BAR)
    p.cubicTo(W - KX * rx, T0 + BAR, ST, mid - KY * ri, ST, mid); p.cubicTo(ST, mid + KY * ri, W - KX * rx, T1 - BAR, W, T1 - BAR)
    p.close(); g['('] = pathops.simplify(p, fix_winding=True)
    g['{'] = union(rect(36, T0, 92, T1), rect(36, T1 - BAR, 120, T1), rect(36, T0, 120, T0 + BAR),
                   poly((40, mid + 60), (0, mid + 24), (0, mid - 24), (40, mid - 60)))   # mấu nhọn vát 45°
    for a, b in ('[]', '()', '{}'): g[b] = mirror(g[a])

    g['/'] = poly((0, -24), (58, -24), (150, T1), (92, T1))
    g['\\'] = mirror(g['/'])
    g['|'] = rect(0, DESC, ST, T1 + 6)
    g['¦'] = union(rect(0, DESC, ST, 93), rect(0, 125, ST, T1 + 6))

    # toán: trên trục 138 (giữa chữ hoa / số), ngang 48, đứng 56, rộng 150 như số
    hb = lambda y: rect(0, y - BAR / 2, 150, y + BAR / 2)
    g['+'] = union(hb(CC), rect(47, CC - 75, 103, CC + 75))
    g['−'] = hb(CC)
    g['='] = union(hb(CC - 40), hb(CC + 40))
    g['×'] = union(rotated_bar(66, CC, 160, BAR, 45), rotated_bar(66, CC, 160, BAR, -45))
    g['÷'] = union(hb(CC), rect(47, CC + 48, 103, CC + 48 + DOT), rect(47, CC - 48 - DOT, 103, CC - 48))
    g['±'] = union(hb(CC + 24), rect(47, CC + 24 - 66, 103, CC + 24 + 66), rect(0, 0, 150, BAR))
    g['<'] = union(poly((0, CC - 27), (0, CC + 27), (150, CC + 102), (150, CC + 48)),
                   poly((0, CC + 27), (0, CC - 27), (150, CC - 102), (150, CC - 48)))
    g['>'] = mirror(g['<'])
    g['¬'] = union(hb(CC), rect(94, CC - 80, 150, CC + 24))
    g['^'] = poly((0, 156), (45, CAP), (105, CAP), (150, 156), (96, 156), (75, 212), (54, 156))
    g['~'] = scale(from_draft(B.Draft(B.shapes_of(['2496:2083']), 0, (0, 0))), 1.9, 75, CC)
    gr = from_draft(B.Draft(B.shapes_of(['2496:2077']), 0, (0, 0)))
    g['`'] = move(gr, 0, CAP - gr.bounds[3])                           # dấu huyền chữ hoa, đỉnh ở đường chữ hoa
    g['´'] = mirror(g['`'])
    g['#'] = union(rect(22, 20, 62, 256), rect(94, 20, 134, 256), rect(0, 76, 156, 116), rect(0, 160, 156, 200))
    g['*'] = union(*(rotated_bar(70, CAP - 70, 140, 40, a) for a in (90, 30, 150)))
    g['°'] = ring(0, 180, 92, CAP, 28, 28)
    g['•'] = rect(0, XC - 44, 88, XC + 44)
    g['·'] = rect(0, XC - DOT / 2, DOT, XC + DOT / 2)
    sl = lambda x0, x1: poly((x0, 0), (x0 + 46, 0), (x1, CAP), (x1 - 46, CAP))
    r1, r2 = ring(0, 148, 84, CAP, 28, 30), ring(116, 0, 200, 128, 28, 30)
    g['%'] = union(r1, r2, sl(10, 190))
    g['‰'] = union(r1, r2, ring(216, 0, 300, 128, 28, 30), sl(10, 190))

    # chữ ghép từ chữ có sẵn
    g['$'] = union(S, rect(59, -36, 91, 312))
    g['¢'] = union(c, rect(58, -40, 90, 250))
    g['€'] = union(C, rect(-24, CC - 48, 110, CC - 12), rect(-24, CC + 12, 110, CC + 48))
    g['£'] = union(inter(move(f, 0, -21), rect(-50, 0, 300, 400)), rect(0, 0, 150, BAR))
    g['¥'] = union(Y, rect(14, 40, 142, 76), rect(14, 98, 142, 134))
    d = from_draft(B.d_stroke('đ')); dx0, _, dx1, _ = d.bounds
    g['₫'] = union(d, rect(dx0, -64, dx1, -28))
    # &: vòng trên nhỏ (lòng con nhộng) · chéo \ từ vòng xuống chân phải · chéo / từ vòng xuống bụng dưới
    #    · bụng dưới hở phải (không tay ngang: tay cắt chéo làm rối). Mọi chéo rộng ngang 56 (≈ 48 đo vuông góc).
    g['&'] = union(ring(18, 150, 118, CAP + 3, 30, 30),
                   poly((18, 176), (74, 176), (184, 0), (128, 0)),
                   poly((62, 176), (118, 176), (56, 96), (0, 96)),
                   diff(ring(0, -3, 150, 150, 52, 42), rect(75, 36, 220, 220)))
    g['§'] = union(move(s, 0, CAP - 211), move(s, 0, -62))
    g['¶'] = union(inter(se(0, 136, 200, CAP), rect(0, 0, 100, CAP)), rect(100, -48, 140, CAP), rect(160, -48, 200, CAP),
                   rect(100, CAP - BAR, 200, CAP))
    # R14b ký hiệu có vòng — luật rút từ @ designer vẽ: vòng TRÒN đường kính 282 (−3 … 279), nét 32;
    # chữ bên trong cao 140 (canh giữa vòng), nét đứng 40, nét ngang 32, lòng rộng 38 bo r19 như R3.
    # Không co chữ to (co làm nét mảnh 25–31, lệch hệ nét).
    RV, SV, SH, HI = 141, 40, 32, 140
    big = diff(circle(RV, CC, RV), circle(RV, CC, RV - 32))
    y0 = CC - HI / 2
    def small_c(x0):                                    # c nhỏ: vòng 118 × 140, lòng 38 × 84, khe phải 32 cắt ngang
        o = diff(se(x0, y0, x0 + 118, y0 + HI), capsule(x0 + SV, y0 + SH - 4, x0 + SV + 38, y0 + HI - SH + 4))
        return diff(o, rect(x0 + SV + 19, CC - 16, x0 + 130, CC + 16))
    def small_R(x0):                                    # R nhỏ: thân 40, bụng 76 cao, lòng 38 × 28 (đầu tròn r14), chân chéo
        bowl = union(rect(x0, y0 + 64, x0 + 71, y0 + HI), inter(se(x0 + 30, y0 + 64, x0 + 112, y0 + HI), rect(x0 + 71, 0, 999, 999)))
        cnt = union(rect(x0 + SV, y0 + 88, x0 + 64, y0 + 116), circle(x0 + 64, y0 + 102, 14))
        return union(rect(x0, y0, x0 + SV, y0 + HI), diff(bowl, cnt),
                     poly((x0 + SV, y0 + 70), (x0 + 82, y0 + 70), (x0 + 116, y0), (x0 + 74, y0)))
    g['©'] = union(big, small_c(RV - 59))
    g['®'] = union(big, small_R(RV - 58))
    # ™: T M nhỏ cùng hệ nét (đứng 40, ngang 32), cao 140, đỉnh ở đường chữ hoa
    t0 = CAP - HI
    tT = union(rect(0, CAP - SH, 100, CAP), rect(30, t0, 70, CAP))
    # M nhỏ: rút đúng cấu trúc M designer vẽ (rộng 173: thân 56, V trong sâu 168/276, đáy V phẳng 32 ở 257/276,
    # khấc chân ở 152/276) — thân giữ 40, phần giữa giãn theo tỉ lệ, cao ×140/276. Cách T 18.
    mx, MW = 118, 150
    def fx(x):
        if x <= 56: return mx + x * SV / 56
        if x <= 117: return mx + SV + (x - 56) * (MW - 2 * SV) / 61
        return mx + MW - SV + (x - 117) * SV / 56
    fy = lambda y: CAP - y * HI / 276
    M = [(0, 0), (56, 0), (86.5, 168.359), (117, 0), (173, 0), (173, 276), (117, 276), (121.5, 151.8),
         (102.5, 256.68), (70.5, 256.68), (51.5, 151.8), (56, 276), (0, 276)]
    tM = poly(*[(fx(x), fy(y)) for x, y in M])
    g['™'] = union(tT, tM)
    # ‹ ›: chéo dày 48 (đo vuông góc), tâm ở x-height giữa (104)
    gl = union(poly((0, XC - 29), (0, XC + 29), (84, XC + 85), (84, XC + 27)),
               poly((0, XC + 29), (0, XC - 29), (84, XC - 85), (84, XC - 27)))
    g['‹'] = gl; g['›'] = mirror(gl)
    g['«'] = union(gl, move(gl, 100)); g['»'] = mirror(g['«'])

    # ký hiệu designer đã vẽ: lấy nguyên hình (thay bản dựng theo luật ở trên)
    for ch, ids in B.FIGMA_SYM.items():
        g[ch] = from_draft(B.Draft(B.shapes_of(ids), B.ROW1_BASE, (0, 0)))
    q = g['?']; g['¿'] = move(rot180(q), 0, XH - q.bounds[3])          # ¿ = ? designer xoay 180°, đỉnh ở x-height

    # lề (px): mặc định 10 / 10
    SBX = {'(': (10, 4), ')': (4, 10), '[': (10, 4), ']': (4, 10), '{': (8, 4), '}': (4, 8),
           '/': (2, 2), '\\': (2, 2), '-': (6, 6), '–': (4, 4), '—': (4, 4), '_': (0, 0),
           '‹': (6, 6), '›': (6, 6), '«': (6, 6), '»': (6, 6), '%': (6, 6), '‰': (6, 6), '*': (6, 6),
           '$': (7, 7), '¢': (7, 7), '€': (4, 7), '£': (7, 7), '¥': (3, 3), '₫': (7, 10), '#': (6, 6),
           '+': (8, 8), '−': (8, 8), '=': (8, 8), '×': (8, 8), '÷': (8, 8), '±': (8, 8), '<': (8, 8), '>': (8, 8),
           '¬': (8, 8), '^': (6, 6), '~': (8, 8), '@': (8, 8), '©': (8, 8), '®': (8, 8), '"': (8, 8), "'": (8, 8),
           '‘': (8, 8), '’': (8, 8), '“': (8, 8), '”': (8, 8), '&': (7, 4), '¶': (8, 8), '§': (7, 7)}
    drafts = {ch: B.Draft([to_shape(p, B.ROW1_BASE)], B.ROW1_BASE, SBX.get(ch, (10, 10))) for ch, p in g.items()}

    # R15 bản chữ hoa: (độ nâng px). Dấu canh x-height nâng 34 (về tâm chữ hoa 138), ngoặc nâng 20,
    # ¡ ¿ nâng cho nằm trọn trên đường chân, @ nâng 40.
    CASE = {':': CASE_X, ';': CASE_X, '-': CASE_X, '–': CASE_X, '—': CASE_X, '·': CASE_X, '•': CASE_X,
            '‹': CASE_X, '›': CASE_X, '«': CASE_X, '»': CASE_X,
            '(': CASE_B, ')': CASE_B, '[': CASE_B, ']': CASE_B, '{': CASE_B, '}': CASE_B, '/': CASE_B, '\\': CASE_B,
            '|': CASE_B + 12, '¦': CASE_B + 12,
            '¡': CAP - XH, '¿': q.bounds[3] - XH}      # @ designer vẽ cao bằng chữ hoa: không cần .case
    case = {}
    for ch, dy in CASE.items():
        case[ch] = (B.Draft([to_shape(move(g[ch], 0, dy), B.ROW1_BASE)], B.ROW1_BASE, drafts[ch].sb), dy)
    CALT = [ch for ch in CASE if ch not in '¡¿']        # ¡ ¿ chỉ đổi khi bật `case` (đứng đầu câu thường)
    return drafts, case, CALT
