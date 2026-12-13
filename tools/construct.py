"""TUDO — R21: dựng lại chữ theo luật có tham số (cách của Dinh Tuong: mỗi weight vẽ lại từ phép dựng,
không gọt từ Bold).

Phép dựng đọc từ cây Figma (frame 2516:10349, Bold 700). Mọi số đo của Bold suy từ một bảng nét:
  thân V = 56 px · thanh / nóc-đáy vòng B = 48 · thanh e E = 36 · lòng = viên thuốc bán kính đầy
  vòng = elip (kx 0.819 / 0.845, ky 0.540) LOẠI TRỪ viên thuốc thụt vào V hai bên, B trên dưới
  khấc = mảnh thân rộng 41 (0.73 V), đầu vát: 32 (0.57 V) ở đường kẻ → 41 sau 26.1 (0.47 V)
Weight khác: mọi nét t → F(t) = t·(thân/140)^√(t/140) (u; R21a); ĐƯỜNG TÂM nét đứng yên, nên chữ hẹp
lại đúng phần nét mất đi (bề rộng = 94 + V cho chữ hai thân); cạnh trên đường kẻ (chân, x-height, cap,
overshoot) đứng yên; khe hở (khoảng mở e 24 px) giữ nguyên.
Toạ độ: px Figma, y xuống, gốc = góc trên-trái hộp Bold của chữ.
"""
import math
import pathops
import tree as T

K = 2.5
STEMS = {300: 70, 400: 87, 500: 105, 600: 122, 700: 140}   # thân (u) theo weight — R19


class P:
    """bảng nét của một weight (px)"""
    def __init__(self, wght):
        self.w = wght; self.s = STEMS[wght]

    def F(self, tpx):
        t = tpx * K; r = self.s / 140.0                  # R21a: nét mảnh mỏng chậm hơn thân, luôn đơn điệu
        return t * r ** math.sqrt(min(t, 140.0) / 140.0) / K

    @property
    def V(self): return self.F(56)
    @property
    def B(self): return self.F(48)
    @property
    def E(self): return self.F(36)
    @property
    def d(self): return (56 - self.V) / 2          # mỗi đường tâm dời vào bấy nhiêu so với mép trái
    def k(self): return self.V / 56                # tỉ lệ cho chi tiết khấc


# ---------- hình cơ bản ----------
def ellipse(x0, y0, x1, y1, kx=0.8187, ky=0.5404):
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    return [('M', (cx, y0)),
            ('C', (cx + kx * rx, y0), (x1, cy - ky * ry), (x1, cy)),
            ('C', (x1, cy + ky * ry), (cx + kx * rx, y1), (cx, y1)),
            ('C', (cx - kx * rx, y1), (x0, cy + ky * ry), (x0, cy)),
            ('C', (x0, cy - ky * ry), (cx - kx * rx, y0), (cx, y0))]


def rect(x0, y0, x1, y1, r=0):
    return T.rect_contour(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), (r, r, r, r))


def poly(*pts):
    return [('M', pts[0])] + [('L', p) for p in pts[1:]] + [('L', pts[0])]


def path(*cs):
    return T.to_path(list(cs))


def U(*ps): return T.combine(list(ps), 'UNION')
def D(a, *bs): return T.combine([a] + list(bs), 'SUBTRACT')
def X(a, b): return T.combine([a, b], 'EXCLUDE')


def ring(x0, y0, x1, y1, P, kx=0.8187, side=None):
    """vòng: elip loại trừ viên thuốc; side = (trái, phải) độ dày cạnh (mặc định V)"""
    l, r = side or (P.V, P.V)
    return X(path(ellipse(x0, y0, x1, y1, kx)), path(rect(x0 + l, y0 + P.B, x1 - r, y1 - P.B, 60)))


def notch(P, x_out, y_zone, inward, down):
    """mảnh khấc: dải thân rộng 0.73 V áp mép ngoài x_out, đầu chạm đường kẻ y_zone, dài 126 về phía 'down'
    (+1 xuống / −1 lên); đầu vát: 0.57 V ở đường kẻ → 0.73 V sau 0.47 V. inward = +1 nếu thân nằm bên phải x_out."""
    k = P.k(); w, w0, c = 41 * k, 32 * k, 26.1 * k
    xo = x_out; xi = lambda a: x_out + inward * a
    y1 = y_zone + down * 126
    return path(poly((xo, y_zone), (xi(w0), y_zone), (xi(w), y_zone + down * c), (xi(w), y1), (xo, y1)))


# ---------- chữ ----------
def g_H(P):
    V, W = P.V, 88 + P.V
    yc = 132
    return U(path(rect(0, 0, V, 276)), path(rect(W - V, 0, W, 276)),
             path(rect(V / 2, yc - P.B / 2, W - V / 2, yc + P.B / 2)))


def g_O(P):
    W = 94 + P.V
    return ring(0, 0, W, 282, P)


def g_o(P):
    W = 94 + P.V
    return X(path(ellipse(0, 0, W, 214, kx=0.6853)), path(rect(P.V, P.B, W - P.V, 214 - P.B, 60)))


def g_n(P):
    V, W = P.V, 94 + P.V
    xl = 20 * P.k()                                       # elip vòm: cạnh trái chìm trong thân (20 px ở Bold)
    arch = D(ring(xl, 0, W, 214, P, kx=0.8446, side=(V - xl, V)), path(rect(-20, 107, W + 20, 230)))
    return U(arch, path(rect(0, 53, V, 211)), notch(P, 0, 3, +1, +1), path(rect(W - V, 107, W, 211)))


def g_a(P):
    V, W = P.V, 94 + P.V
    xr = W - 20 * P.k()
    bowl = ring(0, 0, xr, 214, P, kx=0.8446, side=(V, V - (W - xr)))
    return U(bowl, notch(P, W, 211, -1, -1), notch(P, W, 3, -1, +1))


def g_e(P):
    V, W = P.V, 94 + P.V
    yb = 104 + P.E / 2                                    # mép dưới thanh (tâm thanh 104 cố định)
    body = D(ring(0, 0, W, 214, P), path(rect(W - V - 11, yb, W + 40, yb + 24)))
    return U(body, path(rect(V - 1, yb - P.E, W - 1, yb)), path(rect(V - 1, yb - 13 * P.k(), W, yb)))


def g_k(P):
    V = P.V; d = P.d
    dirx = (157 - 91) / (150 - 68)                        # tay: dx / dy (đi xuống trái)
    aw = 50 * P.F(50 * 0.779) / (50 * 0.779)              # bề ngang tay (vuông góc 0.779·ngang)
    xc = 132 - d                                          # tâm tay ở x-height (y 68)
    xa_l, xa_r = xc - aw / 2, xc + aw / 2
    jc, jh = 166, 32 * P.B / 48                           # khối nối: tâm y 166, cao 32 ở Bold
    j0, j1 = jc - jh / 2, jc + jh / 2
    # mép trái tay gặp mép phải thân
    yl = 68 + (xa_l - V) / dirx
    xr_j = xa_r - dirx * (j0 - 68)                        # mép phải tay chạm nóc khối nối
    arm = path(poly((xa_l, 68), (xa_r, 68), (xr_j, j0), (V - 1, j0), (V - 1, yl + 1), (V, yl)))
    # chân: đường tâm ở chân chữ x = 119 − d, dốc 16.5/92 → ngang V
    so, si = (147 - 130.8) / (276 - 183.1), (91 - 74.1) / (276 - 185.3)   # chân hơi thuôn lên
    lc = 119 - d
    xl_b, xr_b = lc - V / 2, lc + V / 2
    ox = lambda y: xr_b - so * (276 - y)                  # mép ngoài chân
    ix = lambda y: xl_b - si * (276 - y)                  # mép trong chân
    yo = j0 + (183.1 - 150) * jh / 32                     # điểm vai ngoài tiếp chân
    rf = 3.3 * jh / 32
    leg = [('M', (xr_j - 0.4, j0)),
           ('C', (xr_j + 19.4 * P.k(), j0), (ox(yo) - 3.4 * P.k(), yo - 19.1 * jh / 32), (ox(yo), yo)),
           ('L', (xr_b, 276)), ('L', (xl_b, 276)), ('L', (ix(j1 + rf), j1 + rf)),
           ('C', (ix(j1 + rf) - 0.4 * rf / 3.3, j1 + rf * 0.42), (ix(j1 + rf) - 2.0 * rf / 3.3, j1),
            (ix(j1 + rf) - 4.0 * rf / 3.3, j1)),
           ('L', (0, j1)), ('L', (0, j0)), ('L', (xr_j - 0.4, j0))]
    return U(path(rect(0, 0, V, 276)), arm, path(leg))


# ---------- chữ nét cong tự do (s, 2): dời từng điểm neo theo nét nó thuộc về ----------
def _u(v):
    L = math.hypot(*v); return (v[0] / L, v[1] / L) if L > 1e-9 else None


def remap(contour, off):
    """contour Bold [('M',p),('L',p)|('C',c1,c2,p)...] (khép kín: điểm cuối = điểm đầu), off[i] = vector dời của
    điểm neo i (neo i = điểm cuối của đoạn i; neo 0 = M). Tay nắm co giãn theo dây cung của đoạn; chỗ nối trơn ở
    Bold vẫn trơn (tay nắm xoay theo cạnh thẳng kề, hoặc theo phân giác)."""
    n = len(contour)
    A = [s[-1] for s in contour]
    NA = [(A[i][0] + off[i][0], A[i][1] + off[i][1]) for i in range(n)]
    segs = []
    for i in range(1, n):
        s = contour[i]
        if s[0] == 'L': segs.append(['L', NA[i]]); continue
        a0, a1, b0, b1 = A[i - 1], A[i], NA[i - 1], NA[i]
        dx0, dy0 = a1[0] - a0[0], a1[1] - a0[1]; dx1, dy1 = b1[0] - b0[0], b1[1] - b0[1]
        sx = dx1 / dx0 if abs(dx0) > 0.5 else 1.0; sy = dy1 / dy0 if abs(dy0) > 0.5 else 1.0
        sx = min(max(sx, 0.3), 3.0); sy = min(max(sy, 0.3), 3.0)
        segs.append(['C', (b0[0] + (s[1][0] - a0[0]) * sx, b0[1] + (s[1][1] - a0[1]) * sy),
                     (b1[0] + (s[2][0] - a1[0]) * sx, b1[1] + (s[2][1] - a1[1]) * sy), b1])
    m = len(segs)                                         # segs[j] = đoạn j+1, kết thúc ở neo j+1
    def tin(j, new):                                      # tiếp tuyến tới cuối đoạn j (j: chỉ số trong segs)
        s = segs[j] if new else contour[j + 1]; p0 = (NA if new else A)[j]; e = s[-1]
        if s[0] == 'L' or math.dist(s[2], e) < 1e-6: return _u((e[0] - p0[0], e[1] - p0[1]))
        return _u((e[0] - s[2][0], e[1] - s[2][1]))
    def tout(j, new):
        s = segs[j] if new else contour[j + 1]; p0 = (NA if new else A)[j]
        if s[0] == 'L' or math.dist(s[1], p0) < 1e-6: return _u((s[-1][0] - p0[0], s[-1][1] - p0[1]))
        return _u((s[1][0] - p0[0], s[1][1] - p0[1]))
    for j in range(m):
        k = (j + 1) % m
        a, b = tin(j, False), tout(k, False)
        if not a or not b or a[0] * b[0] + a[1] * b[1] < 0.9995: continue     # góc chủ ý: để nguyên
        e = segs[j][-1]
        if segs[j][0] == 'L' and segs[k][0] == 'C': d = tin(j, True)
        elif segs[k][0] == 'L' and segs[j][0] == 'C': d = tout(k, True)
        elif segs[j][0] == 'C' and segs[k][0] == 'C': d = _u(tuple(x + y for x, y in zip(tin(j, True), tout(k, True))))
        else: continue
        if segs[j][0] == 'C':
            L = math.dist(segs[j][2], e); segs[j][2] = (e[0] - d[0] * L, e[1] - d[1] * L)
        if segs[k][0] == 'C':
            L = math.dist(segs[k][1], e); segs[k][1] = (e[0] + d[0] * L, e[1] + d[1] * L)
    return [('M', NA[0])] + [tuple(s) for s in segs]


def _lerp(a, b, f): return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
def _add(*vs): return (sum(v[0] for v in vs), sum(v[1] for v in vs))
def _mul(v, k): return (v[0] * k, v[1] * k)


S_BOLD = [('M', (130.3, 112.3)), ('C', (143.3, 122.2), (147.0, 138.1), (147.0, 154.5)),
          ('C', (147.0, 188.5), (116.1, 214.0), (74.8, 214.0)), ('C', (26.3, 214.0), (2.5, 180.3), (0.0, 139.0)),
          ('L', (55.8, 139.0)), ('L', (55.8, 147.0)), ('C', (55.8, 157.5), (64.3, 166.0), (74.8, 166.0)),
          ('C', (85.3, 166.0), (93.8, 157.5), (93.8, 147.0)), ('C', (93.8, 127.4), (79.5, 126.8), (60.7, 121.2)),
          ('C', (49.0, 117.6), (36.5, 112.9), (27.2, 107.0)), ('C', (24.9, 105.5), (22.3, 103.7), (19.8, 101.7)),
          ('C', (7.0, 91.7), (3.3, 76.0), (3.3, 59.8)), ('C', (3.3, 26.0), (33.6, 0.0), (75.0, 0.0)),
          ('C', (123.5, 0.0), (147.2, 33.7), (149.8, 75.0)), ('L', (94.0, 75.0)), ('L', (94.0, 67.0)),
          ('C', (94.0, 56.5), (85.5, 48.0), (75.0, 48.0)), ('C', (64.5, 48.0), (56.0, 56.5), (56.0, 67.0)),
          ('C', (56.0, 86.6), (70.3, 87.2), (89.1, 92.8)), ('C', (100.9, 96.4), (113.5, 101.1), (122.9, 107.0)),
          ('C', (125.3, 108.5), (127.8, 110.3), (130.3, 112.3))]
S_SPINE = 37.2                                           # độ dày sống s (vuông góc), Bold
S_N = (-0.387, 0.922)                                    # pháp tuyến từ mép trên sống xuống mép dưới


def g_s(P):
    d, dl = P.d, lambda t: (t - P.F(t)) / 2
    hB = 48 - P.B
    sp_u = _add((-d, 0), _mul(S_N, dl(S_SPINE))); sp_l = _add((-d, 0), _mul(S_N, -dl(S_SPINE)))
    ru = (dl(55.8) + dl(52.7)) / 2; rl = (dl(55.8) + dl(53.2)) / 2      # bán kính lòng tăng
    o = [None] * 21
    o[1] = (-d - dl(53.2), 0); o[2] = (-d, 0); o[3] = (-d + dl(55.8), 0); o[4] = (-d - dl(55.8), 0)
    o[5] = (-d - dl(55.8), hB - rl); o[6] = (-d + (dl(53.2) - dl(55.8)) / 2, hB); o[7] = (-d + dl(53.2), hB - rl)
    o[8] = sp_l; o[9] = sp_l; o[11] = (-d + dl(52.7), 0); o[10] = _lerp(o[9], o[11], 0.25)
    o[12] = (-d, 0); o[13] = (-d - dl(55.8), 0); o[14] = (-d + dl(55.8), 0); o[15] = (-d + dl(55.8), -hB + ru)
    o[16] = (-d + (dl(55.8) - dl(52.7)) / 2, -hB); o[17] = (-d - dl(52.7), -hB + ru)
    o[18] = sp_u; o[19] = sp_u; o[20] = _lerp(o[19], o[1], 0.25); o[0] = o[20]
    return path(remap(S_BOLD, o))


TWO_BOLD = [('M', (75.0, 0.0)), ('C', (112.5, 0.0), (150.0, 16.8), (150.0, 93.0)),
            ('C', (150.0, 120.9), (137.8, 147.4), (116.5, 165.5)), ('L', (63.0, 211.0)),
            ('C', (58.6, 214.8), (56.0, 220.4), (56.0, 226.2)), ('L', (56.0, 231.0)), ('L', (148.0, 231.0)),
            ('L', (148.0, 279.0)), ('L', (0.0, 279.0)), ('L', (0.0, 227.3)),
            ('C', (0.0, 206.8), (9.0, 187.3), (24.6, 174.0)), ('L', (79.9, 127.0)),
            ('C', (88.9, 119.4), (94.0, 108.2), (94.0, 96.5)), ('L', (94.0, 67.0)),
            ('C', (94.0, 56.5), (85.5, 48.0), (75.0, 48.0)), ('C', (64.5, 48.0), (56.0, 56.5), (56.0, 67.0)),
            ('L', (56.0, 93.0)), ('L', (0.0, 93.0)), ('C', (0.0, 16.8), (37.5, 0.0), (75.0, 0.0))]
TWO_DIAG = 53.0
TWO_N = (0.648, 0.762)                                   # pháp tuyến từ mép trên-trái chéo sang mép dưới-phải


def g_2(P):
    d, dl = P.d, lambda t: (t - P.F(t)) / 2
    hB = 48 - P.B
    du = _add((-d, 0), _mul(TWO_N, dl(TWO_DIAG))); dd = _add((-d, 0), _mul(TWO_N, -dl(TWO_DIAG)))
    o = [None] * 19
    o[0] = o[18] = (-d, 0); o[1] = (-2 * d, 0); o[2] = o[3] = dd; o[4] = (-2 * d, 0); o[5] = o[6] = (-2 * d, hB)
    o[7] = (-2 * d, 0); o[8] = o[9] = (0, 0); o[10] = o[11] = du; o[12] = (0, 0); o[13] = (0, -hB + d)
    o[14] = (-d, -hB); o[15] = (-2 * d, -hB + d); o[16] = (-2 * d, 0); o[17] = (0, 0)
    return path(remap(TWO_BOLD, o))


GLYPHS = {'H': g_H, 'O': g_O, 'o': g_o, 'n': g_n, 'a': g_a, 'e': g_e, 'k': g_k, 's': g_s, '2': g_2}
