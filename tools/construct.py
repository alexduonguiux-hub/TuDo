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
import numpy as np
import tree as T

K = 2.5
STEMS = {400: 87, 500: 105, 600: 122, 700: 140}   # thân (u) theo weight — R19
WEIGHTS_REAL = tuple(STEMS)                        # R25: STEMS có thể thêm weight nguồn (chữ nhỏ)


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


P700 = P(700)


# ---------- hình cơ bản ----------
def ellipse(x0, y0, x1, y1, kx=0.8187, ky=0.5404):
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    return [('M', (cx, y0)),
            ('C', (cx + kx * rx, y0), (x1, cy - ky * ry), (x1, cy)),
            ('C', (x1, cy + ky * ry), (cx + kx * rx, y1), (cx, y1)),
            ('C', (cx - kx * rx, y1), (x0, cy + ky * ry), (x0, cy)),
            ('C', (x0, cy - ky * ry), (cx - kx * rx, y0), (cx, y0))]


def rect(x0, y0, x1, y1, r=0, k=None):
    if k is None: return T.rect_contour(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), (r, r, r, r))
    k0 = T.KAPPA; T.KAPPA = k
    try: return T.rect_contour(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), (r, r, r, r))
    finally: T.KAPPA = k0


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


# ---------- R21j: vòng — lòng giữ hình Figma, vòng ngoài chỉnh tay nắm để nét đều theo bảng nét ----------
def ell4(x0, y0, x1, y1, k):
    """elip 4 hệ số tay nắm: k = (kx nửa trên, ky nửa trên, kx nửa dưới, ky nửa dưới)"""
    kxt, kyt, kxb, kyb = k
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    return [('M', (cx, y0)),
            ('C', (cx + kxt * rx, y0), (x1, cy - kyt * ry), (x1, cy)),
            ('C', (x1, cy + kyb * ry), (cx + kxb * rx, y1), (cx, y1)),
            ('C', (cx - kxb * rx, y1), (x0, cy + kyb * ry), (x0, cy)),
            ('C', (x0, cy - kyt * ry), (cx - kxt * rx, y0), (cx, y0))]


def _bz(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3*u*u*t * p1[0] + 3*u*t*t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3*u*u*t * p1[1] + 3*u*t*t * p2[1] + t**3 * p3[1])


def _sample(contour, n=12):
    out = []; p0 = contour[0][1]
    for s in contour[1:]:
        for i in range(n):
            out.append(_bz(p0, s[1], s[2], s[3], i / n) if s[0] == 'C' else
                       (p0[0] + (s[1][0] - p0[0]) * i / n, p0[1] + (s[1][1] - p0[1]) * i / n))
        p0 = s[-1]
    return np.array(out)


def _flat(p, n=48):
    pts = []
    for c in p.contours:
        cur = None
        for op, ps in c.segments:
            if op == 'moveTo': cur = ps[0]; pts.append(cur)
            elif op == 'lineTo':
                for i in range(1, n + 1): pts.append((cur[0] + (ps[0][0] - cur[0]) * i / n, cur[1] + (ps[0][1] - cur[1]) * i / n))
                cur = ps[0]
            elif op == 'curveTo':
                for i in range(1, n + 1): pts.append(_bz(cur, ps[0], ps[1], ps[2], i / n))
                cur = ps[2]
    return np.array(pts)


def _prof(contour, cnt_pts):
    a = _sample(contour)
    return np.sqrt(((a[:, None, :] - cnt_pts[None, :, :]) ** 2).sum(-1)).min(1)


_KFIT = {}


def kfit(key, P, geo):
    """geo(P) -> (x0, y0, x1, y1, k0, lòng). Ở 700 trả k0 (đúng Figma). Weight khác: dò k sao cho độ dày tại mọi
    điểm quanh vòng (khoảng cách tới lòng) = F(độ dày Bold tại điểm đó) — lệch lớn nhất nhỏ nhất."""
    x0, y0, x1, y1, k0, cnt = geo(P)
    if P.w == 700: return k0
    ck = (key, P.w)
    if ck in _KFIT: return _KFIT[ck]
    bx0, by0, bx1, by1, _, bcnt = geo(P700)
    need = np.array([P.F(t) for t in _prof(ell4(bx0, by0, bx1, by1, k0), _flat(bcnt))])
    cp = _flat(cnt)
    def err(k):
        r = np.abs(_prof(ell4(x0, y0, x1, y1, k), cp) - need); h = len(r) // 2
        return float(r[:h].max() + r[h:].max() + r.mean())      # từng nửa (trên / dưới) + trung bình
    k = list(k0); e = err(k); step = 0.04
    while step > 0.001:
        imp = False
        for i in range(4):
            for sg in (step, -step):
                kk = list(k); kk[i] = min(max(kk[i] + sg, 0.3), 1.2); ee = err(kk)
                if ee < e - 1e-6: k, e, imp = kk, ee, True
        if not imp: step /= 2
    _KFIT[ck] = tuple(k)
    return _KFIT[ck]


def hscale(contour, k):
    """nhân độ dài tay nắm: k[2j], k[2j+1] cho tay đầu / tay cuối của đoạn cong thứ j"""
    out = [contour[0]]; p0 = contour[0][1]; j = 0
    for s in contour[1:]:
        if s[0] == 'C':
            a, b = k[2 * j], k[2 * j + 1]; j += 1
            out.append(('C', (p0[0] + (s[1][0] - p0[0]) * a, p0[1] + (s[1][1] - p0[1]) * a),
                        (s[3][0] + (s[2][0] - s[3][0]) * b, s[3][1] + (s[2][1] - s[3][1]) * b), s[3]))
        else: out.append(s)
        p0 = s[-1]
    return out


def hfit(key, P, shape, n):
    """như kfit cho đường ngoài tự do: shape(P, k) -> (đường ngoài, lòng); k = n hệ số tay nắm (Bold: 1)"""
    if P.w == 700: return (1.0,) * n
    ck = (key, P.w)
    if ck in _KFIT: return _KFIT[ck]
    bo, bc = shape(P700, (1.0,) * n)
    need = np.array([P.F(t) for t in _prof(bo, _flat(bc))])
    cp = _flat(shape(P, (1.0,) * n)[1])
    def err(k):
        r = np.abs(_prof(shape(P, k)[0], cp) - need); return float(r.max() + r.mean())
    k = [1.0] * n; e = err(k); step = 0.08
    while step > 0.002:
        imp = False
        for i in range(n):
            for sg in (step, -step):
                kk = list(k); kk[i] = min(max(kk[i] + sg, 0.2), 2.0); ee = err(kk)
                if ee < e - 1e-6: k, e, imp = kk, ee, True
        if not imp: step /= 2
    _KFIT[ck] = tuple(k)
    return _KFIT[ck]


def fring(key, P, geo):
    """vòng đã chỉnh: (đường ngoài, lòng)"""
    x0, y0, x1, y1, _, cnt = geo(P)
    return path(ell4(x0, y0, x1, y1, kfit(key, P, geo))), cnt


def oring(key, P, geo):
    o, c = fring(key, P, geo); return X(o, c)


def K2(kx, ky=0.5404): return (kx, ky, kx, ky)


WIDE = {}            # R45 ZenDS Sans: Δ bề rộng cho chữ dựng có tham số (chéo); rỗng = ZenDS hẹp
def WX(ch): return WIDE.get(ch, 0)


KO = 1.0856   # R37 (Figma 2541:14824): tay nắm ngang vòng ngoài O C G U Q 0 J (R32: 0.9523, trước nữa 0.8187) — vai vuông hơn


def notch(P, x_out, y_zone, inward, down, w=41, w0=32, c=26.1, L=126):
    """mảnh khấc: dải thân rộng 0.73 V áp mép ngoài x_out, đầu chạm đường kẻ y_zone, dài 126 về phía 'down'
    (+1 xuống / −1 lên); đầu vát: 0.57 V ở đường kẻ → 0.73 V sau 0.47 V. inward = +1 nếu thân nằm bên phải x_out."""
    k = P.k(); w, w0, c = w * k, w0 * k, c * k
    xo = x_out; xi = lambda a: x_out + inward * a
    y1 = y_zone + down * L
    return path(poly((xo, y_zone), (xi(w0), y_zone), (xi(w), y_zone + down * c), (xi(w), y1), (xo, y1)))


# ---------- chữ ----------
def g_H(P):
    V, W = P.V, 88 + P.V
    yc = 132
    return U(path(rect(0, 0, V, 276)), path(rect(W - V, 0, W, 276)),
             path(rect(V / 2, yc - P.B / 2, W - V / 2, yc + P.B / 2)))


def g_O(P):
    W = 94 + P.V
    return oring('O', P, lambda P: (0, 0, 94 + P.V, 282, K2(KO), path(rect(P.V, P.B, 94, 282 - P.B, 60))))


def g_o(P):
    W = 94 + P.V
    return oring('o', P, lambda P: (0, 0, 94 + P.V, 214, K2(0.6853), path(rect(P.V, P.B, 94, 214 - P.B, 60))))


def g_n(P):
    V, W = P.V, 94 + P.V
    xl = 20 * P.k()                                       # elip vòm: cạnh trái chìm trong thân (20 px ở Bold)
    arch = D(oring('n', P, lambda P: (20 * P.k(), 0, 94 + P.V, 214, K2(0.8446), path(rect(P.V, P.B, 94, 214 - P.B, 60)))),
             path(rect(-20, 107, W + 20, 230)))
    return U(arch, path(rect(0, 53, V, 211)), notch(P, 0, 3, +1, +1), path(rect(W - V, 107, W, 211)))


def g_a(P):
    V, W = P.V, 94 + P.V
    xr = W - 20 * P.k()
    bowl = oring('a', P, lambda P: (0, 0, 94 + P.V - 20 * P.k(), 214, K2(0.8446), path(rect(P.V, P.B, 94, 214 - P.B, 60))))
    return U(bowl, notch(P, W, 211, -1, -1), notch(P, W, 3, -1, +1))


def g_e(P):
    V, W = P.V, 94 + P.V
    yb = 104 + P.E / 2                                    # mép dưới thanh (tâm thanh 104 cố định)
    body = D(oring('e', P, lambda P: (0, 0, 94 + P.V, 214, K2(0.8187), path(rect(P.V, P.B, 94, 214 - P.B, 60)))),
             path(rect(W - V - 11, yb, W + 40, yb + 24)))
    return U(body, path(rect(V - 1, yb - P.E, W - 1, yb)), path(rect(V - 1, yb - 13 * P.k(), W, yb)))


def g_k(P):
    V = P.V; d = P.d
    dirx = (157 - 91) / (150 - 68)                        # tay: dx / dy (đi xuống trái)
    aw = 56 * P.F(56 * 0.779) / (56 * 0.779)              # R21x (2541:15195): bề ngang tay 56 (trước 50), vuông góc 0.779·ngang
    xc = 129 - d                                          # tâm tay ở x-height (y 68): Bold 101…157, gặp thân ở 123,9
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
    # R21m: bụng cong (góc bo ngoài tay → chân) và góc bo trong co theo độ dày nét: s = V/56
    sc = P.k()
    cx = ox(j0)                                           # góc nhọn giả định: nóc khối nối × mép ngoài chân
    xs = max(cx - 34.0 * sc, xr_j)
    yo = j0 + 33.1 * sc
    rf = 3.3 * sc
    leg = [('M', (xr_j - 0.4, j0)), ('L', (xs, j0)),
           ('C', (xs + 19.4 * sc, j0), (ox(yo) - 3.4 * sc, yo - 19.1 * sc), (ox(yo), yo)),
           ('L', (xr_b, 276)), ('L', (xl_b, 276)), ('L', (ix(j1 + rf), j1 + rf)),
           ('C', (ix(j1 + rf) - 0.4 * sc, j1 + rf * 0.42), (ix(j1 + rf) - 2.0 * sc, j1),
            (ix(j1 + rf) - 4.0 * sc, j1)),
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



# =====================================================================================================
# CHỮ HOA (R21g). Toạ độ: y 0 = đường chữ hoa, −3 = overshoot, 276 = chân chữ. Đường tâm nét đứng yên; cả chữ
# dời −d (mép trái thân trái đứng yên). Kí hiệu: L(t) cạnh trái của nét đứng dày t (mực bên phải), R(t) cạnh phải.
# =====================================================================================================
def _dl(P, t): return (t - P.F(t)) / 2
def _hB(P): return 48 - P.B


def slant_w(P, w, dx, dy):
    """bề ngang mới của nét chéo bề ngang w, dốc dx / dy (độ dày vuông góc co theo F)"""
    t = w * math.cos(math.atan2(abs(dx), abs(dy)))
    return w * P.F(t) / t


def para(y0, c0, y1, c1, w):
    """nét chéo: hai đầu nằm ngang ở y0 / y1, tâm c0 / c1, bề ngang w"""
    return path(poly((c0 - w / 2, y0), (c0 + w / 2, y0), (c1 + w / 2, y1), (c1 - w / 2, y1)))


def g_A(P):
    """R29 (Figma 2575:17164): A đỉnh bằng — hình thang rộng 150 − 2d, mép ngoài dốc 21 / 276, chân bề ngang
    56 (Bold, co theo F), mép trong song song mép ngoài; nóc dày B; thanh tâm 210 dày B (R17g)"""
    W = 150 - 2 * P.d; wl = slant_w(P, 56, 21, 276)
    leg_l = para(0, 21 + wl / 2, 276, wl / 2, wl); leg_r = para(0, W - 21 - wl / 2, 276, W - wl / 2, wl)
    top = path(rect(21 + wl / 2, 0, W - 21 - wl / 2, P.B))
    bar = path(rect(wl / 2, 210 - P.B / 2, W - wl / 2, 210 + P.B / 2))
    return U(leg_l, leg_r, top, bar)


# R34/R35 (Figma 2541:14824): eo B hạ 2 — lòng trên 48–108, lòng dưới 156–228, khớp eo ngoài (121.953, 130.666)
B_OUT = [('M', (56, 0)), ('C', (120.448, 0), (150, 32.6832), (150, 73)),
         ('C', (150, 95.3071), (140.952, 117.276), (121.953, 130.666)),
         ('C', (146.412, 145.319), (158, 167.566), (158, 195)), ('C', (158, 239.735), (127.191, 276), (60, 276)),
         ('C', (58.652, 276), (57.3187, 276), (56, 276)), ('L', (0, 276)), ('L', (0, 0)), ('L', (56, 0))]
B_LO = [('M', (60, 156)), ('C', (58.6508, 156), (57.3167, 156.066), (56, 156.19)), ('L', (56, 227.809)),
        ('C', (57.3167, 227.933), (58.6508, 228), (60, 228)), ('C', (93.196, 228), (102, 216.196), (102, 193)),
        ('L', (102, 191)), ('C', (102, 167.804), (93.196, 156), (60, 156))]
B_UP = [('M', (56, 108)), ('C', (86.9868, 108), (94, 93.9868), (94, 81)), ('L', (94, 76)),
        ('C', (94, 61.0132), (86.9868, 48), (56, 48)), ('L', (56, 108))]   # R35: lòng B đầy hơn (tay nắm ngang +10)


def g_B(P):
    d, h = P.d, _hB(P)
    o = [(-2 * d, 0)] * 6 + [(0, 0), (0, 0), (-2 * d, 0)]
    lo = [(-2 * d, -h / 2), (-2 * d, -h / 2), (-2 * d, h), (-2 * d, h), (0, h / 4), (0, h / 4), (-2 * d, -h / 2)]
    up = [(-2 * d, h / 2), (0, -h / 4), (0, -h / 4), (-2 * d, -h), (-2 * d, h / 2)]
    # R21j: chỉnh tay nắm vai trên-phải, vai dưới-phải và đáy; hai đoạn ở eo và mẩu nối chân giữ nguyên
    full = lambda k: (k[0], k[1], 1, 1, 1, 1, k[2], k[3], 1, 1)
    def shape(Q, k):
        if Q.w != P.w: return hscale(B_OUT, full(k)), U(path(B_LO), path(B_UP))
        return hscale(remap(B_OUT, o), full(k)), U(path(remap(B_LO, lo)), path(remap(B_UP, up)))
    k = hfit('B', P, shape, 4)
    return D(path(hscale(remap(B_OUT, o), full(k))), path(remap(B_LO, lo)), path(remap(B_UP, up)))


def g_C(P):
    W = 94 + P.V
    return D(oring('C', P, lambda P: (0, -3, 94 + P.V, 279, K2(KO), path(rect(P.V, -3 + P.B, 94, 279 - P.B, 60)))),
             path(rect(75 - P.d, 113, W + 40, 162)))   # R31 (Figma 2575:17164): mép trên miệng 114 → 113 (= miệng G)


D_OUT = [('M', (56, 0)), ('C', (140.448, 0), (150, 61.785), (150, 138)), ('C', (150, 214.215), (140.448, 276), (56, 276)),   # R38 (Figma 2541:14950): tay nắm ngang bụng D 74.448 → 84.448, vai vuông hơn (R32: 130.448)
         ('L', (0, 276)), ('L', (0, 0)), ('L', (56, 0))]
KDP = 22.98681831359863 / 38   # R46 (Figma 2541:14950 / 14952): góc lòng D, P r38 vuông hơn — tay nắm 21 → 22.987 (κ 0.6049)
D_IN = [('M', (56, 228)), ('C', (56 + 38 * KDP, 228), (94, 190 + 38 * KDP), (94, 190)), ('L', (94, 86)),
        ('C', (94, 86 - 38 * KDP), (56 + 38 * KDP, 48), (56, 48)),
        ('L', (56, 228))]


def g_D(P, dx=0):
    d, h = P.d, _hB(P)
    o = [(-2 * d, 0)] * 3 + [(0, 0), (0, 0), (-2 * d, 0)]
    i = [(-2 * d, h), (0, h - 2 * d), (0, -h + 2 * d), (-2 * d, -h), (-2 * d, h)]
    sh = lambda c: [(s[0],) + tuple((q[0] + dx, q[1]) for q in s[1:]) for s in c]
    def shape(Q, k):                                      # R21j: tay nắm bụng D chỉnh theo độ dày
        dq, hq = Q.d, _hB(Q)
        oq = [(-2 * dq, 0)] * 3 + [(0, 0), (0, 0), (-2 * dq, 0)]
        iq = [(-2 * dq, hq), (0, hq - 2 * dq), (0, -hq + 2 * dq), (-2 * dq, -hq), (-2 * dq, hq)]
        return hscale(remap(D_OUT, oq), k), path(remap(D_IN, iq))
    k = hfit('D', P, shape, 4)
    return D(path(sh(hscale(remap(D_OUT, o), k))), path(remap(sh(D_IN), i)))


def g_Dcroat(P):
    """Đ = D (dời 60 sang phải để thanh thò ra trái) + thanh 36 xuyên thân: thò 20 mỗi phía"""
    V = P.V
    bar = path(rect(-20, 138 - P.E / 2, V + 20, 138 + P.E / 2))
    return U(g_D(P), bar)


def _EF(P, mid=True, bottom=True):
    V, B = P.V, P.B; xr = V + 66                          # tay: dài 66 tính từ mép trong thân
    ps = [path(rect(0, 0, V, 276)), path(rect(0, 0, xr, B))]
    if mid: ps.append(path(rect(V / 2, 132 - B / 2, xr, 132 + B / 2)))
    if bottom: ps.append(path(rect(0, 276 - B, xr, 276)))
    return U(*ps)


def g_E(P): return _EF(P)
def g_F(P): return _EF(P, bottom=False)


def g_G(P):
    V, W, d = P.V, 94 + P.V, P.d
    top, bot = P.F(49), P.F(47)
    ring_ = oring('G', P, lambda P: (0, -3, 94 + P.V, 279, K2(KO), path(rect(P.V, -3 + P.F(49), 94, 279 - P.F(47), 60))))
    # R30 (Figma 2575:17164): miệng 113 → 137 (cao 24, cố định), thanh nâng lên: mép trên 137, dày B
    G_MO, G_BAR = 113, 137
    body = D(ring_, path(rect(75 - d, G_MO, W + 40, G_BAR)))
    bar = path(rect(76, G_BAR, W, G_BAR + P.B))   # thanh: thò vào lòng 18, chạy tới mép ngoài → mép phải thẳng xuống chân
    spur = notch(P, W, 276, -1, -1, w=42, w0=22, c=26.1, L=126)
    return U(body, bar, spur)


def g_I(P): return path(rect(0, 0, P.V, 276))


def g_J(P):
    V, d = P.V, P.d
    W = 150 + (V - 56)                                   # −2.3 … 147.7 → mép trái vòng −2.3 đứng yên
    x0 = -2.3
    ring_ = oring('J', P, lambda P: (-2.3, -3, 91.7 + P.V, 279, K2(KO), path(rect(-2.3 + P.V, 13, 91.7, 279 - P.B, 60))))
    body = D(ring_, path(rect(-30, -70, W + 30, 137)), path(rect(-11.5, 113, x0 + V + 6.8, 186)))
    return U(body, path(rect(x0 + W - V, 0, x0 + W, 137)))


K_LEG = [('M', (138.8, 151.5)), ('C', (148.2, 197.9), (164, 276), (164, 276)), ('L', (108, 276)),
         ('C', (108, 276), (86.2, 176.1), (81.4, 154.2)), ('C', (81, 152.4), (79, 150), (77.1, 150)),
         ('C', (69, 150), (49, 150), (49, 150)), ('L', (49, 118)), ('C', (49, 118), (75.3, 118), (98.2, 118)),
         ('C', (117.3, 118), (135, 132.9), (138.8, 151.5))]


def g_K(P):
    V, d, k = P.V, P.d, P.k()
    e = WX('K')                                            # R45: chân xoay quanh khớp (đáy +e), tay: đầu trên +e
    wl = slant_w(P, 56, 25.2 + e, 124.5); hw = (56 - wl) / 2   # chân
    j = _dl(P, 32)                                        # khối nối cao 32
    so, si = (25.2 + e) / 124.5, (26.6 + e) / 121.8
    # R21m: chân K dựng theo tham số; bụng cong và góc bo trong co theo độ dày nét (s = V/56)
    sc = k
    yT, yB = 118 + j, 150 - j                             # nóc / đáy khối nối
    xo = lambda y: 164 + e - d - hw - so * (276 - y)      # mép ngoài chân
    xi = lambda y: 108 + e - d + hw - si * (276 - y)      # mép trong chân
    xs = xo(yT) - 33.8 * sc; ye = yT + 33.5 * sc
    y1 = yB + 4.2 * sc; xe = xi(yB) - 3.4 * sc
    leg = [('M', (xs, yT)), ('C', (xs + 19.1 * sc, yT), (xo(ye) - 3.8 * sc, ye - 18.6 * sc), (xo(ye), ye)),
           ('L', (xo(276), 276)), ('L', (xi(276), 276)), ('L', (xi(y1), y1)),
           ('C', (xi(y1) - 0.4 * sc, y1 - 1.8 * sc), (xe + 1.9 * sc, yB), (xe, yB)),
           ('L', (49 - 2 * d, yB)), ('L', (49 - 2 * d, yT)), ('L', (xs, yT))]
    wa = slant_w(P, 56, 66 + e, 130)                      # tay
    arm = para(0, 136 + e - d, 130, (56 - 2 * d) - 14 * k + wa / 2, wa)
    return U(path(rect(0, 0, V, 276)), path(leg), arm)


def g_L(P):
    V = P.V
    return U(path(rect(0, 0, V, 276)), path(rect(0, 276 - P.B, V + 66, 276)))


def g_M(P):
    """R55 (Figma 2575:17164 / 2744:213, 19/12): rộng 203, hai thân V. Hai chéo là một khối chữ V: mép ngoài dốc
    69.5 / 276, gặp đường chân ở c ∓ f/2 (đáy phẳng f = nét mảnh E, Bold 36) và gặp mép trong thân ở Bold y 166.79.
    Mép trong chéo mọc từ góc trong trên của thân (V, 0), dốc 0.2612 (dx/dy), hai mép gặp nhau thành nách (Bold y 174.2)."""
    V, d = P.V, P.d
    W = 203 - 2 * d; c = W / 2; H = 276; kH = 69.5; s = 45.5 / 174.2
    f = P.E
    xl = c - f / 2 - kH                               # mép ngoài chéo trái trên đỉnh (trong thân)
    yk = (c - V) / s
    vee = path(poly((xl, 0), (V, 0), (c, yk), (W - V, 0), (W - xl, 0), (c + f / 2, H), (c - f / 2, H)))
    return U(path(rect(0, 0, V, H)), path(rect(W - V, 0, W, H)), vee)


def g_N(P):
    """R54 (Figma 2575:17164 / 2744:133, 19/12): chéo bề ngang 43 (Bold, R28: 36) nối góc trong trên-trái → góc trong
    dưới-phải; nách y 134.71 / 141.29 (Bold)."""
    V, d = P.V, P.d
    W = 153 - 2 * d
    w = 43.0
    for _ in range(4):
        w = slant_w(P, 43, W - 2 * V + w, 276) if P.w != 700 else 43.0
    return U(path(rect(0, 0, V, 276)), path(rect(W - V, 0, W, 276)),
             para(0, V - w / 2, 276, W - V + w / 2, w))


def _bowlP(P, tall=0, key='Pbowl'):
    """bụng P / R: elip tâm ở mép trong thân, nóc 48 (neo cap), đáy 48, cạnh phải 56; lòng viên thuốc bo tròn phải.
    R: đáy bụng 150, lòng 48–102. R33 (Figma 2541:14824): P cao thêm tall = 6 → đáy 156, lòng 48–108"""
    V, d, h = P.V, P.d, _hB(P)
    xc = V; xr = 150 - 2 * d; rx = xr - xc
    geo = lambda P: (P.V - 94, 0, 94 + P.V, 150 + tall - _hB(P) / 2, K2(0.6856, 0.5523),
                     path(rect(2 * P.V - 94, P.B, 94, 126 + tall - P.B / 2, 60, KDP if key == 'Pbowl26' else None)))   # R46: chỉ P
    return D(oring(key, P, geo), path(rect(xc - rx - 50, -50, V, 330)))


def g_P(P): return U(path(rect(0, 0, P.V, 276)), _bowlP(P, 26, 'Pbowl26'))   # R35: bụng P đáy 176, lòng 48–128


def g_Q(P):
    """R21n: đuôi Q — mép trái đuôi là đường chéo nửa dưới lòng: từ góc thành trái (V, 159) tới thành phải (94)
    ở đáy lòng (Bold: y 228, tức 279 − B − 3). Lòng giữ nguyên như O, độ xéo đuôi đổi theo bề rộng lòng.
    Đuôi kéo tiếp theo cùng đường tới chân 279; độ dày vuông góc = F(42.1)"""
    return U(g_O(P), q_tail(P))


def q_tail(P, e=0):
    """đuôi Q (R21n)"""
    V = P.V
    yb = 279 - P.B - 2.9
    dx, dy = 94 + e - V, yb - 159                            # dốc mép trái (Bold 38 / 69.1 = 66 / 120)
    t = P.F(48 * math.cos(math.atan2(66, 120)))
    w = t / math.cos(math.atan2(dx, dy))                  # bề ngang đuôi
    xl = lambda y: V + dx * (y - 159) / dy
    return path(poly((V, 159), (V + w, 159), (xl(279) + w, 279), (xl(279), 279)))


R_LEG = [('M', (123, 118)), ('L', (155, 276)), ('L', (99, 276)), ('L', (75.456, 150)), ('L', (20, 150)), ('L', (20, 118)),
         ('L', (123, 118))]   # R33 (Figma 2541:14824): chân dựng đứng hơn — mép phải dốc 32 / 158, mép trái 23.544 / 126


def g_R(P):
    V, d, h = P.V, P.d, _hB(P)
    wl = slant_w(P, 56, 32, 158); hw = (56 - wl) / 2
    j = _dl(P, 32); so, si = 32 / 158, 23.544 / 126
    yb = -h / 2                                          # đáy khối nối theo đáy bụng
    yt = yb + 2 * j
    xj = 20 * P.k() - 20                                 # đầu khối nối chìm trong thân: 20 × V/56 từ mép trái
    o = [(-d - hw, yt), (-d - hw, 0), (-d + hw, 0), (-d + hw + si * yb, yb), (xj, yb), (xj, yt), (-d - hw, yt)]
    o[0] = (-d - hw + so * yt, yt); o[6] = o[0]
    return U(path(rect(0, 0, V, 276)), _bowlP(P, 6, 'Pbowl6'), path(remap(R_LEG, o)))   # R34: R dùng bụng P (đáy 156)


S_CAP = [('M', (75, -3)), ('C', (112.5, -3), (150, 13.8), (150, 90)), ('L', (94, 90)), ('L', (94, 64)),
         ('C', (94, 53.5), (85.5, 45), (75, 45)), ('C', (64.5, 45), (56, 53.5), (56, 64)), ('L', (56, 95.8)),
         ('C', (56, 105.2), (62.6, 113.4), (71.8, 115.4)), ('L', (97.2, 120.8)),
         ('C', (128, 127.3), (150, 154.5), (150, 186)), ('C', (150, 262.2), (122.5, 279), (75, 279)),
         ('C', (37.5, 279), (0, 262.2), (0, 186)), ('L', (56, 186)), ('L', (56, 212)),
         ('C', (56, 222.5), (64.5, 231), (75, 231)), ('C', (85.5, 231), (94, 222.5), (94, 212)), ('L', (94, 180.2)),
         ('C', (94, 170.8), (87.4, 162.6), (78.2, 160.6)), ('L', (52.8, 155.2)),
         ('C', (22, 148.7), (0, 121.5), (0, 90)), ('C', (0, 13.8), (27.5, -3), (75, -3))]
S_CAP_N = (-0.208, 0.978)


def g_S(P):
    d, h = P.d, _hB(P)
    su = _add((-d, 0), _mul(S_CAP_N, _dl(P, 42.9))); sl = _add((-d, 0), _mul(S_CAP_N, -_dl(P, 42.9)))
    o = [(-d, 0), (-2 * d, 0), (0, 0), (0, -h + d), (-d, -h), (-2 * d, -h + d), (-2 * d, 0), su, su, (-2 * d, 0),
         (-d, 0), (0, 0), (-2 * d, 0), (-2 * d, h - d), (-d, h), (0, h - d), (0, 0), sl, sl, (0, 0), (-d, 0)]
    return path(remap(S_CAP, o))


def g_T(P):
    V = P.V; c = 68 - P.d                                 # tâm thân (mép trái tay đứng yên − d)
    return U(path(rect(c - V / 2, 0, c + V / 2, 276)), path(rect(c - V / 2 - 40, 0, c + V / 2 + 40, P.B)))


def g_U(P):
    V, W = P.V, 94 + P.V
    ring_ = oring('U', P, lambda P: (0, -3, 94 + P.V, 279, K2(KO), path(rect(P.V, 13, 94, 279 - P.B, 60))))
    return U(D(ring_, path(rect(-30, -30, W + 80, 138))), path(rect(0, 0, V, 138)), path(rect(W - V, 0, W, 138)))


def g_V(P):
    e = WX('V')                                            # R45 ZenDS Sans: đỉnh phải +e, đáy giữa +e/2, chéo dẹt hơn
    w = slant_w(P, 54, 33 + e / 2, 276); ov = 18 * P.k()  # R21h: đáy V chồng 18 quanh tâm 78
    return U(para(0, 27, 276, 78 + e / 2 + ov / 2 - w / 2, w), para(0, 129 + e, 276, 78 + e / 2 - ov / 2 + w / 2, w))


def g_W(P):
    """R55 (Figma 2575:17164 / 2744:176, nhóm xoay 180°, 19/12): rộng 243. Chéo ngoài bề ngang 56 (Bold), tâm trên
    28 → tâm chân 68 (phải đối xứng quanh 121.5). Hai chéo trong là một khối chữ Λ: đỉnh phẳng f = nét mảnh E (Bold 36)
    giữa chữ, chéo bề ngang wd (Bold 46, mép ngoài dốc 53.5 / 276); mép trong chéo trong mọc từ góc trong chân chéo
    ngoài (Bold 96 / 147), dốc bằng 0.9195 mép ngoài, gặp nhau thành nách (Bold y 132.9)."""
    H = 276; c = 121.5
    w = slant_w(P, 56, 40, H); f = P.E
    foot = 68 + w / 2                                   # góc trong chân chéo ngoài trái
    wd = 46.0
    for _ in range(4):
        kH = c - f / 2 + wd - foot
        wd = slant_w(P, 46, kH, H) if P.w != 700 else 46.0
    kH = c - f / 2 + wd - foot
    yk = H - (c - foot) / (0.9195 * kH / H)
    lam = path(poly((c - f / 2, 0), (c + f / 2, 0), (c + f / 2 + kH, H), (2 * c - foot, H), (c, yk), (foot, H),
                    (c - f / 2 - kH, H)))
    return U(para(0, 28, H, 68, w), lam, para(0, 2 * c - 28, H, 2 * c - 68, w))


def _Wshape(P, y0, y1):
    """R53 (Figma 2575:17164 / 2740:992, 19/12): w (R54: W tách riêng) — phép dựng, rộng 223 (Bold), cao y0 → y1.
    Nhóm Figma xoay 180° → W là M lật dọc. Chéo ngoài bề ngang 56: tâm trên 28 → tâm chân 68 (phải đối xứng quanh
    111.5). Chéo trong là dải song song bề ngang 36, mép dưới mọc từ góc trong-dưới của chéo ngoài (96 / 127 trên
    đường chân); hai mép trên gặp nhau ở đỉnh thành mặt phẳng rộng đúng một nét chéo, giữa chữ — cùng luật M (R53).
    Bold: nách cao 127.70 trên đường chân (W), 96.24 (w)."""
    h = y1 - y0; c = 111.5
    w = slant_w(P, 56, 40, h)
    xa = 68 + w / 2                                  # góc trong-trên của chéo ngoài trái
    wi = 36.0
    for _ in range(4):
        k = (c - xa + wi / 2) / h
        wi = slant_w(P, 36, k * h, h) if P.w != 700 else 36.0
    k = (c - xa + wi / 2) / h
    t, b = y1, y0                                    # nhóm Figma xoay 180°: W là M lật dọc — đáy phẳng chéo trong ở ĐỈNH
    inL = path(poly((xa - wi, t), (xa, t), (xa + k * h, b), (xa - wi + k * h, b)))
    inR = path(poly((2 * c - xa, t), (2 * c - xa + wi, t), (2 * c - xa + wi - k * h, b), (2 * c - xa - k * h, b)))
    return U(para(t, 68, b, 28, w), inL, inR, para(t, 2 * c - 68, b, 2 * c - 28, w))


def g_X(P):
    """R21x (Figma 2707:39, 18/12): hai chữ V chồng đỉnh — chéo bề ngang 56 (Bold), tâm trên 28 / 136 → tâm giữa 77 / 87
    ở y 138 (dốc 49 / 138, hai chéo chồng nhau ở giữa), nửa dưới đối xứng; rộng 164. Weight khác: độ dày vuông góc theo F."""
    w = slant_w(P, 56, 49, 138)
    return U(para(0, 28, 138, 77, w), para(0, 136, 138, 87, w), para(138, 77, 276, 28, w), para(138, 87, 276, 136, w))


def g_Y(P):
    """R21y2 (Figma 2707:39, 18/12): hai tay chéo bề ngang 56 (Bold), tâm trên 28 / 136 gặp nhau đúng tâm 82 ở y 186
    (dốc 54 / 186); thân đứng V giữa tâm 82 từ 186 xuống chân; rộng 164."""
    w = slant_w(P, 56, 54, 186)
    return U(para(0, 28, 186, 82, w), para(0, 136, 186, 82, w), path(rect(82 - P.V / 2, 186, 82 + P.V / 2, 276)))


def g_Z(P):
    w = slant_w(P, 60, 72, 180)
    return U(path(rect(30 - w / 2, 0, 102 + w / 2, P.B)), path(rect(30 - w / 2, 276 - P.B, 102 + w / 2, 276)),
             para(P.B, 102, 276 - P.B, 30, w))


CAPS = {'A': g_A, 'B': g_B, 'C': g_C, 'D': g_D, 'E': g_E, 'F': g_F, 'G': g_G, 'H': g_H, 'I': g_I, 'J': g_J,
        'K': g_K, 'L': g_L, 'M': g_M, 'N': g_N, 'O': g_O, 'P': g_P, 'Q': g_Q, 'R': g_R, 'S': g_S, 'T': g_T,
        'U': g_U, 'V': g_V, 'W': g_W, 'X': g_X, 'Y': g_Y, 'Z': g_Z, 'Đ': g_Dcroat}
CAP_ORIGIN = {c for c in CAPS if c not in ('H', 'O')}   # gốc y = đường chữ hoa (H, O cũ: H cũng vậy; O gốc overshoot)


# =====================================================================================================
# BỘ SỐ (R21i). Toạ độ như chữ hoa: y 0 = đường chữ hoa, −3 / 279 = overshoot, 276 = chân. W = 94 + V.
# =====================================================================================================
def ellipse2(x0, y0, x1, y1, kt, kb, ky=0.5404):
    """elip có tay nắm ngang khác nhau ở nửa trên (kt) và nửa dưới (kb) — vòng lớn của 6 / 9"""
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    return [('M', (cx, y0)),
            ('C', (cx + kt * rx, y0), (x1, cy - ky * ry), (x1, cy)),
            ('C', (x1, cy + ky * ry), (cx + kb * rx, y1), (cx, y1)),
            ('C', (cx - kb * rx, y1), (x0, cy + ky * ry), (x0, cy)),
            ('C', (x0, cy - ky * ry), (cx - kt * rx, y0), (cx, y0))]


def _rot180(p, W, H=276):
    q = pathops.Path(); pen = q.getPen()
    f = lambda pts: [(W - x, H - y) for x, y in pts]
    for c in p.contours:
        for op, pts in c.segments:
            pts = f(pts)
            if op == 'moveTo': pen.moveTo(pts[0])
            elif op == 'lineTo': pen.lineTo(pts[0])
            elif op == 'curveTo': pen.curveTo(*pts)
            elif op == 'qCurveTo': pen.qCurveTo(*pts)
            elif op == 'closePath': pen.closePath()
    return pathops.simplify(q) if hasattr(pathops, 'simplify') else q


def g_0(P):
    """0 = vòng O dẹt (oval 150 × 282) + gạch chéo trong lòng: tâm (55, 128) → (94, 148), dày đứng 40 ở Bold (R25f, Figma 2572:16947; trước 48)"""
    V, W = P.V, 94 + P.V
    h = slant_w(P, 48, 19.5, 38) / 2; xl = V - 1   # R32: dày đứng 48 (Figma 2541:14824); xl = V - 1
    yl = 128 + (148 - 128) * (xl - 55) / 39                # đường tâm gạch đứng yên
    slash = path(poly((94, 148 - h), (xl, yl - h), (xl, yl + h), (94, 148 + h)))
    return U(oring('0', P, lambda P: (0, -3, 94 + P.V, 279, K2(KO), path(rect(P.V, -3 + P.B, 94, 279 - P.B, 60)))), slash)


def g_0plain(P):
    """R25d: 0 không gạch (cho số khoanh) — chính vòng oval của 0, bỏ gạch"""
    return oring('0', P, lambda P: (0, -3, 94 + P.V, 279, K2(KO), path(rect(P.V, -3 + P.B, 94, 279 - P.B, 60))))


def g_1(P):
    """1: thân (mép trái 32) + cờ dài 32 về trái, cao B, neo đường chữ hoa"""
    V = P.V
    return U(path(rect(32, 0, 32 + V, 276)), path(rect(0, 0, 32, P.B)))


def _g3_rings(P, s):
    """vòng 3: nửa ngoài (trên của vòng trên, dưới của vòng dưới) dùng tay nắm đã chỉnh của 8; nửa ở khớp giữ Bold"""
    h = _hB(P); b0, b1 = 150 - h / 2 + s, 118 + h / 2 - s
    g8 = g_8(P) and None
    ku = _KFIT.get(('8u', P.w), K2(0.6853, 0.5412)); kl = _KFIT.get(('8l', P.w), K2(0.6853, 0.540))
    up = X(path(ell4(0, -3, 94 + P.V, b0, (ku[0], ku[1], 0.6853, 0.5412))), path(rect(P.V, -3 + P.B, 94, 134, 60)))
    lo = X(path(ell4(0, b1, 94 + P.V, 279, (0.6853, 0.5404, kl[2], kl[3]))), path(rect(P.V, 134, 94, 279 - P.B, 60)))
    return up, lo, b0, b1


def _waist(up, lo):
    """bề dày nhỏ nhất của nét phải ở khớp giữa (từ mép lòng x 94 ra mép ngoài), y 120..155"""
    u = U(up, lo); best = 1e9
    for y in range(120, 156):
        xs = [x / 2 for x in range(188, 400) if u.contains((x / 2, y))]
        best = min(best, (max(xs) - 94) if xs else 0)
    return best


def g_3(P):
    """3: hai vòng (trên 0..150 / dưới 118..279) cắt bỏ nửa trái, đầu nét ngang ở 90 và 186 (như S), thanh giữa tâm 137.
    R21k: khớp phải giữ eo = F(eo Bold 33): đáy vòng trên / nóc vòng dưới chồng thêm s cho tới khi đủ;
    đầu phải thanh = 94 + 0.85 eo (Bold 122)"""
    V = P.V
    need = P.F(33.0)
    s = 0.0
    if P.w != 700:
        lo_, hi_ = 0.0, 40.0
        for _ in range(12):
            m = (lo_ + hi_) / 2
            if _waist(*_g3_rings(P, m)[:2]) >= need: hi_ = m
            else: lo_ = m
        s = round(hi_, 2)
    up, lo, b0, b1 = _g3_rings(P, s)
    up = D(up, path(rect(-12, 74, 94, b0 + 1)))
    lo = D(lo, path(rect(-24, b1 - 1, 94, 199)))
    bar = path(rect(56, 137 - P.B / 2, 94 + 0.85 * need, 137 + P.B / 2))
    return U(up, lo, bar, path(rect(0, 74, V, 90)), path(rect(0, 186, V, 199)))


def g_4(P):
    """4: thân phải (mép trái 89) + chéo (mép trên-trái đứng yên, chung mép trái thân ở đỉnh) + thanh tâm 204,
    thò 15 qua mép phải thân"""
    V = P.V
    w = slant_w(P, 45.1, 88.9, 180)
    yb = 204 - P.B / 2                                     # chéo chạm mép trên thanh (Bold: 180)
    xb = 88.9 * (1 - yb / 180)                             # mép trái chéo kéo dài; đầu trái thanh bằng góc chéo
    diag = path(poly((xb, yb), (88.9, 0), (88.9 + w, 0), (xb + w, yb)))
    return U(path(rect(89, 0, 89 + V, 276)), diag, path(rect(xb, yb, 89 + V + 15, 204 + P.B / 2)))


FIVE_BOLD = [('M', (56, 0)), ('L', (56, 90)), ('C', (56, 90), (68, 90), (80, 90)),
             ('C', (118.66, 90), (150, 121.34), (150, 160)), ('C', (150, 168.667), (150, 177.333), (150, 186)),
             ('C', (150, 262.215), (112.5, 279), (75, 279)), ('C', (37.5, 279), (0, 262.215), (0, 186)), ('L', (56, 186)),
             ('L', (56, 212)), ('C', (56, 222.493), (64.507, 231), (75, 231)), ('C', (85.493, 231), (94, 222.493), (94, 212)),
             ('C', (94, 194), (94, 176), (94, 158)), ('C', (94, 146.954), (85.046, 138), (74, 138)),
             ('C', (49.333, 138), (24.667, 138), (0, 138)), ('L', (0, 0)), ('L', (56, 0))]
# R42 (Figma 2541:15014): vai bụng 5 = cung tròn r 70 (80,90 → 150,160), góc trong = cung r 20 (94,158 → 74,138), κ 0.5523


def g_5(P):
    """5: thân trái 0..138, nóc bụng tâm 114 (dày B), bụng dưới như S; thanh trên dài tới 138 (R42)"""
    d, h, q = P.d, _hB(P), 1 - P.k()                      # R21m: góc bo bụng (ngoài 70, trong 20) co theo V/56
    o = [(-2 * d, 0), (-2 * d, h / 2), (-2 * d + 70.3 * q, h / 2), (-2 * d, h / 2 - 71.8 * q), (-2 * d, 0), (-d, 0),
         (0, 0), (-2 * d, 0), (-2 * d, h - d), (-d, h), (0, h - d), (0, -h / 2 - 20.2 * q), (21.8 * q, -h / 2),
         (0, -h / 2), (0, 0), (-2 * d, 0)]
    return U(path(remap(FIVE_BOLD, o)), path(rect(0, 0, 138 - 2 * d, P.B)))   # R42: thanh trên tới 138 (trước 148)


def g_6(P):
    """6: vòng lớn (tay nắm trên 0.952, dưới 0.685) cắt dưới 135, đầu nét phải cắt ngang ở 71;
    bụng dưới: elip 90..279 (nóc tâm 114 dày B) loại trừ lòng; nối trái 135..184"""
    V, W, h = P.V, 94 + P.V, _hB(P)
    big = D(oring('6', P, lambda P: (0, -3, 94 + P.V, 279, (0.952, 0.5404, 0.6853, 0.5404),
                                     path(rect(P.V, -3 + P.B, 94, 263, 60)))),
            path(rect(-8, 135, W + 35, 296)), path(rect(84, 71, W + 1, 138)))
    bt = 90 + h / 2
    bowl = oring('6b', P, lambda P: (0, 90 + _hB(P) / 2, 94 + P.V, 279, K2(0.6853, 0.5407),
                                     path(rect(P.V, 138 - _hB(P) / 2, 94, 279 - P.B, 60))))
    return U(path(rect(0, 135, V, 184)), bowl, big)


def g_7(P):
    """7: thanh trên (cao B) + chéo: tâm (118, B) → (58, 276), góc trên-phải chéo trùng đầu phải thanh
    (R23b: khung 2541:15059 — chân chéo dời trái 10, chéo dốc hơn)"""
    w = slant_w(P, 60, 50, 228); d = P.d
    ct = 118 - d
    return U(path(rect(0, 0, ct + w / 2, P.B)), para(P.B, ct, 276, 58 - d, w))


def g_8(P):
    """8: hai vòng; nét giữa = đáy vòng trên ∩ nóc vòng dưới, tâm 126, dày B"""
    V, W, h = P.V, 94 + P.V, _hB(P)
    m0, m1 = 102 + h / 2, 150 - h / 2
    up = oring('8u', P, lambda P: (0, -3, 94 + P.V, 150 - _hB(P) / 2, K2(0.6853, 0.5412),
                                   path(rect(P.V, -3 + P.B, 94, 102 + _hB(P) / 2, 60))))
    lo = oring('8l', P, lambda P: (0, 102 + _hB(P) / 2, 94 + P.V, 279, K2(0.6853, 0.540),
                                   path(rect(P.V, 150 - _hB(P) / 2, 94, 279 - P.B, 60))))
    return U(up, lo)


def g_9(P): return _rot180(g_6(P), 94 + P.V)


DIGS = {'0': g_0, '1': g_1, '2': g_2, '3': g_3, '4': g_4, '5': g_5, '6': g_6, '7': g_7, '8': g_8, '9': g_9}


# =====================================================================================================
# CHỮ THƯỜNG (R21o). Toạ độ như n / o: y 0 = overshoot trên x-height, 3 = x-height, 211 = chân, 214 = overshoot
# dưới, −65 = ascender (b d h k l), 282 = descender. W = 94 + V; mép trái thân trái đứng yên.
# =====================================================================================================
def _bowl_l(key, P, xl=20):
    """bụng mở trái (b p): elip từ 20k (chìm trong thân) tới W, lòng V..94"""
    return oring(key, P, lambda Q: (xl * Q.k(), 0, 94 + Q.V, 214, K2(0.8446, 0.5402),
                                    path(rect(Q.V, Q.B, 94, 214 - Q.B, 60))))


def _bowl_r(key, P):
    """bụng mở phải (d g q): như a"""
    return oring(key, P, lambda Q: (0, 0, 94 + Q.V - 20 * Q.k(), 214, K2(0.8446, 0.5402),
                                    path(rect(Q.V, Q.B, 94, 214 - Q.B, 60))))


def g_b(P):
    V = P.V
    return U(path(rect(0, -65, V, 183)), _bowl_l('b', P), notch(P, 0, 211, +1, -1), notch(P, 0, 3, +1, +1))


def g_p(P):
    V = P.V
    return U(path(rect(0, 31, V, 282)), _bowl_l('p', P), notch(P, 0, 211, +1, -1), notch(P, 0, 3, +1, +1))


def g_d(P):
    V, W = P.V, 94 + P.V
    return U(path(rect(W - V, -65, W, 183)), _bowl_r('d', P), notch(P, W, 211, -1, -1), notch(P, W, 3, -1, +1))


def g_dcroat(P):
    """đ (R21s) = d nguyên vẹn + thanh ngang dày E, tâm y −31 (cố định: khe 13 tới nóc bụng), thò 48 sang trái mép
    trái thân (x 46 → 94), chôn 1 vào thân để không có cạnh trùng"""
    return U(g_d(P), path(rect(46, -31 - P.E / 2, 95, -31 + P.E / 2)))


def g_q(P):
    V, W = P.V, 94 + P.V
    return U(path(rect(W - V, 31, W, 282)), _bowl_r('q', P), notch(P, W, 211, -1, -1), notch(P, W, 3, -1, +1))


G_HOOK = [('M', (0, 225)), ('L', (56, 225)), ('C', (56, 225), (56, 227.5), (56, 230)),
          ('C', (56, 240.493), (64.507, 249), (75, 249)), ('C', (85.493, 249), (94, 240.493), (94, 230)),
          ('C', (94, 185.7), (94, 96), (94, 96)), ('L', (150, 96)), ('C', (150, 96), (150, 155.8), (150, 211)),
          ('C', (150, 251.96), (116.088, 285), (75, 285)), ('C', (70, 285), (65, 285), (60, 285)),
          ('C', (26.863, 285), (0, 258.137), (0, 225))]                  # khung 2516:14674


def g_g(P):
    """g: bụng như a + khấc trên; khấc dưới rộng 48 (miệng 37.5); móc: thân phải từ 96, đáy móc dày F(36) neo
    descender 285, lòng móc tròn đầy (bán kính = nửa bề rộng lòng), đầu móc cắt ngang ở 225"""
    V, W, d = P.V, 94 + P.V, P.d
    hb = 36 - P.F(36); sc = (19 + d) / 19
    yb = 249 + hb
    o = [(0, 0), (-2 * d, 0), (-2 * d, 0), (-d, hb), (0, 0), (0, 0), (-2 * d, 0), (-2 * d, 0), (-d, 0),
         (-0.81 * d, 0), (0, 0)]
    hook = remap(G_HOOK, o)
    hook[2] = ('C', (56 - 2 * d, 225), (56 - 2 * d, 226.9), (56 - 2 * d, max(225.5, yb - 19 * sc)))
    hook[4] = ('C', hook[4][1], hook[4][2], (94, max(225.5, yb - 19 * sc)))
    return U(_bowl_r('g', P), notch(P, W, 3, -1, +1), notch(P, W, 211, -1, -1, w=48, w0=37.5), path(hook))


def g_c(P):
    """c: vòng như o (kx 0.819) cắt miệng: từ 11 trong thành phải lòng, cao 75..139 (cố định)"""
    return D(oring('c', P, lambda Q: (0, 0, 94 + Q.V, 214, K2(0.8187), path(rect(Q.V, Q.B, 94, 214 - Q.B, 60)))),
             path(rect(83, 75, 94 + P.V + 40, 139)))


def g_h(P):
    V, W, k = P.V, 94 + P.V, P.k()
    arch = D(oring('h', P, lambda Q: (24 * Q.k(), 0, 94 + Q.V, 214, (0.8446, 0.5402, 0.6857, 0.5402),
                                      path(rect(Q.V, Q.B, 94, 198, 60)))), path(rect(-13, 107, W + 12, 214)))
    return U(arch, path(rect(0, -65, V, 211)), path(rect(W - V, 107, W, 211)))


def g_m(P):
    """m: ba thân (mép trái 0, 90, 180 đứng yên), hai vòm như n (cạnh trái chìm 20k trong thân)"""
    V = P.V
    a1 = D(oring('m1', P, lambda Q: (20 * Q.k(), 0, 90 + Q.V, 214, (0.849, 0.5402, 0.6857, 0.5402),
                                     path(rect(Q.V, Q.B, 90, 198, 60)))), path(rect(-13, 107, 200, 214)))
    a2 = D(oring('m2', P, lambda Q: (90 + 20 * Q.k(), 0, 180 + Q.V, 214, (0.849, 0.5402, 0.6857, 0.5402),
                                     path(rect(90 + Q.V, Q.B, 180, 198, 60)))), path(rect(77, 107, 290, 214)))
    return U(a1, a2, path(rect(0, 53, V, 211)), notch(P, 0, 3, +1, +1),
             path(rect(90, 107, 90 + V, 211)), path(rect(180, 107, 180 + V, 211)))


def g_u(P):
    """u = n xoay: vòm dưới (cạnh phải chìm 20k trong thân phải), thân phải 3..161 + khấc chân"""
    V, W = P.V, 94 + P.V
    bowl = D(oring('u', P, lambda Q: (0, 0, 94 + Q.V - 20 * Q.k(), 214, (0.686, 0.5402, 0.8446, 0.5402),
                                      path(rect(Q.V, 16, 94, 214 - Q.B, 60)))), path(rect(-12, 0, W + 13, 107)))
    return U(bowl, path(rect(W - V, 3, W, 161)), notch(P, W, 211, -1, -1), path(rect(0, 3, V, 107)))


def g_r(P):
    """r: vòm (kx 0.686) từ 24k, lòng rộng tới 131; giữ phần trên 91; đầu nét cắt đứng ở 111 (tay dài 55 tính từ
    mép phải thân)"""
    V, W, d = P.V, 94 + P.V, P.d
    arch = D(oring('r', P, lambda Q: (24 * Q.k(), 0, 94 + Q.V, 214, K2(0.6857, 0.5402),
                                      path(rect(Q.V, Q.B, 131 - 2 * Q.d, 198, 60)))), path(rect(-13, 91, W + 12, 252)))
    return D(U(arch, path(rect(0, 53, V, 211)), notch(P, 0, 3, +1, +1)), path(rect(111 - 2 * d, -23, W + 40, 141)))


def g_l(P): return path(rect(0, -65, P.V, 211))


def g_i(P):
    """i: thân + chấm (rộng V, cao F(36)), khe chấm–x-height 20 cố định"""
    return U(path(rect(0, 3, P.V, 211)), path(rect(0, -17 - P.E, P.V, -17)))


# R21y (Figma 2516:9090): đầu nét t f j là khối chữ nhật cao E (= thanh / chấm), mép trong nằm ngang;
# góc ngoài là ¼ vòng tròn compa r = 50·k (κ 0.5523). Mũi khối và mép trong thân dời −2d như cũ.
TFJ_R, TFJ_K = 50, 0.5523
F_TOP = -81


def _tfj_corner(P):
    r = TFJ_R * P.k(); return r, TFJ_K * r


def g_j(P):
    """j: thân 38..38+V từ x-height tới đáy 282; móc = khối 0..38 cao E nằm trên đáy, góc ngoài phải bo r"""
    r, c = _tfj_corner(P); E = P.E; xl, xr = 38, 38 + P.V; yb = 282
    hook = [('M', (0, yb)), ('L', (0, yb - E)), ('L', (xl, yb - E)), ('L', (xl, 3)), ('L', (xr, 3)),
            ('L', (xr, yb - r)), ('C', (xr, yb - r + c), (xr - r + c, yb), (xr - r, yb)), ('L', (0, yb))]
    return U(path(hook), path(rect(38, -17 - P.E, 38 + P.V, -17)))


def _tf_bar(P):
    """thanh t / f: mặt trên ở x-height (3), dày F(36); thò 20 trái thân, 32 phải thân"""
    return path(rect(0, 3, 76 - 2 * P.d + 32, 3 + P.E))


def _tf_body(P, y0, yt, s):
    """thân 20..76−2d từ y0 tới yt; ở đầu yt: khối cao E chạy tới mũi 114−2d, góc ngoài trái bo r.
    s = +1 khi khối ở đáy (t), −1 khi ở đỉnh (f)"""
    r, c = _tfj_corner(P); E = P.E; xl, xr, xt = 20, 76 - 2 * P.d, 114 - 2 * P.d
    return path([('M', (xt, yt)), ('L', (xt, yt - s * E)), ('L', (xr, yt - s * E)), ('L', (xr, y0)),
                 ('L', (xl, y0)), ('L', (xl, yt - s * r)), ('C', (xl, yt - s * (r - c)), (xl + r - c, yt), (xl + r, yt)),
                 ('L', (xt, yt))])


def g_t(P):
    return U(_tf_body(P, -45, 211, 1), _tf_bar(P))


def g_f(P):
    return U(_tf_body(P, 211, F_TOP, -1), _tf_bar(P))


def g_v(P):
    w = slant_w(P, 54, 43, 208); ov = 28 * P.k()          # R21h: đáy v chồng 28 quanh tâm 83
    return U(para(3, 27, 211, 83 + ov / 2 - w / 2, w), para(3, 139, 211, 83 - ov / 2 + w / 2, w))


def g_y(P):
    w = slant_w(P, 54, 43, 208); ov = 28 * P.k()
    cr = 83 - ov / 2 + w / 2
    return U(para(3, 27, 211, 83 + ov / 2 - w / 2, w), para(3, 139, 211, cr, w), para(211, cr, 282, cr - 14, w))


def g_w(P):
    """R53: w ở x-height (y 3 → 211), rộng 223 — giữ phép dựng R53 (Figma 2740:992 chưa đổi)"""
    return _Wshape(P, 3, 211)


def g_x(P):
    w = slant_w(P, 54, 54, 104)
    return U(para(3, 27, 107, 81, w), para(3, 139, 107, 85, w), para(107, 81, 211, 27, w), para(107, 85, 211, 139, w))


def g_z(P):
    w = slant_w(P, 60, 72, 112)
    return U(path(rect(30 - w / 2, 3, 102 + w / 2, 3 + P.B)), path(rect(30 - w / 2, 211 - P.B, 102 + w / 2, 211)),
             para(3 + P.B, 102, 211 - P.B, 30, w))


LOWER = {'a': g_a, 'b': g_b, 'c': g_c, 'd': g_d, 'e': g_e, 'f': g_f, 'g': g_g, 'h': g_h, 'i': g_i, 'j': g_j,
         'k': g_k, 'l': g_l, 'm': g_m, 'n': g_n, 'o': g_o, 'p': g_p, 'q': g_q, 'r': g_r, 's': g_s, 't': g_t,
         'u': g_u, 'v': g_v, 'w': g_w, 'x': g_x, 'y': g_y, 'z': g_z, 'đ': g_dcroat}


# =====================================================================================================
# KÝ HIỆU (R21p). Toạ độ như chữ hoa: y 0 = đường chữ hoa, −3 / 279 overshoot, 276 chân. Khung dựng hình 2516:10349.
# Cùng luật: đường tâm nét đứng yên, cả hình dời −d; mép trong nét ngang dời theo F; vòng chỉnh tay nắm (R21j);
# thanh / gạch đều theo F; khe và phần thò cố định.
# =====================================================================================================
def _arc(c, r, a0, a1):
    """cung tròn tâm c bán kính r từ góc a0 tới a1 (độ, trục y xuống), mỗi đoạn ≤ 90°"""
    n = max(1, int(math.ceil(abs(a1 - a0) / 90 - 1e-9))); da = (a1 - a0) / n; out = []
    for i in range(n):
        t0, t1 = math.radians(a0 + i * da), math.radians(a0 + (i + 1) * da)
        h = 4 / 3 * math.tan((t1 - t0) / 4) * r
        p0 = (c[0] + r * math.cos(t0), c[1] + r * math.sin(t0)); p1 = (c[0] + r * math.cos(t1), c[1] + r * math.sin(t1))
        out.append(('C', (p0[0] - h * math.sin(t0), p0[1] + h * math.cos(t0)),
                    (p1[0] + h * math.sin(t1), p1[1] - h * math.cos(t1)), p1))
    return out


def g_dollar(P):
    """$: S + hai mẩu thanh dọc rộng F(31) ở tâm lòng, thò 20 ngoài overshoot"""
    w, c = P.F(31), 74.5 - P.d
    return U(g_S(P), path(rect(c - w / 2, -23, c + w / 2, 13)), path(rect(c - w / 2, 263, c + w / 2, 299)))


def g_cent(P):
    """¢: c (chữ thường, nằm trên chân) + hai mẩu thanh dọc F(31), thò 20"""
    w, c = P.F(31), 73.5 - P.d
    return U(_shift(g_c(P), 0, 65), path(rect(c - w / 2, 45, c + w / 2, 81)), path(rect(c - w / 2, 263, c + w / 2, 299)))


def g_euro(P):
    """€: vòng C rộng (28..268) cắt ở 192 (−d); hai thanh dày E, khe 20 cố định quanh trục 138,
    thò 28 về trái, chạy vào lòng 63 tính từ mép trong thân"""
    V, d, E = P.V, P.d, P.E
    ring_ = oring('€', P, lambda Q: (28, -3, 268 - 2 * Q.d, 279, K2(0.8187),
                                     path(rect(28 + Q.V, -3 + Q.B, 212, 279 - Q.B, 60))))
    body = D(ring_, path(rect(192 - d, -30, 320, 300)))
    y1, y2 = 138 - 10 - E / 2, 138 + 10 + E / 2
    return U(body, path(rect(0, y1 - E / 2, 147 - 2 * d, y1 + E / 2)), path(rect(0, y2 - E / 2, 147 - 2 * d, y2 + E / 2)))


def g_pound(P):
    """£: móc trên = vòng tròn (30..186, κ compa) cắt ngang ở 76, lòng viên thuốc; thân 56 xuống tới 264;
    thanh giữa dày E tâm 138 thò 30 trái; chân dày B, rộng 211"""
    V, d, E, B = P.V, P.d, P.E, P.B
    hook = D(oring('£', P, lambda Q: (30, -3, 130 + Q.V, 153.2, K2(0.5523, 0.5523),
                                      path(rect(30 + Q.V, -3 + Q.B, 130, 140, 60)))),
             path(rect(-10, 76, 300, 300)))
    return U(hook, path(rect(30, 70, 30 + V, 264)), path(rect(0, 138 - E / 2, 158 - 2 * d, 138 + E / 2)),
             path(rect(0, 276 - B, 211 - 2 * d, 276)))


def g_quest(P):
    """?: vòng (0..150 × −3..187, như 8) bỏ góc dưới-trái (dưới 90, trái mép cắt); thân V từ đáy lòng tới khe 20
    trên chấm V × V. Mép cắt ở tâm lòng (75 − d): nóc thân gặp đáy lòng không bậc; vết cắt nằm trong thân"""
    V = P.V
    ring_ = oring('?', P, lambda Q: (0, -3, 94 + Q.V, 187, K2(0.6853, 0.541), path(rect(Q.V, -3 + Q.B, 94, 187 - Q.B, 60))))
    body = D(ring_, path(rect(-41, 90, 75 - P.d, 233)))
    return U(body, path(rect(31, 187 - P.B, 31 + V, 276 - V - 20)), path(rect(31, 276 - V, 31 + V, 276)))


SEC_TOP = [('M', (144, 55.625)), ('C', (144, 70), (144, 80), (144, 80)), ('L', (96, 80)),
           ('C', (96, 80), (96, 66), (96, 56)), ('C', (96, 45.507), (87.493, 37), (77, 37)),
           ('C', (66.507, 37), (58, 45.507), (58, 56)), ('C', (58, 58.3), (58, 60.5), (58, 62.775)),
           ('C', (58, 73.573), (63.26, 83.693), (72.097, 89.897)), ('C', (86.6, 100.1), (105, 113), (105, 113)), ('L', (55, 113)),
           ('C', (55, 113), (44.4, 105.3), (32.51, 96.508)), ('C', (18.36, 86.131), (10, 69.633), (10, 52.086)),
           ('C', (10, 21.663), (34.663, -3), (65.086, -3)), ('C', (72, -3), (78.5, -3), (85.375, -3)),
           ('C', (117.753, -3), (144, 23.247), (144, 55.625))]           # khung 2516:14669


def g_section(P):
    """§: vòng giữa (0..154 × 104..242, nét cạnh 48, đỉnh / đáy 40, lòng tròn) + móc trên (nét 48 / 40, eo chéo 28.8
    cắm vào nóc vòng) + móc dưới = móc trên xoay 180° quanh tâm vòng"""
    d = P.d; l48, r40 = _dl(P, 48), 40 - P.F(40)
    h = _dl(P, 28.8) / 0.576                              # nửa phần co ngang của eo chéo (dốc 0.576)
    W = 154 - 2 * d
    ring_ = oring('§', P, lambda Q: (-Q.d + _dl(Q, 48), 104, 154 - Q.d - _dl(Q, 48), 242, K2(0.6857, 0.5406),
                                     path(rect(48 - Q.d - _dl(Q, 48), 104 + Q.F(40), 106 - Q.d + _dl(Q, 48), 242 - Q.F(40), 60))))
    ty = -r40 + l48                                       # tiếp điểm cung lòng: nóc lòng lên r40, bán kính lòng tăng l48
    o = [(-d - l48, 0), (-d - l48, 0), (-d + l48, 0), (-d + l48, ty), (-d, -r40), (-d - l48, ty), (-d - l48, ty),
         (-d - h, 0), (-d - h, 0), (-d + h, 0), (-d + h, 0), (-d + l48, 0), (-d, 0), (-d, 0), (-d - l48, 0)]
    top = path(remap(SEC_TOP, o))
    return U(top, _rot180(top, W, 347), ring_)


AMP_LO = [('M', (107, 134)), ('C', (107, 134), (87.3, 145.1), (70.6, 154.4)), ('C', (56.9, 162.1), (48, 176.2), (48, 192)),
          ('C', (48, 216), (67.8, 236), (91.8, 236)), ('C', (92.3, 236), (92.8, 236), (93.4, 236)),
          ('C', (108.8, 236), (125.1, 226.9), (133.8, 214.1)), ('C', (149.7, 190.5), (173, 156), (173, 156)),
          ('L', (221, 156)), ('C', (221, 156), (189.8, 200.6), (165.4, 235.4)),
          ('C', (148.6, 259.5), (116.9, 276), (87.5, 276)), ('C', (84.4, 276), (81.3, 276), (78.1, 276)),
          ('C', (35.6, 276), (0, 243.3), (0, 200.8)), ('C', (0, 173), (16.8, 144.6), (41.1, 131)),
          ('C', (71.2, 114.1), (107, 94), (107, 94)), ('L', (107, 134))]   # khung 2516:14665


def g_amp(P):
    """&: vòng trên (28..162 × −3..134, nét cạnh 48, đỉnh / đáy 40) · chéo \\ ngang 52 từ đáy vòng xuống chân phải
    · bụng dưới: cạnh trái 48, đáy 40, tay trên mọc từ đáy vòng (mép trên tay = đáy lòng vòng), tay phải ngang 48"""
    d, l48, r40 = P.d, _dl(P, 48), 40 - P.F(40)
    ring_ = oring('&', P, lambda Q: (28 - Q.d + _dl(Q, 48), -3, 162 - Q.d - _dl(Q, 48), 134, K2(0.6851, 0.5401),
                                     path(rect(76 - Q.d - _dl(Q, 48), -3 + Q.F(40), 114 - Q.d + _dl(Q, 48), 134 - Q.F(40), 60))))
    w = slant_w(P, 52, 120, 163); hw = (52 - w) / 2
    diag = path(poly((52 - d + hw, 113), (104 - d - hw, 113), (224 - d - hw, 276), (172 - d + hw, 276)))
    wr = slant_w(P, 48, 55.6, 79.4); hr = (48 - wr) / 2
    N = (0.490, 0.872)                                    # pháp tuyến tay trên, từ mép ngoài vào mép trong
    o = [(-d, 0), (-d, 0), (-d - l48, 0), (-d, r40), (-d, r40), (-d + hr, 0), (-d + hr, 0), (-d - hr, 0), (-d - hr, 0),
         (-d, 0), (-d, 0), (-d + l48, 0), (-d + N[0] * r40 * 0.872, N[1] * r40 * 0.872), (-d, r40), (-d, 0)]
    return U(ring_, diag, path(remap(AMP_LO, o)))


def g_at(P):
    """@: vòng tròn ngoài cố định (r 141, tâm (141, 138)), nét F(32) vào trong; a nhỏ giữa vòng (đường tâm nét
    đứng yên, cạnh trái 40, đỉnh / đáy / thân 28); đuôi: vòng ngoài rẽ thành thanh ngang đáy 209 dày F(32) chạy vào thân;
    vết cắt vòng dưới-phải cố định (qua (229.4, 247.9), dốc 15.9 / 33.2)"""
    k, c = P.k(), (141, 138)
    ri = 141 - P.F(32); yt = 209 - P.F(32)
    f28 = P.F(28); l40, l28 = _dl(P, 40), _dl(P, 28)
    yi = yt - 8.7 * k                                       # điểm vòng trong nơi đuôi rẽ (Bold 168.3)
    ai = math.degrees(math.asin((yi - 138) / ri)); pi = (141 + ri * math.cos(math.radians(ai)), yi)
    xs = pi[0] - 12.2 * k
    co = (229.4, 247.9); u = (33.2, 15.9); L = math.hypot(*u); u = (u[0] / L, u[1] / L)
    bx, by = co[0] - c[0], co[1] - c[1]; bb = bx * u[0] + by * u[1]; cc = bx * bx + by * by - ri * ri
    s = -bb + math.sqrt(bb * bb - cc)
    s = min(s, -bb - math.sqrt(bb * bb - cc), key=lambda v: abs(v - (-36.8)))
    ci = (co[0] + s * u[0], co[1] + s * u[1]); ac = math.degrees(math.atan2(ci[1] - 138, ci[0] - 141))
    tg = (-math.sin(math.radians(ai)), math.cos(math.radians(ai)))
    cont = [('M', co), ('C', (205.2, 267.3), (174.5, 279), (141, 279)), ('C', (63.1, 279), (0, 215.9), (0, 138)),
            ('C', (0, 60.1), (63.1, -3), (141, -3)), ('C', (218.9, -3), (282, 60.1), (282, 138)),
            ('C', (282, 151.3), (280.1, 164.3), (276.7, 176.5)), ('C', (271.1, 196.1), (247, 209), (226.7, 209)),
            ('L', (183, 209)), ('L', (183, yt)), ('L', (xs, yt)),
            ('C', (xs + 5.3 * k, yt), (pi[0] + tg[0] * 5.3 * k, pi[1] + tg[1] * 5.3 * k), pi)]
    cont += _arc(c, ri, ai, ac - 360) + [('L', co)]
    a_ = oring('@a', P, lambda Q: (82 + _dl(Q, 40), 71, 188 - _dl(Q, 28), 211, K2(0.8453, 0.54),
                                   path(rect(122 - _dl(Q, 40), 71 + Q.F(28), 160 + _dl(Q, 28), 211 - Q.F(28), 60))))
    sl, sr, n = 186 - f28 / 2, 186 + f28 / 2, 9.6 * f28 / 28
    st1 = path(poly((sr, 179), (sr, 73), (sl + n, 73), (sl, 71 + f28 + 0.1), (sl, 179)))
    st2 = path(poly((sr, 103), (sr, 209), (sl + n, 209), (sl, 211 - f28 - 0.1), (sl, 103)))
    return U(path(cont), a_, st1, st2)


SYMS = {'$': g_dollar, '¢': g_cent, '€': g_euro, '£': g_pound, '?': g_quest, '§': g_section, '&': g_amp, '@': g_at}


# ---------- R21q: dấu câu, ngoặc, toán, ký hiệu dựng theo luật (trước ở symbols.py với số Bold cố định) ----------
# Toạ độ như chữ hoa (y xuống): 0 đường chữ hoa, 68 x-height, 172 giữa x-height, 138 trục toán, 276 chân, 348 descender.
# Thân V, thanh B, thanh mảnh E, chấm V × V; mọi khe / phần thò cố định; nét chéo đo vuông góc rồi co theo F.
def _xf(p, a=1, b=0, c=0, d=1, e=0, f=0):
    q = pathops.Path(); pen = q.getPen(); m = lambda t: (a * t[0] + c * t[1] + e, b * t[0] + d * t[1] + f)
    for cnt in p.contours:
        for op, pts in cnt.segments:
            if op == 'moveTo': pen.moveTo(m(pts[0]))
            elif op == 'lineTo': pen.lineTo(m(pts[0]))
            elif op == 'curveTo': pen.curveTo(*map(m, pts))
            elif op == 'qCurveTo': pen.qCurveTo(*map(m, pts))
            elif op == 'closePath': pen.closePath()
    return pathops.simplify(q, fix_winding=True)


def _mirror(p):
    x0, _, x1, _ = p.bounds; return _xf(p, a=-1, e=x0 + x1)


def _rot(p):
    x0, y0, x1, y1 = p.bounds; return _xf(p, a=-1, d=-1, e=x0 + x1, f=y0 + y1)


def _rbar(cx, cy, L, t, deg):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
    return path(poly(*[(cx + x * c - y * s, cy + x * s + y * c) for x, y in
                       ((-L / 2, -t / 2), (L / 2, -t / 2), (L / 2, t / 2), (-L / 2, t / 2))]))


def _vt(P, vt, dx, dy):
    """bề dày theo phương đứng của nét chéo dốc dy / dx có bề dày đứng vt ở Bold"""
    t = vt * math.cos(math.atan2(abs(dy), abs(dx)))
    return vt * P.F(t) / t


def _period(P): return path(rect(0, 276 - P.V, P.V, 276))


def _comma(P):
    V = P.V; w = slant_w(P, 28, 22, 44)          # R22b: đuôi = ½ V (ngang), đọc rõ nét
    return U(_period(P), path(poly((V - w, 276), (V, 276), (V - 22, 320), (V - 22 - w, 320))))


def _xdot(P): return path(rect(0, 68, P.V, 68 + P.V))


def _excl(P): return U(_period(P), path(rect(0, 0, P.V, 276 - P.V - 32)))


def _wedge(P, y0):
    """nháy: nêm cao 92, đầu trên F(64), đáy B, mép phải đứng"""
    qt, qb = P.F(64), P.B
    return path(poly((0, y0), (qt, y0), (qt, y0 + 92), (qt - qb, y0 + 92)))


def _pair(P, w): return U(w, _shift(w, P.F(64) + 19, 0))


def _paren(P):
    V, B = P.V, P.B; W = 92 - 2 * P.d; mid, ry = 158, 166; ri, rx = ry - B, W - V; kx, ky = 0.819, 0.5406
    return path([('M', (W, -8)), ('C', (W - kx * W, -8), (0, mid - ky * ry), (0, mid)),
                 ('C', (0, mid + ky * ry), (W - kx * W, 324), (W, 324)), ('L', (W, 324 - B)),
                 ('C', (W - kx * rx, 324 - B), (V, mid + ky * ri), (V, mid)),
                 ('C', (V, mid - ky * ri), (W - kx * rx, -8 + B), (W, -8 + B)), ('L', (W, -8))])


def _brack(P):
    V, B = P.V, P.B
    return U(path(rect(0, -8, V, 324)), path(rect(0, -8, 44 + V, -8 + B)), path(rect(0, 324 - B, 44 + V, 324)))


def _brace(P):
    """{ (R21r): một nét liền, thân V (đường tâm 68), tay / mấu dày B. Mọi khúc uốn là cung tròn compa bán kính ngoài 72
    (κ 0.5523), lòng uốn = 72 − V / 72 − B; nửa dưới = nửa trên lật quanh trục 158. Đầu tay cắt đứng, thò 8 sau cung;
    mấu giữa cắt đứng ở x 0; mép phải ở giữa là góc nhọn chủ ý nơi hai cung ngoài gặp nhau"""
    V, B, k, R, mid, top = P.V, P.B, 0.5523, 72, 158, -8
    a = 68 - V / 2; xt = a + R; xe = xt + 8
    ym = mid + B / 2 - R; xm = a + V - R
    rv, rb = R - V, R - B
    half = [('M', (xe, top)), ('L', (xt, top)), ('C', (xt - k * R, top), (a, top + R - k * R), (a, top + R)),
            ('L', (a, ym)), ('C', (a, ym + k * rb), (xm + k * rv, mid - B / 2), (xm, mid - B / 2)),
            ('L', (0, mid - B / 2)), ('L', (0, mid + B / 2)), ('L', (xm, mid + B / 2)),
            ('C', (xm + k * R, mid + B / 2), (a + V, ym + k * R), (a + V, ym)), ('L', (a + V, top + R)),
            ('C', (a + V, top + R - k * rb), (xt - k * rv, top + B), (xt, top + B)), ('L', (xe, top + B)), ('L', (xe, top))]
    lo = [(s[0],) + tuple((x, 2 * mid - y) for x, y in s[1:]) for s in half]
    return U(path(half), path(lo))


def _slash(P):
    w = slant_w(P, 58, 92, 308)
    return path(poly((0, 300), (w, 300), (92 + w, -8), (92, -8)))


def _math(P):
    """ký hiệu toán: rộng như số (94 + V), trục 138, ngang B, đứng V"""
    V, B, Wm = P.V, P.B, 94 + P.V; c = Wm / 2
    hb = lambda y: path(rect(0, y - B / 2, Wm, y + B / 2))
    g = {}
    g['+'] = U(hb(138), path(rect(c - V / 2, 138 - Wm / 2, c + V / 2, 138 + Wm / 2)))
    g['−'] = hb(138)
    g['='] = U(hb(138 - 16 - B / 2), hb(138 + 16 + B / 2))
    # R43b ≠: = + gạch chéo dốc như / (92 / 308), bề ngang như / (58 Bold → slant_w), tâm (c, 138);
    # đầu gạch vượt mép ngoài hai thanh NE_OV = 36 (cố định mọi weight) → nửa cao 16 + B + 36 (Bold 100)
    sw = slant_w(P, 58, 92, 308); sh_ = 16 + B + 36; sdx = 92 / 308 * sh_
    g['≠'] = U(g['='], path(poly((c - sdx - sw / 2, 138 + sh_), (c - sdx + sw / 2, 138 + sh_),
                                 (c + sdx + sw / 2, 138 - sh_), (c + sdx - sw / 2, 138 - sh_))))
    L = (Wm - 3) * math.sqrt(2) - B
    g['×'] = U(_rbar(c, 138, L, B, 45), _rbar(c, 138, L, B, -45))
    g['÷'] = U(hb(138), path(rect(c - V / 2, 138 - B / 2 - 24 - V, c + V / 2, 138 - B / 2 - 24)),
               path(rect(c - V / 2, 138 + B / 2 + 24, c + V / 2, 138 + B / 2 + 24 + V)))
    h = 66 * Wm / 150
    g['±'] = U(hb(114), path(rect(c - V / 2, 114 - h, c + V / 2, 114 + h)), path(rect(0, 276 - B, Wm, 276)))
    vt = _vt(P, 54, 150, 75)
    up = path(poly((0, 138 - vt / 2), (0, 138 + vt / 2), (Wm, 63 + vt / 2), (Wm, 63 - vt / 2)))
    lo = path(poly((0, 138 + vt / 2), (0, 138 - vt / 2), (Wm, 213 - vt / 2), (Wm, 213 + vt / 2)))
    g['<'] = U(up, lo); g['>'] = _mirror(g['<'])
    g['¬'] = U(hb(138), path(rect(Wm - V, 138 - B / 2, Wm, 218)))
    g.update(_arrows(P))
    return g


# R27 mũi tên: thân = thanh − (dày B, trục 138). R27c đầu theo mẫu designer (14/12): tay dốc dy/dx = 1.37 (≈ 54°),
# cắt NGANG, bề ngang mỗi tay = 1.03 B (= thân, 70 : 68 trong mẫu), đầu cao 4 B (nửa 2 B).
# Dài A = (94 + V) + 100 (tăng theo nét như ký hiệu toán). Đứng / chéo = xoay mũi tên ngang quanh tâm.
ARW_X, ARW_S, ARW_HK, ARW_WK = 100, 1.37, 2.0, 1.03


def _arrow_h(P, A, both=False):
    B = P.B; H = ARW_HK * B; w = ARW_WK * B; dx = H / ARW_S
    def head(xt):                                            # đầu nhọn tại x = xt, mở về bên trái
        return path(poly((xt, 138), (xt - dx, 138 - H), (xt - dx - w, 138 - H), (xt - w, 138),
                         (xt - dx - w, 138 + H), (xt - dx, 138 + H)))
    parts = [head(A), path(rect(w / 2 if both else 0, 138 - B / 2, A - w / 2, 138 + B / 2))]
    if both: parts.append(_mirror_x(head(A), A))
    return U(*parts)


def _mirror_x(p, W):
    return _xf_path(p, -1, 0, 0, 1, W, 0)


def _xf_path(p, a, b, c, d, e, f):
    from fontTools.pens.transformPen import TransformPen
    q = pathops.Path(); p.draw(TransformPen(q.getPen(), (a, b, c, d, e, f))); return q


def _rot_c(p, deg, cx, cy):
    r = math.radians(deg); co, si = math.cos(r), math.sin(r)
    q = _xf_path(p, co, si, -si, co, cx - cx * co + cy * si, cy - cx * si - cy * co)
    b = q.bounds; return _shift(q, -b[0], 0)


def _arrows(P):
    A = 94 + P.V + ARW_X; g = {}
    r = _arrow_h(P, A); cx = A / 2
    g['→'] = r; g['←'] = _mirror_x(r, A)
    g['↔'] = _arrow_h(P, A + 60, both=True)
    g['↓'] = _rot_c(r, 90, cx, 138); g['↑'] = _rot_c(r, -90, cx, 138)
    g['↕'] = _rot_c(_arrow_h(P, A + 60, both=True), 90, (A + 60) / 2, 138)   # = ↔ dựng đứng (thò như ngoặc)
    d = _arrow_h(P, A * 0.86); dc = A * 0.43
    for ch, deg in (('↘', 45), ('↙', 135), ('↖', -135), ('↗', -45)):
        q = _rot_c(d, deg, dc, 138); b = q.bounds; g[ch] = _shift(q, 0, 138 - (b[1] + b[3]) / 2)   # tâm hộp trên trục 138
    return g


def _caret(P):
    w = slant_w(P, 54, 45, 120); yi = 120 - (75 - w) * 120 / 45
    return path(poly((0, 120), (45, 0), (105, 0), (150, 120), (150 - w, 120), (75, yi), (w, 120)))


def _hash(P):
    """# (R21r): hai nét nghiêng 13.3° (lệch 56 trên cao 236, tâm 42 / 114 ở trục 138), dày vuông góc F(40);
    hai thanh ngang F(40) tâm 96 / 180, thò 22 ra ngoài mép nét nghiêng ở cao độ của thanh"""
    f = P.F(40); dx, y0, y1 = 56, 20, 256
    w = f / math.cos(math.atan2(dx, y1 - y0))             # bề ngang nét nghiêng
    cx = lambda x, y: x + dx * (138 - y) / (y1 - y0)       # tâm nét nghiêng ở cao độ y
    v = lambda x: path(poly((cx(x, y0) - w / 2, y0), (cx(x, y0) + w / 2, y0), (cx(x, y1) + w / 2, y1), (cx(x, y1) - w / 2, y1)))
    h = lambda y: path(rect(cx(42, y) - w / 2 - 22, y - f / 2, cx(114, y) + w / 2 + 22, y + f / 2))
    return U(v(42), v(114), h(96), h(180))


def _ring_s(x0, y0, x1, y1, sx, sy):
    return X(path(ellipse(x0, y0, x1, y1, 0.819, 0.5406)), path(rect(x0 + sx, y0 + sy, x1 - sx, y1 - sy, 60)))


def _percent(P, n=2):
    sx, sy = P.F(28), P.F(30); w = slant_w(P, 46, 180, 276)
    ps = [_ring_s(0, 0, 84, 128, sx, sy), _ring_s(116, 148, 200, 276, sx, sy),
          path(poly((10, 276), (10 + w, 276), (190, 0), (190 - w, 0)))]
    if n == 3: ps.append(_ring_s(216, 148, 300, 276, sx, sy))
    return U(*ps)


def _circ_big(P):
    """vòng lớn của © ® (như @): tròn r 141 cố định, nét F(32) vào trong"""
    ri = 141 - P.F(32)
    return X(path(ellipse(0, -3, 282, 279, 0.5523, 0.5523)), path(ellipse(141 - ri, 138 - ri, 141 + ri, 138 + ri, 0.5523, 0.5523)))


def _small_c(P, x0):
    o = D(_ring_s(x0, 68, x0 + 118, 208, P.F(40), P.F(28)), path(rect(x0 + 59, 122, x0 + 130, 154)))
    return o


def _small_R(P, x0):
    # R35: theo R mới — bụng sâu 156/276 của chữ (68..147), chân dựng đứng dốc 32/158, mọc từ thành bụng
    sv = P.F(40); yb = 147; top, bot, rr = 68 + P.F(24), yb - P.F(24), x0 + 112 - P.F(34)
    r = (bot - top) / 2
    bowl = U(path(rect(x0, 68, x0 + 71, yb)), D(path(ellipse(x0 + 30, 68, x0 + 112, yb, 0.819, 0.5406)), path(rect(x0 - 10, 60, x0 + 71, yb + 6))))
    cnt = U(path(rect(x0 + sv, top, rr - r, bot)), path(ellipse(rr - 2 * r, top, rr, bot, 0.5523, 0.5523)))
    dx = 70 * 32 / 158; w = slant_w(P, 42, dx, 70)
    leg = path(poly((x0 + 95 - dx - w / 2, 138), (x0 + 95 - dx + w / 2, 138), (x0 + 95 + w / 2, 208), (x0 + 95 - w / 2, 208)))
    return U(path(rect(x0, 68, x0 + sv, 208)), D(bowl, cnt), leg)


def _tm(P):
    sv, sh = P.F(40), P.F(32)
    tT = U(path(rect(0, 0, 100, sh)), path(rect(50 - sv / 2, 0, 50 + sv / 2, 140)))
    mx, MW = 118, 150
    def fx(x):
        if x <= 56: return mx + x * sv / 56
        if x <= 117: return mx + sv + (x - 56) * (MW - 2 * sv) / 61
        return mx + MW - sv + (x - 117) * sv / 56
    M = [(0, 0), (56, 0), (86.5, 168.359), (117, 0), (173, 0), (173, 276), (117, 276), (121.5, 151.8),
         (102.5, 256.68), (70.5, 256.68), (51.5, 151.8), (56, 276), (0, 276)]
    tM = path(poly(*[(fx(x), y * 140 / 276) for x, y in M]))
    return U(tT, tM)


def _guil(P):
    vt = _vt(P, 58, 84, 56)
    up = path(poly((0, 172 - vt / 2), (0, 172 + vt / 2), (84, 116 + vt / 2), (84, 116 - vt / 2)))
    lo = path(poly((0, 172 + vt / 2), (0, 172 - vt / 2), (84, 228 - vt / 2), (84, 228 + vt / 2)))
    return U(up, lo)


def g_pilcrow(P):
    f = P.F(40)
    bowl = D(path(ellipse(0, 0, 200, 140, 0.819, 0.5406)), path(rect(120 - f / 2, -10, 260, 150)))
    return U(bowl, path(rect(120 - f / 2, 0, 120 + f / 2, 324)), path(rect(180 - f / 2, 0, 180 + f / 2, 324)),
             path(rect(120 - f / 2, 0, 180 + f / 2, P.B)))


def g_yen(P):
    E = P.E; y1, y2 = 189 - 11 - E / 2, 189 + 11 + E / 2
    return U(g_Y(P), path(rect(14, y1 - E / 2, 142, y1 + E / 2)), path(rect(14, y2 - E / 2, 142, y2 + E / 2)))


def _punct(P):
    g = {}
    g['.'] = _period(P); g[','] = _comma(P)
    g[':'] = U(_period(P), _xdot(P)); g[';'] = U(_comma(P), _xdot(P))
    g['…'] = U(*(_shift(_period(P), k * (P.V + 32), 0) for k in range(3)))
    g['!'] = _excl(P); g['¡'] = _rot180(_excl(P), P.V, 344)
    g['¿'] = _rot180(g_quest(P), 94 + P.V, 344)
    rq = _wedge(P, 0)
    g["'"] = rq; g['"'] = _pair(P, rq)                  # nháy thẳng (máy chữ) giữ nêm
    # R54 (designer 18/12: chọn "nháy đầu tròn — dấu phẩy nâng lên"): ’ = chính dấu phẩy (R22b; Rounded RD7 đầu tròn)
    # nâng cho đỉnh đầu chấm ở đường chữ hoa; ‘ = ’ xoay 180° trong cùng dải; ‚ = dấu phẩy; cặp “ ” „ cách nhau 19 px
    cm = _comma(P); cb = cm.bounds
    rq2 = _shift(cm, 0, -cb[1]); lq2 = _rot180(rq2, cb[0] + cb[2], cb[3] - cb[1])
    pr = lambda q: U(q, _shift(q, P.V + 19, 0))
    g['’'] = rq2; g['‘'] = lq2; g['”'] = pr(rq2); g['“'] = pr(lq2)
    g['‚'] = cm; g['„'] = pr(cm)
    hy = lambda w: path(rect(0, 172 - P.B / 2, w, 172 + P.B / 2))
    g['-'], g['–'], g['—'] = hy(80 - 2 * P.d), hy(150), hy(300)
    g['_'] = path(rect(0, 348 - P.B, 150, 348))
    g['['] = _brack(P); g['('] = _paren(P); g['{'] = _brace(P)
    for a, b in ('[]', '()', '{}'): g[b] = _mirror(g[a])
    g['/'] = _slash(P); g['\\'] = _mirror(g['/'])
    g['|'] = path(rect(0, -14, P.V, 348)); g['¦'] = U(path(rect(0, -14, P.V, 151)), path(rect(0, 183, P.V, 348)))
    g.update(_math(P)); g['^'] = _caret(P); g['#'] = _hash(P)
    g['*'] = U(*(_rbar(70, 70, 140, P.F(40), a) for a in (90, 30, 150)))
    g['°'] = _ring_s(0, 0, 92, 96, P.F(28), P.F(28))
    s = 32 + P.V; g['•'] = path(rect(0, 172 - s / 2, s, 172 + s / 2)); g['·'] = path(rect(0, 172 - P.V / 2, P.V, 172 + P.V / 2))
    g['%'] = _percent(P); g['‰'] = _percent(P, 3)
    g['©'] = U(_circ_big(P), _small_c(P, 82)); g['®'] = U(_circ_big(P), _small_R(P, 83)); g['™'] = _tm(P)
    gl = _guil(P); g['‹'] = gl; g['›'] = _mirror(gl); g['«'] = U(gl, _shift(gl, 100, 0)); g['»'] = _mirror(g['«'])
    g['¶'] = g_pilcrow(P); g['¥'] = g_yen(P)
    return g


_PC = {}
def punct(ch, P):
    if P.w not in _PC: _PC[P.w] = _punct(P)
    return _PC[P.w][ch]


PUNCT_CHARS = ".,:;…!¡¿'’‘\"”“‚„-–—_[](){}/\\|¦+−=≠×÷±<>¬^#*°•·%‰©®™‹›«»¶¥←↑→↓↔↕↖↗↘↙"
for _c in PUNCT_CHARS:
    SYMS[_c] = (lambda c: (lambda P: punct(c, P)))(_c)


# =====================================================================================================
# DẤU (R21t). Khung 2516:10349 hàng 2. Toạ độ: hộp dấu Bold, gốc trên-trái. Nét dấu dày 17 (vuông góc) → F(17);
# hai mép của mỗi nét dời đối xứng về đường tâm; vết cắt và vị trí trong tổ hợp cố định. Dùng chung chữ hoa / thường.
# =====================================================================================================
def _thin(contour, pairs, t, P, k=1.0):
    """dời từng cặp điểm đối diện (hai mép một nét) về nhau: khoảng cách × k · F(t) / t"""
    A = [s[-1] for s in contour]; off = [(0.0, 0.0)] * len(A); f = k * P.F(t) / t
    for i, j in pairs:
        v = (A[j][0] - A[i][0], A[j][1] - A[i][1]); s = (1 - f) / 2
        off[i] = (v[0] * s, v[1] * s); off[j] = (-v[0] * s, -v[1] * s)
    off[-1] = off[0]
    return remap(contour, off)


GRAVE_BAND = [('M', (57, 20.9)), ('L', (-56.4, -20.7)), ('L', (-56.4, -3.6)), ('L', (57, 38)), ('L', (57, 20.9))]
CIRC_BAND = [('M', (-10, 18.8)), ('L', (42, 0)), ('L', (42, 17.2)), ('L', (-10, 36)), ('L', (-10, 18.8))]
HOOK_M = [('M', (17.2, 1.2)), ('C', (39.9, -6.1), (58.0, 21.1), (42.2, 39.2)), ('L', (24.6, 59.1)), ('L', (11.9, 47.9)),
          ('L', (29.4, 28.0)), ('C', (33.7, 23.0), (28.8, 15.3), (22.4, 17.4)), ('L', (5.2, 22.9)), ('L', (0, 6.7)),
          ('L', (17.2, 1.2))]
TILDE_M = [('M', (79.5, 14.1)), ('L', (64.6, 24.1)), ('C', (56.0, 29.9), (44.3, 29.9), (35.7, 24.1)), ('L', (30.5, 20.6)),
           ('C', (27.7, 18.7), (23.4, 18.7), (20.6, 20.6)), ('L', (9.5, 28.1)), ('L', (0, 14.0)), ('L', (11.1, 6.5)),
           ('C', (19.7, 0.8), (31.4, 0.8), (40.0, 6.5)), ('L', (45.2, 10.0)), ('C', (48.0, 11.9), (52.3, 11.9), (55.1, 10.0)),
           ('L', (70.0, 0)), ('L', (79.5, 14.1))]
BREVE_M = [('M', (79.2, 10.7)), ('L', (76.4, 14.2)), ('C', (67.4, 25.4), (53.9, 31.8), (39.6, 31.8)),
           ('C', (25.3, 31.8), (11.8, 25.4), (2.9, 14.2)), ('L', (0, 10.7)), ('L', (13.2, 0)), ('L', (16.1, 3.6)),
           ('C', (21.8, 10.7), (30.5, 14.8), (39.6, 14.8)), ('C', (48.8, 14.8), (57.4, 10.7), (63.1, 3.6)), ('L', (66, 0)),
           ('L', (79.2, 10.7))]
HORN_M = [('M', (28, 48)), ('C', (14, 48), (0, 48), (0, 48)), ('L', (0, 28)), ('L', (30, 28)), ('L', (30, 0)),
          ('L', (58, 0)), ('C', (58, 0), (58, 9), (58, 18)), ('C', (58, 34.569), (44.569, 48), (28, 48))]   # khung 2516:14683, góc r30


def m_grave(P):
    """huyền: thanh dốc 20.1°, dày 16.1, cắt đứng ở x 0 (hộp 57 × 38)"""
    return D(path(_thin(GRAVE_BAND, [(0, 3), (1, 2)], 16.1, P)), path(rect(-84, -62, 0, 45)))


def m_acute(P): return _xf(m_grave(P), a=-1, e=57)


def m_circ(P):
    """mũ: hai thanh dốc 19.9°, dày 16.2, gặp nhau ở đỉnh x 42; hai đầu cắt đứng ở x 0 / 83"""
    l = path(_thin(CIRC_BAND, [(0, 3), (1, 2)], 16.2, P))
    r = path(_thin([(s[0],) + tuple((83 - x if x != 42 else 42, y) for x, y in s[1:]) for s in CIRC_BAND], [(0, 3), (1, 2)], 16.2, P))
    return D(U(l, r), path(rect(-34, -29, 0, 61)), path(rect(83, -29, 117, 61)))


def m_hook(P):
    """hỏi: móc ? thu nhỏ, nét 17, chân cắt ngang ở y 39"""
    return D(path(_thin(HOOK_M, [(0, 5), (1, 4), (2, 3), (6, 7)], 17, P)), path(rect(-3.2, 39, 47.3, 77)))


def m_tilde(P):
    """ngã: sóng nét đều 17, hai đầu cắt vuông góc"""
    return path(_thin(TILDE_M, [(0, 11), (1, 10), (2, 9), (3, 8), (4, 7), (5, 6)], 17, P))


def m_breve(P):
    """trăng: nửa elip nét đều 17, hai đầu cắt vuông góc"""
    return path(_thin(BREVE_M, [(0, 9), (1, 8), (2, 7), (3, 6), (4, 5)], 17, P))


def m_dotbelow(P):
    """nặng: V × F(17)"""
    return path(rect(0, 0, P.V, P.F(17)))


def m_horn(P):
    """móc ơ / ư: thân F(28) đường tâm 44, tay F(20) (mép dưới 48 cố định — chỗ chôn vào chữ)"""
    r28, r20 = 28 - P.F(28), 20 - P.F(20)
    o = [(0, 0), (0, 0), (0, r20), (r28 / 2, r20), (r28 / 2, 0), (-r28 / 2, 0), (-r28 / 2, 0), (0, 0)]
    return path(remap(HORN_M, o))


def horn_place(ch, P, glyph):
    """R21t: vị trí móc trong toạ độ chữ. Ư ư: mép trái thân móc trùng mép phải chữ (bám sát như Bold, mọi weight).
    Ơ ơ: mép phải thân móc cách mép phải chữ 1. Đáy móc = đường chữ hoa / x-height + 20 → ơ ư, Ơ Ư cao bằng nhau."""
    r28 = 28 - P.F(28); right = glyph.bounds[2]
    dx = right - (30 + r28 / 2) if ch in 'Uu' else right - 1 - (58 - r28 / 2)
    dy = (3 if ch.islower() else 0) + 20 - 48
    return dx, dy


# tổ hợp: (dấu thanh, vị trí), (dấu mũ / trăng, vị trí) — khung 2516:10349 (R23c: Ẩ Ẫ Ẳ Ẵ đo lại theo khung)
MARK_COMBO = {'circ+grave': (('grave', 26, 0), ('circ', 0, 35)), 'circ+acute': (('acute', 0, 0), ('circ', 0, 35)),
              'circ+hook': (('hook', 49, 0), ('circ', 0, 37.45)), 'circ+tilde': (('tilde', 1, 0), ('circ', 0, 32)),
              'breve+grave': (('grave', 0, 0), ('breve', 3, 31)), 'breve+acute': (('acute', 25, 0), ('breve', 0, 31)),
              'breve+hook': (('hook', 9, 0), ('breve', 0, 38)), 'breve+tilde': (('tilde', 0, 0), ('breve', 3, 31))}
MARKS = {'grave': m_grave, 'acute': m_acute, 'circ': m_circ, 'hook': m_hook, 'tilde': m_tilde, 'breve': m_breve,
         'dotbelow': m_dotbelow, 'horn': m_horn}
for _k, _v in MARK_COMBO.items():
    MARKS[_k] = (lambda v: (lambda P: U(*(_shift(MARKS[n](P), x, y) for n, x, y in v))))(_v)


def g_asciitilde(P):
    """~: sóng dấu ngã phóng 1.9 lần, nét 32.3 → F(32.3), tâm ở trục toán 138"""
    c = [(s[0],) + tuple((x * 1.9, y * 1.9) for x, y in s[1:]) for s in TILDE_M]
    p = path(_thin(c, [(0, 11), (1, 10), (2, 9), (3, 8), (4, 7), (5, 6)], 32.3, P)); b = p.bounds
    return _shift(p, -b[0], 138 - (b[1] + b[3]) / 2)


SYMS['~'] = g_asciitilde


def g_infinity(P):
    """R41 ∞: hai vòng o (tay nắm 0.6853, lòng viên thuốc) cao = rộng = 94 + V như ký hiệu toán, tâm ở trục toán 138;
    vòng phải dời 94 (= rộng − V) nên hai vòng chung một thân đứng ở giữa. Rộng 188 + V."""
    def geo(Q):
        W = 94 + Q.V; y0, y1 = 138 - W / 2, 138 + W / 2
        return (0, y0, W, y1, K2(0.6853), path(rect(Q.V, y0 + Q.B, 94, y1 - Q.B, 60)))
    ring_ = oring('∞', P, geo)
    return U(ring_, _shift(ring_, 94, 0))


SYMS['∞'] = g_infinity
SYMS['`'] = m_grave
SYMS['´'] = m_acute


# ---------- R21u: logomark (khung 2516:14769) → U+E000 (vùng dùng riêng). Một hình cho mọi weight (nhận diện thương hiệu);
# đặt như trong khung: đỉnh 82.5 dưới đường chữ hoa, đáy 21.5 trên chân (tâm ≈ tâm x-height). ----------
LOGO_UP = [('M', (193.5, 32.908)), ('C', (171.921, 61.616), (136.613, 80.338), (96.75, 80.338)),
           ('C', (56.887, 80.338), (21.579, 61.616), (0, 32.908)), ('L', (48.375, 0)),
           ('C', (59.164, 14.354), (76.818, 23.715), (96.75, 23.715)),
           ('C', (116.682, 23.715), (134.336, 14.354), (145.125, 0)), ('L', (193.5, 32.908))]


def g_logo(P):
    up = [(s[0],) + tuple((x, y + 82.5) for x, y in s[1:]) for s in LOGO_UP]
    lo = [(s[0],) + tuple((193.5 - x, 172 - y + 82.5) for x, y in s[1:]) for s in LOGO_UP]   # nửa dưới = xoay 180°
    return U(path(up), path(lo))


LOGO_CAP = [('M', (265.0, 44.962)), ('C', (235.447, 84.184), (187.093, 109.764), (132.5, 109.764)),
            ('C', (77.907, 109.764), (29.553, 84.184), (0, 44.962)), ('L', (66.25, 0)),
            ('C', (81.026, 19.611), (105.203, 32.401), (132.5, 32.401)),
            ('C', (159.797, 32.401), (183.974, 19.611), (198.749, 0)), ('L', (265.0, 44.962))]   # khung 2516:14769 (bản hoa)


def g_logo_cap(P):
    """bản chữ hoa (khung 2516:14769 sau khi designer đổi cỡ, 265 × 235 = bản thường × 1.366): canh giữa chữ hoa,
    đỉnh 21 dưới đường chữ hoa, đáy 20 trên chân. `case` đổi U+E000 → U+E001."""
    up = [(s[0],) + tuple((x, y + 21) for x, y in s[1:]) for s in LOGO_CAP]
    lo = [(s[0],) + tuple((265 - x, 235 - y + 21) for x, y in s[1:]) for s in LOGO_CAP]
    return U(path(up), path(lo))


SYMS['\ue000'] = g_logo      # bản thường (khung trước khi đổi cỡ: 193.5 × 172, tâm x-height)
SYMS['\ue001'] = g_logo_cap


# ---------- R21w: chữ ghép ft tt tf TT (khung 2516:10349 hàng 2 · TT trong LATTE 11376 / 11380) ----------
def _lig_off(P):
    """ft tt tf: mép trái thân chữ sau = mũi cờ chữ trước (114 − 2d), thân bắt đầu ở 20 → gốc cách 94 − 2d"""
    return 94 - 2 * P.d


def g_lig_ft(P):
    """ft (R21y, designer): f và t giữ đúng kích thước như chữ rời, chỉ đặt sát (gốc t cách 94 − 2d).
    Ở Bold, góc dưới-phải khối cờ f chạm góc trên-trái thân t (bậc)"""
    return U(g_f(P), _shift(g_t(P), _lig_off(P), 0))


def g_lig_tt(P):
    return U(g_t(P), _shift(g_t(P), _lig_off(P), 0))


def g_lig_tf(P):
    return U(g_t(P), _shift(g_f(P), _lig_off(P), 0))


def g_lig_TT(P):
    """TT: mép trái thanh T2 = mép phải thân T1 → gốc cách V + 40, khe hai thân 40 cố định, thanh liền"""
    return U(g_T(P), _shift(g_T(P), P.V + 40, 0))


def LIG_OFF(w): return _lig_off(P(w))


def g_lig_ff(P):
    """ff (designer 14/12: "cặp ff đâu"): như ft / tt / tf — hai f giữ đúng kích thước chữ rời, gốc f sau cách
    94 − 2d (mũi cờ f trước = mép trái thân f sau)"""
    return U(g_f(P), _shift(g_f(P), _lig_off(P), 0))


LIGS = {'f_f': g_lig_ff, 'f_t': g_lig_ft, 't_t': g_lig_tt, 't_f': g_lig_tf, 'T_T': g_lig_TT}


GLYPHS = {'H': g_H, 'O': g_O, 'o': g_o, 'n': g_n, 'a': g_a, 'e': g_e, 'k': g_k, 's': g_s, '2': g_2}


def _shift(p, dx, dy):
    q = pathops.Path(); pen = q.getPen()
    for c in p.contours:
        for op, pts in c.segments:
            pts = [(x + dx, y + dy) for x, y in pts]
            if op == 'moveTo': pen.moveTo(pts[0])
            elif op == 'lineTo': pen.lineTo(pts[0])
            elif op == 'curveTo': pen.curveTo(*pts)
            elif op == 'qCurveTo': pen.qCurveTo(*pts)
            elif op == 'closePath': pen.closePath()
    return q


# =====================================================================================================
# ZenDS Sans (R23): bộ dấu khung 2541:14824 — nét dày 27 (vuông góc) ở Bold → F(27); chữ dùng chung với Display.
# Toạ độ: hộp dấu Bold Figma, gốc trên-trái. STYLE = 'display' | 'sans' (build đặt trước khi dựng).
# =====================================================================================================
STYLE = 'display'
S_GRAVE = [('M', (57, 20.895)), ('L', (57, 48.001)), ('L', (0, 27.106)), ('L', (0, 0)), ('L', (57, 20.895))]
S_CIRC = [('M', (0, 15.112)), ('L', (0, 42.313)), ('L', (41, 27.201)), ('L', (83, 42.385)), ('L', (83, 15.184)),
          ('L', (41, 0)), ('L', (0, 15.112))]
S_BREVE = [('M', (94.5, 23.383)), ('L', (86, 28.29)), ('C', (62.021, 42.134), (32.479, 42.134), (8.5, 28.29)),
           ('L', (0, 23.383)), ('L', (13.5, 0)), ('L', (22, 4.907)), ('C', (37.625, 13.928), (56.875, 13.928), (72.5, 4.907)),
           ('L', (81, 0)), ('L', (94.5, 23.383))]
S_TILDE = [('M', (100.273, 22.92)), ('L', (85.489, 32.126)), ('C', (72.407, 40.273), (54.152, 39.653), (41.866, 30.13)),
           ('C', (38.802, 27.755), (32.867, 27.34), (29.057, 29.713)), ('L', (14.273, 38.92)), ('L', (0, 16)),
           ('L', (14.784, 6.794)), ('C', (27.867, -1.353), (46.121, -0.733), (58.407, 8.79)),
           ('C', (61.471, 11.165), (67.406, 11.58), (71.217, 9.207)), ('L', (86, 0)), ('L', (100.273, 22.92))]
S_HOOK = [('M', (21.56, 0.723)), ('C', (33.043, -1.913), (44.964, 2.795), (51.549, 12.565)),
          ('C', (58.055, 22.22), (58.031, 34.862), (51.487, 44.491)), ('L', (42.593, 57.578)), ('L', (9.948, 57.578)),
          ('L', (29.156, 29.314)), ('C', (29.496, 28.814), (29.497, 28.157), (29.159, 27.655)),
          ('C', (28.817, 27.147), (28.198, 26.902), (27.601, 27.039)), ('L', (6.041, 31.988)), ('L', (0, 5.672)),
          ('L', (21.56, 0.723))]
# móc dưới: đường tâm nét 27, đầu nét cắt bằng (2541:15773 ţ · 2541:15772 ų), gốc = đầu nét trên (trong chữ)
S_CED = [(28.5, 0), ('L', (18, 20.5)), ('L', (41.705, 36.494)), ('C', (45.713, 39.199), (47.598, 44.124), (46.42, 48.813)),
         ('C', (45.137, 53.92), (40.546, 57.5), (35.281, 57.5)), ('L', (0, 57.5))]
S_OGO = [(22.398, 0), ('L', (1.924, 35.463)), ('C', (0.059, 38.694), (-0.476, 42.523), (0.433, 46.14)),
         ('C', (2.036, 52.524), (7.776, 57), (14.358, 57)), ('L', (41.399, 57))]


S_MK = 24 / 27                                      # R23k: nét dấu Sans mỏng đi (Bold 27 → 24 px), trừ râu ư ơ
def s_grave(P): return path(_thin(S_GRAVE, [(0, 1), (3, 2)], 25.45, P, S_MK))
def s_acute(P): return _xf(s_grave(P), a=-1, e=57)
def s_circ(P): return path(_thin(S_CIRC, [(0, 1), (5, 2), (4, 3)], 25.5, P, S_MK))
def s_breve(P): return path(_thin(S_BREVE, [(0, 7), (1, 6), (2, 5), (3, 4)], 27, P, S_MK))
def s_tilde(P): return path(_thin(S_TILDE, [(0, 9), (1, 8), (2, 7), (3, 6), (4, 5)], 27, P, S_MK))
def s_hook(P): return path(_thin(S_HOOK, [(0, 7), (1, 6), (2, 5), (3, 4), (9, 8)], 27, P, S_MK))
def s_dotbelow(P): return path(rect(0, 0, P.V, S_MK * P.F(27)))


def _isect(p, d, q, e):
    den = d[0] * e[1] - d[1] * e[0]
    if abs(den) < 1e-9: return None
    t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
    return (p[0] + d[0] * t, p[1] + d[1] * t)


def _offset_side(start, segs, h):
    """dời đường tâm sang trái h (Tiller–Hanson: dời từng cạnh của đa giác điều khiển); nối góc = vát nhọn (miter)"""
    out = []; p0 = start
    for s in segs:
        pts = [p0] + list(s[1:])
        edges = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1) if math.dist(pts[i], pts[i + 1]) > 1e-6]
        def off(e):
            (a, b) = e; L = math.dist(a, b); n = (-(b[1] - a[1]) / L * h, (b[0] - a[0]) / L * h)
            return (a[0] + n[0], a[1] + n[1]), (b[0] - a[0], b[1] - a[1])
        oe = [off(e) for e in edges]
        first = oe[0][0]; last = (edges[-1][1][0] + oe[-1][0][0] - edges[-1][0][0], edges[-1][1][1] + oe[-1][0][1] - edges[-1][0][1])
        if s[0] == 'L': seg = ['L', first, last]
        else:
            if len(oe) == 3:
                c1 = _isect(*oe[0], *oe[1]) or (s[1][0] + first[0] - p0[0], s[1][1] + first[1] - p0[1])
                c2 = _isect(*oe[1], *oe[2]) or (s[2][0] + last[0] - s[3][0], s[2][1] + last[1] - s[3][1])
            else:
                c1 = (s[1][0] + first[0] - p0[0], s[1][1] + first[1] - p0[1]); c2 = (s[2][0] + last[0] - s[3][0], s[2][1] + last[1] - s[3][1])
            seg = ['C', first, c1, c2, last]
        out.append((seg, oe[0], oe[-1])); p0 = s[-1]
    for i in range(1, len(out)):                          # góc không trơn → miter
        a, b = out[i - 1], out[i]
        if math.dist(a[0][-1], b[0][1]) > 1e-3:
            m = _isect(a[2][0], a[2][1], b[1][0], b[1][1])
            if m: a[0][-1] = m; b[0][1] = m
    return out


def stroke(start, segs, w):
    """đường tâm → contour khép kín nét dày w, hai đầu cắt bằng"""
    L = _offset_side(start, segs, w / 2)
    pts = [start] + [s[-1] for s in segs]                 # đường tâm đảo chiều
    rsegs = []
    for i in range(len(segs) - 1, -1, -1):
        s = segs[i]; rsegs.append(('L', pts[i]) if s[0] == 'L' else ('C', s[2], s[1], pts[i]))
    Rr = _offset_side(pts[-1], rsegs, w / 2)
    c = [('M', L[0][0][1])]
    for seg, _, _ in L: c.append(('L', seg[-1]) if seg[0] == 'L' else ('C', seg[2], seg[3], seg[-1]))
    c.append(('L', Rr[0][0][1]))
    for seg, _, _ in Rr: c.append(('L', seg[-1]) if seg[0] == 'L' else ('C', seg[2], seg[3], seg[-1]))
    c.append(('L', L[0][0][1]))
    return path(c)


S_MARK_COMBO = {'circ+acute': (('acute', 0, 0), ('circ', 0, 43)), 'circ+grave': (('grave', 26, 0), ('circ', 0, 43)),
                'circ+hook': (('hook', 61, 0), ('circ', 0, 53.65)), 'circ+hook.lc': (('hook', 61, 0), ('circ', 0, 55.65)), 'circ+tilde': (('tilde', 0, 0), ('circ', 9, 40)),
                'breve+acute': (('acute', 22.75, 0), ('breve', 0, 46)), 'breve+grave': (('grave', 15, 0), ('breve', 0, 46)),
                'breve+hook': (('hook', 19, 0), ('breve', 0, 55)), 'breve+tilde': (('tilde', 0, 0), ('breve', 3, 43))}
# khe dấu–chữ (px, đo ở khung 2541:14824): hoa sát kiểu măng-sét, thường thoáng hơn
S_GAP_ADD = 2                                       # R23d: dấu Sans xa chữ thêm 2 px (giữ chênh lệch giữa các dấu)
S_GAP = {cap: {k: v + S_GAP_ADD for k, v in t.items()} for cap, t in
         {True: {'grave': 4, 'acute': 4, 'circ': 2.6, 'breve': 5.3, 'tilde': 11.5, 'hook': 12.4, None: 4.6},
          False: {'circ': 6.6, 'hook': 10.4, 'tilde': 14.1, None: 10.6}}.items()}   # R23g / R23h: mũ thấp xuống (hoa 2, thường 4 px)
_DISPLAY = None


def set_style(st):
    """đổi bộ dấu: 'display' (R21t) | 'sans' (R23)"""
    global STYLE, _DISPLAY, MARK_COMBO
    if _DISPLAY is None: _DISPLAY = (dict(MARKS), dict(MARK_COMBO))
    STYLE = st
    MARKS.clear(); MARK_COMBO = {}
    if st == 'sans':
        MARKS.update(grave=s_grave, acute=s_acute, circ=s_circ, hook=s_hook, tilde=s_tilde, breve=s_breve,
                     dotbelow=s_dotbelow, horn=m_horn)
        MARK_COMBO = dict(S_MARK_COMBO)
        for k, v in MARK_COMBO.items():
            MARKS[k] = (lambda v: (lambda P: U(*(_shift(MARKS[n](P), x, y) for n, x, y in v))))(v)
    else:
        MARKS.update(_DISPLAY[0]); MARK_COMBO = dict(_DISPLAY[1])

# ---------- R50 (Figma 2641:29): ß thường / ẞ hoa ----------
def _svgc(d, dy=0):
    """path SVG tuyệt đối M/L/C/Z (xuất từ Figma) → các contour dạng remap (khép kín: neo cuối = neo đầu)"""
    import re
    tk = re.findall(r'[MLCZ]|-?[\d.]+(?:e-?\d+)?', d); out, cur, i = [], None, 0
    num = lambda: float(tk[i])
    while i < len(tk):
        t = tk[i]; i += 1
        if t == 'M':
            cur = [('M', (float(tk[i]), float(tk[i + 1]) + dy))]; i += 2; out.append(cur)
        elif t == 'L':
            cur.append(('L', (float(tk[i]), float(tk[i + 1]) + dy))); i += 2
        elif t == 'C':
            q = [(float(tk[i + 2 * k]), float(tk[i + 2 * k + 1]) + dy) for k in range(3)]; i += 6
            cur.append(('C', q[0], q[1], q[2]))
        elif t == 'Z':
            if math.dist(cur[-1][-1], cur[0][1]) > 1e-3: cur.append(('L', cur[0][1]))
    return out


# R52b: lòng bụng trên cũng vậy — đỉnh (76, 51.14) dưới đỉnh vòm ngoài, cực phải (94, 76) ngang cực phải ngoài
# (150, 76), ba cung ¼ elip κ 0.5523 (bỏ tay nắm dò R51 — lòng đã đều nét theo vòm).
# R52: lòng bụng dưới — thành phải cong theo mép ngoài: cực phải (102, 198) ngang cực phải mép ngoài (158, 198), bỏ
# đoạn thẳng; hai cung ¼ elip κ 0.5523: lên nóc lòng (60, 159), xuống đầu đuôi (80, 228.94) nằm ngang
# (Figma: thành phải gần thẳng 170–196, cung xuống đuôi gắt, đầu đuôi dốc 0.26)
# ß: hai bụng, thân trái cao bằng hoa (đỉnh vòm vượt 3), đuôi bụng dưới cắt dọc cách thân 24
ESZ_FIG = ("M 76 0 C 120.5 0 150 26.5 150 76 C 150 98.30705833435059 140.95209121704102 120.2757396697998 121.953125 "
           "133.666015625 C 146.41214561462402 148.31864643096924 158 170.56585311889648 158 198 C 157.9999988245362 "
           "238.02986907958984 133.33054733276367 271.27603483200073 80 277.8271484375 L 80 228.9375 C 92.1506 228.9375 "
           "102 215.0868 102 198 C 102 176.4603 "
           "83.1966 159 60 159 C 58.65078639984131 159 57.316659331321716 159.06602752953768 56 159.1904296875 "
           "L 56 279 L 0 279 L 0 69 C 0 32.5 31.5 0 76 0 Z M 76 51.1416015625 C 64.9540 51.1416015625 56 65.4046 56 83 L 56 111 "
           "C 76.9874 111 94 95.3305 94 76 C 94 62.2707 85.9414 51.1416015625 76 51.1416015625 Z")
# ẞ: thanh nóc 0–167, nét xéo xuống nóc bụng dưới (108), bụng dưới tròn, khe 24 giữa thân và bụng
ESZC_FIG = ("M 167 48 L 128 108 C 140 108 182 138.5 182 184 C 182 234.8101921081543 140.8101921081543 275.9999958761978 "
            "90 276 L 80 276 L 80 228 L 90 228 C 109.88224983215332 228 126 211.88224983215332 126 192 C "
            "126 172.11775016784668 109.88224983215332 156 90 156 L 80 156 L 80 108 L 119 48 L 56 48 L 56 276 L 0 276 "
            "L 0 0 L 167 0 L 167 48 Z")


def _wmap(cs, offs):
    """weight: mép trái mỗi nét đứng giữ, mép phải −2d; mép ngoài nét ngang giữ, mép trong co h (như D, R21)"""
    return U(*[path(remap(c, o)) for c, o in zip(cs, offs)]) if len(cs) == 1 else \
        D(path(remap(cs[0], offs[0])), *[path(remap(c, o)) for c, o in zip(cs[1:], offs[1:])])


def g_eszett(P):
    """R50 + R51: khe đuôi bụng dưới giữ 24 mọi weight (đuôi theo mép phải thân, −2d); weight mỏng: tay nắm lòng bụng
    trên dò lại (như kfit) để độ dày quanh vòm nóc = F(độ dày Bold tại cùng chỗ) — hết vai trái mỏng / vai phải nặng"""
    d, h = P.d, _hB(P); R2, m, H2 = -2 * d, -d, h / 2
    cs = _svgc(ESZ_FIG, -3)
    outer = [(m, 0), (R2, 0), (R2, 0), (R2, 0), (R2, 0), (R2, h), (0, 0), (R2, -H2), (R2, -H2), (R2, 0),
             (0, 0), (0, 0), (m, 0)]
    cnt = [(m, -h), (R2, -h), (R2, H2), (0, 0), (m, -h)]
    assert len(outer) == len(cs[0]) and len(cnt) == len(cs[1])
    o_ = remap(cs[0], outer); c_ = remap(cs[1], cnt)
    return D(path(o_), path(c_))


def _esz_arch(contour):
    """vòm nóc ngoài của ß: đoạn cuối (thân trái → đỉnh) + hai đoạn đầu (đỉnh → cực phải bụng trên → eo)"""
    return [('M', contour[-2][-1]), contour[-1], contour[1], contour[2]]


def _esz_fit(P, cs, outer, cnt):
    ck = ('esz', P.w)
    if ck in _KFIT: return _KFIT[ck]
    bo = _esz_arch(cs[0]); need = np.array([P.F(t) for t in _prof(bo, _sample(cs[1], 24))])
    ao = _esz_arch(remap(cs[0], outer)); c0 = remap(cs[1], cnt)
    def err(k):
        r = np.abs(_prof(ao, _sample(hscale(c0, k), 24)) - need); return float(r.max() + r.mean())
    k = [1.0] * 6; e = err(k); step = 0.08
    while step > 0.002:
        imp = False
        for i in (0, 1, 4, 5):                                # chỉ hai cung nóc lòng; cung đáy-phải giữ
            for sg in (step, -step):
                kk = list(k); kk[i] = min(max(kk[i] + sg, 0.7), 1.5); ee = err(kk)
                if ee < e - 1e-6: k, e, imp = kk, ee, True
        if not imp: step /= 2
    _KFIT[ck] = tuple(k)
    return _KFIT[ck]


def g_Eszett(P):
    """R50 + R51: khe giữa thân và bụng giữ 24 (bụng theo mép phải thân, −2d). Nét xéo dày vuông góc 0.9 V (Figma 40.2
    = 0.72 V, mảnh hơn mọi chéo khác của bộ): hai mép song song, mép phải từ đầu thanh nóc, mép trái chạm góc khe
    (80 − 2d, 108); bề ngang wh giải sao cho độ dày vuông góc = 0.9 V → chân phải nét xéo (nóc bụng) dời ra 80 − 2d + wh"""
    d, h = P.d, _hB(P); R2 = -2 * d
    cs = _svgc(ESZC_FIG)
    Ax, Ay, xs, dy = 167 + R2, 48 - h, 80 + R2, 108 - (48 - h)
    t = 0.9 * P.V; wh = t
    for _ in range(60):                                     # perp(wh) = wh · cos(atan((Ax − wh − xs) / dy)) = t
        wh = t / math.cos(math.atan2(Ax - wh - xs, dy))
    o = [(R2, -h), (xs + wh - 128, 0), (R2, 0), (R2, 0), (R2, 0), (R2, h), (R2, h), (0, 0), (R2, -h), (R2, -h),
         (R2, 0), (Ax - wh - 119, -h), (R2, -h), (R2, 0), (0, 0), (0, 0), (R2, 0), (R2, -h)]
    assert len(o) == len(cs[0])
    return path(remap(cs[0], o))