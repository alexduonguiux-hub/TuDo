"""R22 — bộ glyph đầy đủ của một weight, dựng từ construct.py (R21).

Mỗi glyph: Glyph(path, body, sb) — path trong toạ độ chữ hoa (px Figma, y xuống: 0 = đường chữ hoa,
276 = đường chân, 65 = đỉnh vượt x-height), body = (x0, x1) thân chữ gốc (dấu được phép thò ra ngoài),
sb = lề trái / phải (px). Đổi sang đơn vị font: x = (x − x0 + lề trái) · 2.5, y = (276 − y) · 2.5.

Luật đặt dấu (R22a, đo trên khung 2516:10349 và bản Bold đã duyệt):
  • dấu trên chữ hoa: đáy dấu cách đường chữ hoa 9 (4 của khung + 5 nâng theo R9g)
  • dấu trên chữ thường: đáy dấu cách đỉnh vượt x-height 4 (đúng khung)
  • dấu thanh đơn canh giữa thân; tổ hợp: canh dấu mũ / trăng vào giữa thân, dấu thanh giữ vị trí như MARK_COMBO
  • dấu nặng: đỉnh cách đường chân 16, canh giữa thân; ỵ: mép trái dấu = mép phải y − 31
  • móc ơ ư: construct.horn_place (R21t)
"""
import math, unicodedata
import pathops
from fontTools.pens.areaPen import AreaPen
import construct as C

CAPY, BASE, LCY = 0, 276, 65              # đường chữ hoa · đường chân · đỉnh vượt x-height (toạ độ chữ hoa)
CAP_GAP, LC_GAP = 13, 8                   # R22a + R22h (+4 px, designer 13/12)


def gap(cap, mark=None):
    """khe dấu–chữ: Display một số cho mọi dấu (R22h); Sans theo từng dấu (R23, khung 2541:14824)"""
    if C.STYLE == 'sans':
        t = C.S_GAP[cap]; return t.get(mark, t[None])
    return CAP_GAP if cap else LC_GAP
DOT_TOP = 16                              # dấu nặng: đỉnh dưới đường chân 16

# ---------- R10: lề (px) — bảng của build.py ----------
S_, R_, D_, O_ = 10, 7, 2.5, 4
SB = dict(A=(D_, D_), B=(S_, R_), C=(R_, 5), D=(S_, R_), E=(S_, 7), F=(S_, 5), G=(R_, 8), H=(S_, S_), I=(S_, S_),
          J=(5, S_), K=(S_, D_), L=(S_, O_), M=(S_, S_), N=(S_, S_), O=(R_, R_), P=(S_, R_), Q=(R_, D_), R=(S_, D_),
          S=(6, 6), T=(3, 3), U=(9, 9), V=(D_, D_), W=(D_, D_), X=(D_, D_), Y=(D_, D_), Z=(O_, O_),
          a=(R_, S_), b=(S_, R_), c=(R_, 5), d=(R_, S_), e=(R_, 5), f=(3, 3), g=(R_, S_), h=(S_, S_), i=(S_, S_),
          j=(-28, S_), k=(S_, D_), l=(S_, S_), m=(S_, S_), n=(S_, S_), o=(R_, R_), p=(S_, R_), q=(R_, S_), r=(S_, 3),
          s=(6, 6), t=(3, 3), u=(S_, S_), v=(D_, D_), w=(D_, D_), x=(D_, D_), y=(D_, D_), z=(O_, O_))
SB['Đ'] = (O_, R_); SB['đ'] = SB['d']
SB.update({'0': (R_, R_), '1': (5, S_), '2': (7, 6), '3': (6, 7), '4': (3, O_), '5': (6, 7), '6': (R_, R_),
           '7': (5, 3), '8': (R_, R_), '9': (R_, R_)})
SBX = {'(': (10, 4), ')': (4, 10), '[': (10, 4), ']': (4, 10), '{': (8, 4), '}': (4, 8),
       '/': (2, 2), '\\': (2, 2), '-': (6, 6), '–': (4, 4), '—': (4, 4), '_': (0, 0),
       '‹': (6, 6), '›': (6, 6), '«': (6, 6), '»': (6, 6), '%': (6, 6), '‰': (6, 6), '*': (6, 6),
       '$': (7, 7), '¢': (7, 7), '€': (4, 7), '£': (7, 7), '¥': (3, 3), '₫': (7, 10), '#': (6, 6),
       '+': (8, 8), '∞': (8, 8), '−': (8, 8), '=': (8, 8), '≠': (8, 8), '×': (8, 8), '÷': (8, 8), '±': (8, 8), '<': (8, 8), '>': (8, 8),
       '←': (8, 8), '→': (8, 8), '↑': (8, 8), '↓': (8, 8), '↔': (8, 8), '↕': (8, 8), '↖': (8, 8), '↗': (8, 8), '↘': (8, 8), '↙': (8, 8),
       '¬': (8, 8), '^': (6, 6), '~': (8, 8), '@': (8, 8), '©': (8, 8), '®': (8, 8), '"': (8, 8), "'": (8, 8),
       '‘': (8, 8), '’': (8, 8), '“': (8, 8), '”': (8, 8), '&': (7, 4), '¶': (8, 8), '§': (7, 7),
       '': (12, 12), '': (12, 12)}

# R15 bản chữ hoa (.case): độ nâng px (dương = lên)
CASE_X, CASE_B = 34, 20
CASE = {':': CASE_X, ';': CASE_X, '-': CASE_X, '–': CASE_X, '—': CASE_X, '·': CASE_X, '•': CASE_X,
        '‹': CASE_X, '›': CASE_X, '«': CASE_X, '»': CASE_X,
        '(': CASE_B, ')': CASE_B, '[': CASE_B, ']': CASE_B, '{': CASE_B, '}': CASE_B, '/': CASE_B, '\\': CASE_B,
        '|': CASE_B + 12, '¦': CASE_B + 12, '¡': None, '¿': None,
        '*': -68}   # R40: * (đỉnh ở đường chữ hoa, tâm 70) hạ 68 → tâm 138 = giữa chữ hoa; chỉ qua case, không calt
CALT = [c for c in CASE if c not in '¡¿*']
LIGA = ['f_f', 'f_t', 't_t', 't_f', 'T_T']
DLIG = {'T_T'}


def drop_slivers(p, amin=2.0):
    """bỏ contour vụn (|diện tích| < amin px²) — mảnh sinh ra khi hai cạnh gần trùng sau boolean"""
    from fontTools.pens.areaPen import AreaPen
    keep = []
    for c in p.contours:
        q = pathops.Path(); pen = q.getPen(); c.draw(pen)
        a = AreaPen(); q.draw(a)
        if abs(a.value) >= amin: keep.append(q)
    if len(keep) == len(list(p.contours)): return p
    out = pathops.Path()
    for q in keep: out.addPath(q)
    return out


class Glyph:
    def __init__(self, path, body=None, sb=(10, 10)):
        path = drop_slivers(path)
        self.path = path
        b = path.bounds if len(list(path.contours)) else (0, 0, 0, 0)
        self.body = body if body is not None else (b[0], b[2])
        self.sb = sb


# ---------- hình học ----------
def sh(p, dx=0, dy=0): return C._shift(p, dx, dy)
def U(*ps): return C.U(*ps)
def D(a, *bs): return C.D(a, *bs)
def I(a, b): return C.T.combine([a, b], 'INTERSECT')
def R(x0, y0, x1, y1): return C.path(C.rect(x0, y0, x1, y1))
def poly(*pts): return C.path(C.poly(*pts))
def bounds(p): return p.bounds


def bez(*ops):
    p = pathops.Path(); pen = p.getPen()
    for o in ops:
        if o[0] == 'M': pen.moveTo(o[1])
        elif o[0] == 'L': pen.lineTo(o[1])
        else: pen.curveTo(*o[1:])
    pen.closePath()
    return pathops.simplify(p, fix_winding=True)


# ---------- chữ gốc trong toạ độ chữ hoa ----------
CAP_DY = {'O': -3, 'Q': -3, '2': -3}       # các hàm dựng này đặt đỉnh vượt ở 0 (đúng ra −3)


def base(ch, P):
    if ch in C.CAPS: return sh(C.CAPS[ch](P), 0, CAP_DY.get(ch, 0))
    if ch in C.DIGS: return sh(C.DIGS[ch](P), 0, CAP_DY.get(ch, 0))
    if ch in C.LOWER:
        p = C.LOWER[ch](P)
        return p if ch == 'k' else sh(p, 0, LCY)  # k dựng sẵn ở toạ độ chữ hoa
    raise KeyError(ch)


def dotless_i(P): return sh(C.path(C.rect(0, 3, P.V, 211)), 0, LCY)


def dotless_j(P):
    j = base('j', P)
    return I(j, R(-200, LCY + 3, 400, 400))


# ---------- dấu ----------
def mark_place(key, P, xc, cap):
    """dấu (đơn hoặc tổ hợp) đặt lên thân có tâm xc"""
    if not cap and key + '.lc' in C.MARK_COMBO: key += '.lc'   # R23h: tổ hợp riêng cho chữ thường
    m = C.MARKS[key](P)
    if key in C.MARK_COMBO:
        (_, _, _), (bn, bx, by) = C.MARK_COMBO[key]
        bm = C.MARKS[bn](P).bounds
        cx, bottom = bx + (bm[0] + bm[2]) / 2, by + bm[3]
    else:
        b = m.bounds; cx, bottom = (b[0] + b[2]) / 2, b[3]; bn = key
    target = (CAPY - gap(cap, bn)) if cap else (LCY - gap(cap, bn))
    return sh(m, xc - cx, target - bottom)


def dot_below(P, xc=None, left=None):
    m = C.MARKS['dotbelow'](P); b = m.bounds
    dx = (xc - (b[0] + b[2]) / 2) if left is None else left - b[0]
    return sh(m, dx, BASE + DOT_TOP - b[1])


COMB = {'̀': 'grave', '́': 'acute', '̉': 'hook', '̃': 'tilde', '̣': 'dotbelow', '̂': 'circ', '̆': 'breve', '̛': 'horn'}


def vn_chars():
    out = []
    for b in 'AĂÂEÊIOÔƠUƯYaăâeêioôơuưy':
        for t in ('', '̀', '́', '̉', '̃', '̣'):
            c = unicodedata.normalize('NFC', unicodedata.normalize('NFD', b) + t)
            if len(c) == 1 and c not in out: out.append(c)
    return out


def compose(ch, P, G):
    nfd = unicodedata.normalize('NFD', ch); b, marks = nfd[0], [COMB[m] for m in nfd[1:]]
    cap = b.isupper()
    above = [m for m in marks if m not in ('dotbelow', 'horn')]
    g = G[b]
    p = dotless_i(P) if (b == 'i' and above) else g.path
    x0, x1 = g.body; xc = (x0 + x1) / 2
    parts = [p]
    if 'horn' in marks:
        raw = C.CAPS[b](P) if cap else C.LOWER[b](P)          # horn_place đo theo toạ độ của hàm dựng
        dx, dy = C.horn_place(b, P, raw)
        parts.append(sh(C.MARKS['horn'](P), dx, dy + (0 if cap else LCY)))
    mod = next((m for m in marks if m in ('circ', 'breve')), None)
    tone = next((m for m in marks if m in ('grave', 'acute', 'hook', 'tilde')), None)
    key = '+'.join(x for x in (mod, tone) if x)
    if key: parts.append(mark_clear_horn(mark_place(key, P, xc, cap), parts[1] if 'horn' in marks else None, cap, tone))
    if 'dotbelow' in marks:
        if b == 'y': parts.append(dot_below(P, left=g.path.bounds[2] - 31))
        else: parts.append(dot_below(P, xc=xc))
    q = U(*parts)
    body = (x0, max(x1, q.bounds[2])) if 'horn' in marks else g.body   # râu tính vào bề rộng (R9h)
    sb = open_sb(g.sb, body, [m for m in parts[1:]] if 'horn' not in marks else parts[2:])
    return Glyph(q, body, sb)



def mark_clear_horn(m, hn, cap, tone):
    """R22k (18/12: Ỡ dấu ngã dính râu ơ): dấu thanh cách râu ít nhất bằng khe dấu–chữ của chính dấu đó;
    thiếu thì nâng dấu lên đúng phần thiếu (giữ vị trí ngang)."""
    if hn is None: return m
    import tucap as TC
    need = gap(cap, tone)
    for _ in range(4):
        g = TC._gap(m, hn)
        if g >= need - 0.05: break
        m = sh(m, 0, -(need - g + 0.1))
    return m

MARK_OVER = 11.8          # R14 (R23: 11.8 để làm tròn không vượt 30 u): dấu được thò ra ngoài lề tối đa 12 px (30 u)


def open_sb(sb, body, marks):
    """R14: chữ hẹp mang dấu rộng (Î Ī Ĵ ì ĩ ở weight nhẹ) — mở lề cho dấu không lấn quá MARK_OVER"""
    if not marks: return sb
    x0 = min(m.bounds[0] for m in marks); x1 = max(m.bounds[2] for m in marks)
    l, r = sb
    l = max(l, (body[0] - x0) - MARK_OVER); r = max(r, (x1 - body[1]) - MARK_OVER)
    return (l, r)


# ---------- R17 Latin mở rộng (dựng lại theo bảng nét) ----------
def latin(P, G):
    out = {}
    V, E, d = P.V, P.E, P.d
    MT = C.S_MK * P.F(27) if C.STYLE == 'sans' else P.F(17)     # R23: ngang / dblac cùng nét dấu Sans
    circ = C.MARKS['circ'](P); cb = circ.bounds; W = cb[2] - cb[0]
    DOT = P.F(36)

    def at(p, cap, nm=None):                          # đặt đáy dấu lên đường đáy dấu, tâm x = 0
        b = p.bounds
        return sh(p, -(b[0] + b[2]) / 2, ((CAPY - gap(cap, nm)) if cap else (LCY - gap(cap, nm))) - b[3])

    M = {}
    for cap in (True, False):
        for nm in ('grave', 'acute', 'hook', 'tilde', 'circ', 'breve'):
            M[nm, cap] = at(C.MARKS[nm](P), cap, nm)
        M['caron', cap] = at(C._xf(circ, d=-1, f=cb[1] + cb[3]), cap)
        M['macron', cap] = at(R(-W / 2, 0, W / 2, MT), cap)
        M['dier', cap] = at(U(R(-8 - DOT, 0, -8, DOT), R(8, 0, 8 + DOT, DOT)), cap)
        ring = C.X(C.path(C.ellipse(-28, 0, 28, 52, 0.5523, 0.5523)),
                   C.path(C.ellipse(-28 + P.F(18), P.F(17), 28 - P.F(18), 52 - P.F(17), 0.5523, 0.5523)))
        M['ring', cap] = at(ring, cap)
        par = lambda x: poly((x, 0), (x, -MT), (x + 28, -MT - 24), (x + 28, -24))
        M['dblac', cap] = at(U(par(-34), par(6)), cap)
        M['dot', cap] = at(R(-V / 2, 0, V / 2, E), cap)
    M['dot', False] = R(-V / 2, LCY - 17 - E, V / 2, LCY - 17)      # ˙ chữ thường = đúng chấm i
    # R17j (designer 18/12: "Ġ các dấu chấm nên giống dấu nặng", "dày và gần thân quá"): chấm trên chữ hoa = dấu nặng
    # lật lên: V × F(17), khe với đường chữ hoa = khe nặng–đường chân (DOT_TOP 16)
    M['dot', True] = R(-V / 2, CAPY - DOT_TOP - P.F(17), V / 2, CAPY - DOT_TOP)


    # R22c: móc dưới dựng từ dấu hỏi + đoạn nối = nối dài đoạn chéo của chính dấu hỏi
    # R22f: móc dưới theo khung cập nhật 2541:14794 (ţ) · 2541:14812 (ų) — dấu hỏi nét 22 xoay ~14,4°
    # để đầu nét cắt đứng, đáy ngang. Toạ độ Bold, gốc (tâm vết cắt | mép phải mực, đường chân);
    # weight khác: từng cặp điểm hai mép nét dời về nhau theo F(22) / 22.
    CED_M = [('M', (-11.552, 64.621)), ('C', (17.395, 64.621), (37.192, 39.905), (6.259, 15.47)), ('L', (15.395, -6.719)),
             ('L', (-15.391, -6.719)), ('L', (-25.322, 20.079)), ('L', (-25.361, 20.136)), ('L', (-7.285, 32.48)),
             ('C', (-2.803, 35.541), (-5.118, 42.704), (-10.726, 42.374)), ('L', (-25.581, 41.497)),
             ('L', (-26.407, 63.745)), ('L', (-11.552, 64.621))]
    OGO_M = [('M', (-14.414, 56.093)), ('C', (-45.234, 56.093), (-64.555, 24.508), (-31.622, -1.508)), ('L', (-4.166, -1.507)),
             ('L', (-20.85, 22.141)), ('C', (-24.802, 28.288), (-21.265, 32.758), (-15.294, 32.406)), ('L', (0.521, 31.473)),
             ('L', (1.401, 55.16)), ('L', (-14.414, 56.093))]
    CED_DX, OGO_OUT = 7.7, 1.4

    def _thin2(cont, pairs, follow, t=22):
        A = [sg[-1] for sg in cont]; off = [(0.0, 0.0)] * len(A); f = P.F(t) / t
        for i, j in pairs:
            v = (A[j][0] - A[i][0], A[j][1] - A[i][1]); k = (1 - f) / 2
            off[i] = (v[0] * k, v[1] * k); off[j] = (-v[0] * k, -v[1] * k)
        for i, j in follow: off[i] = off[j]
        off[-1] = off[0]
        return C.remap(cont, off)
    HKCc = _thin2(CED_M, [(0, 7), (1, 6), (2, 3), (8, 9)], [(4, 3), (5, 3)])
    HKOc = _thin2(OGO_M, [(0, 4), (1, 2), (5, 6)], [(3, 2)])
    CED_TOP = [(2, 1, False), (3, 4, False)]        # điểm vết cắt, kéo dài theo hai mép nét
    OGO_TOP = [(1, None, True), (2, 3, False)]

    def _hook(cont, tops, e):                       # kéo dài vết cắt lên e px theo đúng hướng hai mép
        c = [list(sg) for sg in cont]
        for i, j, cv in tops:
            p = c[i][-1]; q = c[i][-2] if cv else c[j][-1]
            d = (p[0] - q[0], p[1] - q[1]); k = e / -d[1]
            c[i][-1] = (p[0] + d[0] * k, p[1] + d[1] * k)
        return C.path([tuple(sg) for sg in c])

    def _runs(p):                                   # bounds từng contour
        rs = []
        for cn in p.contours:
            q = pathops.Path(); pen = q.getPen()
            for op, pts in cn.segments:
                getattr(pen, op)(*pts)
            rs.append(q.bounds)
        return rs

    def _area(p):
        a = AreaPen(); p.draw(a); return abs(a.value)

    def fit(cont, tops, x, letter):
        """R22g: móc nối liền vào chữ — vết cắt nằm gọn trong mực (dời ngang nếu lòi khỏi thân),
        rồi kéo dài hai mép lên tới khi cả vết cắt chìm trong chữ (không hở, không khấc)"""
        h = sh(_hook(cont, tops, 0), x, BASE); ty = h.bounds[1]
        row = I(letter, R(-999, ty, 999, ty + 1)).bounds; top = I(h, R(-999, ty, 999, ty + 1)).bounds
        dx = 0
        if top[2] > row[2]: dx = row[2] - top[2]
        if top[0] + dx < row[0]: dx = ((row[0] + row[2]) - (top[0] + top[2])) / 2
        for e in [i * 0.5 for i in range(61)]:
            h = sh(_hook(cont, tops, e), x + dx, BASE); ty = h.bounds[1]
            if _area(D(I(h, R(-999, ty, 999, ty + 1.5)), letter)) < 0.05: break
        g = I(h, U(letter, R(-999, BASE, 999, BASE + 400)))   # không lấn lên trên chân ngoài mực chữ (giữ khấc)
        return U(g, _joint(h, letter))

    def _hull(pts):                                 # bao lồi (monotone chain)
        pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
        if len(pts) < 3: return pts
        def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        lo, up = [], []
        for q in pts:
            while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0: lo.pop()
            lo.append(q)
        for q in reversed(pts):
            while len(up) >= 2 and cr(up[-2], up[-1], q) <= 0: up.pop()
            up.append(q)
        return lo[:-1] + up[:-1]

    def _joint(h, letter, notch=False):
        """R22i: lấp khe nhọn giữa móc và chữ ở chỗ nối (đáy tròn U u, bụng a e …): bao lồi của
        phần móc và phần mực chữ ngay trên nó, trong dải từ đường chân tới đáy mực chữ + 3 px."""
        hb = I(h, R(-999, BASE - 1, 999, BASE + 1)).bounds
        if not hb: return h
        w = hb[2] - hb[0]; m = 0.45 * w
        lb_all = I(letter, R(hb[0] - m, BASE - 12, hb[2] + m, BASE + 60)).bounds
        if not lb_all: return h
        ly = lb_all[3]
        y0 = BASE if notch else BASE - 12          # chữ có khấc chân (u a): giữ khấc, chỉ lấp dưới đường chân
        band = R(-999, y0, 999, ly)
        pts = list(map(tuple, C._flat(I(h, band), 8))) + list(map(tuple, C._flat(I(letter, R(hb[0] - m, y0, hb[2] + m, ly)), 8)))
        hl = _hull(pts)
        if len(hl) < 3: return h
        return I(poly(*hl), band)

    def _sc(seq): return seq[0], seq[1:]

    def CED(cx): return sh(_hook(HKCc, CED_TOP, 0), cx, BASE)   # ¸ / ̧ rời — tâm vết cắt ở cx
    def OGO(rx): return sh(_hook(HKOc, OGO_TOP, 0), rx, BASE)   # ˛ / ̨ rời — đầu nét vượt rx OGO_OUT

    def wedge(qt, qb, qh, ytop):                    # nêm: mép phải đứng, đỉnh ở ytop (y xuống)
        return poly((0, ytop), (qt, ytop), (qt, ytop + qh), (qt - qb, ytop + qh))
    _cs = P.F(36) / V                                 # R22d: phẩy dưới = dấu phẩy `,` (R22b) thu nhỏ, chấm rộng F(36)
    COMMA = C._xf(C._comma(P), a=_cs, d=_cs, e=0, f=-(276 - V) * _cs)   # đỉnh chấm ở y 0, mép trái chấm ở x 0
    COM = lambda cx: sh(COMMA, cx - P.F(36) / 2, BASE + 16)
    APOS = wedge(P.F(40), P.F(30), 58, CAPY)

    def ink(p, y0, y1):
        return I(p, R(-400, y0, 1200, y1)).bounds

    def body(ch):
        g = G[ch]; return g.body, (g.body[0] + g.body[1]) / 2, g.sb

    def accent(ch, b, mark, cap=None, x=None, below=None):
        (x0, x1), xc, sb = body(b)
        if x is None: x = xc
        if cap is None: cap = b.isupper() or b in 'hkldbſ'
        parts = [G[b].path]
        if mark: parts.append(sh(M[mark, cap], x))
        if below is not None: parts.append(below)
        out[ch] = Glyph(U(*parts), (x0, x1), open_sb(sb, (x0, x1), parts[1:2] if mark else []))

    G = dict(G)
    G['ı'] = out['ı'] = Glyph(dotless_i(P), None, SB['i'])
    G['ȷ'] = out['ȷ'] = Glyph(dotless_j(P), G['j'].body, SB['j'])

    T = []
    for b in 'AEIOUaeiouyYWw': T.append((unicodedata.normalize('NFC', b + '̈'), b, 'dier'))
    for b, m in (('AÅ', 'ring'), ('aå', 'ring'), ('UŮ', 'ring'), ('uů', 'ring')): T.append((b[1], b[0], m))
    for b in 'EIOUeiou': T.append((unicodedata.normalize('NFC', b + '̂'), b, 'circ'))
    for b in 'NnAaOo': T.append((unicodedata.normalize('NFC', b + '̃'), b, 'tilde'))
    for b in 'AaEeIiOoUu': T.append((unicodedata.normalize('NFC', b + '̄'), b, 'macron'))
    for b in 'EeGgIiOoUu': T.append((unicodedata.normalize('NFC', b + '̆'), b, 'breve'))
    for b in 'CcEeGgZz': T.append((unicodedata.normalize('NFC', b + '̇'), b, 'dot'))
    T.append(('İ', 'I', 'dot'))
    for b in 'CcDEeNnRrSsTZz': T.append((unicodedata.normalize('NFC', b + '̌'), b, 'caron'))
    for b in 'CcGgHhJSsWwYy': T.append((unicodedata.normalize('NFC', b + '̂'), b, 'circ'))
    for b in 'CcLlNnRrSsZzEIOUeiouYyWw': T.append((unicodedata.normalize('NFC', b + '́'), b, 'acute'))
    for b in 'Ww': T.append((unicodedata.normalize('NFC', b + '̀'), b, 'grave'))
    for b in 'OoUu': T.append((unicodedata.normalize('NFC', b + '̋'), b, 'dblac'))
    seen = set()
    for ch, b, m in T:
        if ch in G or ch in seen or len(ch) != 1: continue
        seen.add(ch)
        bb = {'i': 'ı', 'j': 'ȷ'}.get(b, b)
        if b == 'J': accent(ch, 'J', m, x=G['J'].body[1] - V / 2); continue
        accent(ch, bb, m, cap=b.isupper() or b in 'hl')
    accent('ĵ', 'ȷ', 'circ', cap=False, x=38 + V / 2)

    def stem_c(b):
        if b in 'tT':
            x0, _, x1, _ = ink(G[b].path, 200, 215) if b == 't' else ink(G[b].path, 150, 170)
            return (x0 + x1) / 2
        return body(b)[1]
    # R23 (ZenDS Sans): móc dưới = đường tâm nét F(27), hai đầu cắt bằng (khung 2541:15773 ţ · 2541:15772 ų).
    # Đầu nét trên chìm trong chữ, tâm ở 9 px trên đường chân; x theo cùng mốc với Display:
    # cedilla = tâm mực 40 px chân + 5.46 · ogonek = mép phải mực ở chân − 12.62 (đo trên t, u Bold).
    SW = C.S_MK * P.F(27)                                # R23k
    def S_CEDH(x): return sh(C.stroke(*_sc(C.S_CED), SW), x - C.S_CED[0][0], BASE - 9)
    def S_OGOH(x): return sh(C.stroke(*_sc(C.S_OGO), SW), x - C.S_OGO[0][0], BASE - 9)
    def S_ATTACH(h, letter, notch=False): return U(I(U(letter, h), U(letter, R(-999, BASE, 999, BASE + 400))), _joint(h, letter, notch))   # R22i
    if C.STYLE == 'sans':
        for b in 'CcSsTt':
            ch = unicodedata.normalize('NFC', b + '̧'); (x0, x1), xc, sb = body(b)
            bi = ink(G[b].path, BASE - 40, BASE)
            out[ch] = Glyph(S_ATTACH(S_CEDH((bi[0] + bi[2]) / 2 + 5.46), G[b].path), (x0, x1), sb)
        for b in 'AaEeIiUu':
            ch = unicodedata.normalize('NFC', b + '̨'); (x0, x1), xc, sb = body(b)
            rx = ink(G[b].path, BASE - 6, BASE)[2]
            if b == 'A':
                fx = I(G['A'].path, R((x0 + x1) / 2, BASE - 2, 1000, BASE)).bounds; rx = (fx[0] + fx[2]) / 2 + 9
            out[ch] = Glyph(S_ATTACH(S_OGOH(rx - 12.62), G[b].path, b in 'au'), (x0, x1), sb)
    for b in ('' if C.STYLE == 'sans' else 'CcSsTt'):
        ch = unicodedata.normalize('NFC', b + '̧'); (x0, x1), xc, sb = body(b)
        bi = ink(G[b].path, BASE - 40, BASE)           # tâm vết cắt = tâm mực 40 px chân chữ (khung ţ 2541:14794)
        out[ch] = Glyph(U(G[b].path, fit(HKCc, CED_TOP, (bi[0] + bi[2]) / 2 + CED_DX, G[b].path)), (x0, x1), sb)
    for b in ('' if C.STYLE == 'sans' else 'AaEeIiUu'):
        ch = unicodedata.normalize('NFC', b + '̨'); (x0, x1), xc, sb = body(b)
        rx = ink(G[b].path, BASE - 6, BASE)[2]
        if b == 'A':
            fx = I(G['A'].path, R((x0 + x1) / 2, BASE - 2, 1000, BASE)).bounds; rx = (fx[0] + fx[2]) / 2 + 9
        over = OGO(rx).bounds[2] - x1 - OGO_OUT
        if over > 0: rx -= over                       # đầu nét ogonek không vượt mép phải thân chữ
        og = fit(HKOc, OGO_TOP, rx, G[b].path)
        out[ch] = Glyph(U(G[b].path, og), (x0, x1), sb)
    for b in 'GKLNRSTklnrst':
        ch = unicodedata.normalize('NFC', b + ('̦' if b in 'SsTt' else '̧'))
        x = 28 - d if b == 'r' else stem_c(b)
        accent(ch, b, None, below=COM(x))
    gb = G['g']
    tc = C._xf(COMMA, a=-1, d=-1)                     # phẩy ngược trên ģ: dấu phẩy xoay 180°, chấm canh giữa thân
    tb = tc.bounds
    out['ģ'] = Glyph(U(gb.path, sh(tc, (gb.body[0] + gb.body[1]) / 2 + P.F(36) / 2, LCY - gap(False) - tb[3])), gb.body, gb.sb)
    for ch, b in (('ď', 'd'), ('ľ', 'l'), ('ť', 't'), ('Ľ', 'L')):
        g = G[b]; (x0, x1), xc, sb = body(b)
        sx = {'d': x1, 'l': x1, 't': stem_c('t') + V / 2, 'L': V}[b]
        p = U(g.path, sh(APOS, sx + 14))
        out[ch] = Glyph(p, (x0, p.bounds[2]), (sb[0], 6))

    def put(ch, p, sb): out[ch] = Glyph(p, None, sb)
    A, Ep, O, o, e, a = (G[c].path for c in 'AEOoea')
    # Æ (R29, Figma 2575:17164): chân trái A (dốc 41 / 276, bề ngang 56 Bold) + nóc dày B nối chân → thân E
    # + thanh A (tâm 210, dày B — R17g) + E đặt thân ở 114 − 2d (tay E giữ 66)
    w = C.slant_w(P, 56, 41, 276)
    leg = C.para(BASE, w / 2, CAPY, 41 + w / 2, w)
    sE = 114 - 2 * d
    put('Æ', U(leg, R(41 + w / 2, CAPY, sE + 1, CAPY + P.B), R(w / 2, 210 - P.B / 2, sE + 1, 210 + P.B / 2), sh(Ep, sE)),
        (D_, 5))
    put('Œ', U(I(O, R(-10, -10, 94.5, 300)), sh(Ep, 94)), (R_, 5))
    # R17i (designer 14/12, Figma 2570:16946): æ = e xoay 180° (a móc) + e, e sau dời 94 → hai vòng chồng đúng
    # một nét V; không khấc chân
    ex0, _, ex1, _ = e.bounds
    er = C._xf(e, a=-1, d=-1, e=ex0 + ex1, f=LCY + 279)
    put('æ', U(er, sh(e, 94)), (R_, 5))
    put('œ', U(o, sh(e, 94)), (R_, 5))

    def slash(x0, y0, x1, y1, t):
        L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L * t / 2, (x1 - x0) / L * t / 2
        return poly((x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny))
    Ow, ow = G['O'].body[1], G['o'].body[1]
    out['Ø'] = Glyph(U(O, slash(-6, BASE + 14, Ow + 6, -14, P.F(34))), G['O'].body, (R_, R_))
    out['ø'] = Glyph(U(o, slash(-6, BASE + 14, ow + 6, LCY - 11, P.F(34))), G['o'].body, (R_, R_))
    out['Ł'] = Glyph(U(G['L'].path, C._rbar(V / 2, 146, 100, E, -25)), None, (D_, 4))
    out['ł'] = Glyph(U(G['l'].path, C._rbar(V / 2, 126, 100, E, -25)), None, (D_, D_))
    Hw = G['H'].body[1]
    put('Ħ', U(G['H'].path, R(-14, 62 - E / 2, Hw + 14, 62 + E / 2)), (D_, D_))
    put('ħ', U(G['h'].path, R(-16, 34 - E / 2, V + 44, 34 + E / 2)), (D_, S_))
    tx = stem_c('T')
    put('Ŧ', U(G['T'].path, R(tx - 50, 148 - E / 2, tx + 50, 148 + E / 2)), (3, 3))
    tb_ = I(G['t'].path, R(-50, LCY + 2, 400, LCY + 4)).bounds
    put('ŧ', U(G['t'].path, R(tb_[0], 172 - E / 2, tb_[2], 172 + E / 2)), (3, 3))
    jt = I(base('j', P), R(-200, BASE, 400, 500))
    nw = G['n'].body[1]
    put('ŋ', U(G['n'].path, sh(jt, nw - V - 38)), (S_, S_))
    Nw = G['N'].body[1]
    put('Ŋ', U(G['N'].path, R(Nw - V, 266, Nw, 300), sh(jt, Nw - V - 38)), (S_, S_))
    put('ĸ', I(G['k'].path, R(-10, LCY + 3, 400, BASE + 1)), (S_, D_))
    # R35: bụng P (đáy 176) căn giữa thân: trên 50 / dưới 50
    put('Þ', U(R(0, 0, V, BASE), sh(I(G['P'].path, R(V - 26, -10, 400, 176)), 0, 50)), (S_, R_))
    put('þ', U(G['p'].path, R(0, 0, V, 180)), (S_, R_))
    W_o = ow
    # R53 (2026-12-19, "ð lỗi nét" → "nét không đủ cong, thanh chéo dính vào thân"): nét lên của ð là thành phải
    # bụng mọc tiếp lên rồi uốn cong sang trái (không phải nét xéo thẳng ghép vào vai). Đường tâm: Bézier bậc ba từ
    # tâm thành phải (W_o − V/2, y 172 = xích đạo o), tiếp tuyến đứng, tới đỉnh (0.14 W_o, y 0), tiếp tuyến nghiêng
    # 72° về trái (như Oswald / Roboto Condensed: đầu nét vươn qua phía trên bên trái bụng); dày V ở chân → 0.85 V ở đầu, đầu cắt vuông góc nét. Lòng o giữ nguyên (trừ lòng khỏi nét).
    # Thanh: nghiêng −34° (R53b), dài 0.56 W_o, dày 0.9 E, tâm trên đường tâm nét; nâng dần tới khi cách bụng ≥ 0.5 B Regular.
    geo_o = lambda Q: (0, 0, 94 + Q.V, 214, C.K2(0.6853), C.path(C.rect(Q.V, Q.B, 94, 214 - Q.B, 60)))
    oo, oc = C.fring('o', P, geo_o); ob = o.bounds
    ddx, ddy = ob[0] - oo.bounds[0], ob[1] - oo.bounds[1]; sil, cnt = sh(oo, ddx, ddy), sh(oc, ddx, ddy)
    ys, xs, xe, ye = LCY + 107, W_o - V / 2, 0.14 * W_o, 0.0
    a = math.radians(72); k1, k2 = 0.55 * (ys - ye), 0.40 * (ys - ye)
    P0, P1, P2, P3 = (xs, ys), (xs, ys - k1), (xe + math.sin(a) * k2, ye + math.cos(a) * k2), (xe, ye)
    N = 40; pts_l, pts_r = [], []
    for n in range(N + 1):
        t = n / N; mt = 1 - t
        x = mt**3 * P0[0] + 3 * mt * mt * t * P1[0] + 3 * mt * t * t * P2[0] + t**3 * P3[0]
        y = mt**3 * P0[1] + 3 * mt * mt * t * P1[1] + 3 * mt * t * t * P2[1] + t**3 * P3[1]
        dx = 3 * mt * mt * (P1[0] - P0[0]) + 6 * mt * t * (P2[0] - P1[0]) + 3 * t * t * (P3[0] - P2[0])
        dy = 3 * mt * mt * (P1[1] - P0[1]) + 6 * mt * t * (P2[1] - P1[1]) + 3 * t * t * (P3[1] - P2[1])
        L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L; hw = V * (1 - 0.15 * t) / 2
        pts_l.append((x + nx * hw, y + ny * hw)); pts_r.append((x - nx * hw, y - ny * hw))
        if n == 20: cmid = (x, y)
    stem = D(C.path(C.poly(*(pts_l + pts_r[::-1]))), cnt)
    def cl(yq):                                    # x đường tâm tại y (dò trên mẫu)
        best = min(range(N + 1), key=lambda n: abs((pts_l[n][1] + pts_r[n][1]) / 2 - yq))
        return (pts_l[best][0] + pts_r[best][0]) / 2
    gp_ = 0.5 * C.P(400).B; Lb = 0.56 * W_o; tb = 0.9 * E
    cy = 30.0
    while cy > 6 and I(C._rbar(cl(cy), cy, Lb + 2 * gp_, tb + 2 * gp_, -34), sil).area > 0.5: cy -= 1
    put('ð', U(o, stem, C._rbar(cl(cy), cy, Lb, tb, -34)), (R_, R_))
    out['Ð'] = G['Đ']
    put('Ŀ', U(G['L'].path, R(V + 20, 138 - V / 2, 2 * V + 20, 138 + V / 2)), (S_, 4))
    put('ŀ', U(G['l'].path, R(V + 20, 172 - V / 2, 2 * V + 20, 172 + V / 2)), (S_, S_))
    put('Ĳ', U(G['I'].path, sh(G['J'].path, V + 15)), (S_, S_))
    put('ĳ', U(G['i'].path, sh(G['j'].path, V - 18)), (S_, S_))
    f = G['f'].path
    put('ſ', D(f, R(-50, LCY + 2, 20, LCY + 4 + E), R(76 - 2 * d, LCY + 2, 200, LCY + 4 + E)), (3, 3))
    put('µ', U(G['u'].path, R(0, 200, V, 347)), (S_, S_))
    # R50 (Figma 2641:29): ß thường và ẞ hoa hai hình riêng, dựng từ C.ESZ_* (thay R17h / R49)
    put('ß', C.g_eszett(P), (S_, R_))
    put('ẞ', C.g_Eszett(P), (S_, R_))
    cx, cy = 70, 156
    rr = C.X(C.path(C.ellipse(cx - 50, cy - 50, cx + 50, cy + 50, 0.5523, 0.5523)),
             C.path(C.ellipse(cx - 50 + P.F(26), cy - 50 + P.F(26), cx + 50 - P.F(26), cy + 50 - P.F(26), 0.5523, 0.5523)))
    spokes = [slash(cx + 44 * math.cos(t), cy + 44 * math.sin(t), cx + 70 * math.cos(t), cy + 70 * math.sin(t), P.F(26))
              for t in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4)]
    put('¤', U(rr, *spokes), (8, 8))
    dd = G['đ']; ddb = dd.path.bounds
    put('₫', U(dd.path, R(ddb[0], 322 - E / 2, ddb[2], 322 + E / 2)), (7, 10))

    # R24 Cyrillic (dựng thử theo luật)
    import cyrillic as CY
    GA = {**G, **out}
    cy = CY.build(P, GA, Glyph)
    for ch, b in CY.SAME.items():
        if b in GA: cy[ch] = Glyph(GA[b].path, GA[b].body, GA[b].sb)
    for ch, g in cy.items(): G[ch] = out[ch] = g
    for ch, b, m in CY.ACC: accent(ch, b, m, cap=b.isupper())

    SPACING = {'¨': 'dier', '¯': 'macron', 'ˆ': 'circ', 'ˇ': 'caron', '˘': 'breve', '˙': 'dot', '˚': 'ring', '˜': 'tilde', '˝': 'dblac'}
    for ch, m in SPACING.items(): put(ch, M[m, True], (8, 8))
    ced0, ogo0 = (S_CEDH(0), S_OGOH(10)) if C.STYLE == 'sans' else (CED(0), OGO(24))
    put('¸', I(ced0, R(-60, BASE, 60, 400)), (8, 8)); put('˛', I(ogo0, R(-60, BASE, 60, 400)), (8, 8))
    COMBI = {'̀': M['grave', False], '́': M['acute', False], '̂': M['circ', False], '̃': M['tilde', False],
             '̄': M['macron', False], '̆': M['breve', False], '̇': M['dot', False], '̈': M['dier', False],
             '̉': M['hook', False], '̊': M['ring', False], '̋': M['dblac', False], '̌': M['caron', False],
             '̣': dot_below(P, xc=0), '̦': COM(0), '̧': I(ced0, R(-60, BASE, 60, 400)), '̨': I(ogo0, R(-60, BASE, 60, 400))}
    for ch, p in COMBI.items():
        b = p.bounds; w_ = b[2] - b[0]
        out[ch] = Glyph(p, (b[0], b[2]), (-34 - w_ / 2, 34 - w_ / 2))      # rộng 0, tâm dấu ở −34 px
    return out


def glyphs(wght):
    """→ dict tên-ký tự (ký tự, 'x.case', 'f_t') → Glyph"""
    P = C.P(wght); G = {}
    for ch in list(C.CAPS) + list(C.LOWER) + list(C.DIGS):
        G[ch] = Glyph(base(ch, P), None, SB[ch])
    for ch, f in C.SYMS.items():
        G[ch] = Glyph(f(P), None, SBX.get(ch, (10, 10)))
    for c in vn_chars():
        if c not in G: G[c] = compose(c, P, G)
    G.update(latin(P, G))
    for n in LIGA:
        a, b = n.split('_'); p = C.LIGS[n](P)
        G[n] = Glyph(p if n == 'T_T' else sh(p, 0, LCY), None, (SB[a][0], SB[b][1]))
    # R25 chữ nhỏ / Enclosed / Number Forms / Super-Subscripts: nguồn = bộ glyph dựng ở thân × HEAVY
    if wght in C.WEIGHTS_REAL:
        import figures as FG
        fw = wght + 1; C.STEMS[fw] = C.STEMS[wght] * FG.HEAVY
        G.update(FG.build(P, G, glyphs(fw), Glyph))
    q = G['?'].path.bounds
    for ch, dy in CASE.items():
        g = G[ch]; b = g.path.bounds
        if ch == '¡': dy = b[3] - BASE                 # nằm trọn trên đường chân
        elif ch == '¿': dy = b[1] - q[1]              # đỉnh bằng đỉnh ?
        G[ch + '.case'] = Glyph(sh(g.path, 0, -dy), g.body, g.sb)
    return G
