"""ZenDS Serif — Didone dựng lại khung (docs/03-serif-concept.md, luật D1–D12).

Designer 2026-12-16: control set v1 (chân gắn lên khung ZenDS) "Không đẹp" → chọn "Didone dựng lại khung".
Chỉ giữ của ZenDS: cao chữ hoa / x-height / đường chân, bảng nét đứng V, tinh thần hẹp. Mọi hình dựng lại ở đây:
  • vòng: elip ngoài trừ elip lòng thu vào V (hông) / H (nóc, đáy) — trục đứng (D3);
  • nét cong tự do (S s 2 ? …): nét ngòi nhọn trục đứng — độ dày theo góc tiếp tuyến φ: t = H + (V − H)·sin²φ,
    biên là offset của xương, khớp lại thành Bézier bậc ba (D5);
  • chân mảnh H có bracket nhỏ (D4); đầu tròn (D6); chéo tương phản (D7); không khấc (D8).
ZenDS / ZenDS Display không đổi.

Toạ độ như construct: chữ hoa y 0..276 (y xuống, vượt −3 / 279); chữ thường toạ độ riêng (x-height 3, chân 211,
vượt 0 / 214), đặt +65. Hàm ghi guide vào GUIDE để proof vẽ hàng dựng hình từ chính phép dựng.
"""
import math
import numpy as np
import pathops
import construct as C

ZP = C.P


class SP(ZP):
    """D1: nét đứng V như ZenDS; nét ngang / mảnh H = V·(0.42 → 0.32) nội suy 400 → 700"""
    @property
    def H(self): return self.V * (0.42 - 0.10 * (self.w - 400) / 300)
    @property
    def B(self): return self.H
    @property
    def E(self): return self.H


_kfit0, _hfit0 = C.kfit, C.hfit           # dấu ZenDS dùng vòng dò κ: dò theo bảng ZenDS
C.kfit = lambda key, P, geo: _kfit0(key, ZP(P.w), geo)
C.hfit = lambda key, P, shape, n: _hfit0(key, ZP(P.w), shape, n)

# ---------- D2: bề rộng theo lòng ----------
def Hc(P): return 50 + 0.15 * (P.V - 34.8)          # lòng H: 50 → 53.2 (gần như cố định, chữ rộng theo nét)
SL, SR = 0.35, 0.18                                  # D4: chân dài 0.35 V mỗi bên, bracket r 0.18 V
KO, KI = 0.62, 0.66                                  # D3: vòng ngoài hơi vuông (chữ hẹp không nhọn đầu), lòng vuông hơn
BALL = 1.05                                          # D6: đầu tròn Ø 1.05 V
THIN = 0.45                                          # D7: chéo mảnh 0.45 V

GUIDE = []
BODY = {}


def g(*a): GUIDE.append(a)
def R(x0, y0, x1, y1): return C.path(C.rect(x0, y0, x1, y1))
def poly(*pts): return C.path(C.poly(*pts))
def ell(x0, y0, x1, y1, k=KO): return C.path(C.ellipse(x0, y0, x1, y1, k, k))
def circ(cx, cy, r): g('circ', cx, cy, r); return ell(cx - r, cy - r, cx + r, cy + r, 0.5523)
def _u(v): l = math.hypot(*v); return (v[0] / l, v[1] / l)
U, D, X = C.U, C.D, C.X
def I(a, b): return C.T.combine([a, b], 'INTERSECT')


def ring(x0, y0, x1, y1, tl, tt, tr, tb, ko=KO, ki=KI):
    """D3: vòng trục đứng — elip ngoài trừ elip lòng thu vào (trái, nóc, phải, đáy)"""
    g('pt', (x0 + x1) / 2, (y0 + y1) / 2)
    g('ell', x0 + tl, y0 + tt, x1 - tr, y1 - tb)
    return X(ell(x0, y0, x1, y1, ko), ell(x0 + tl, y0 + tt, x1 - tr, y1 - tb, ki))


# ---------- D4: chân ----------
def bracket(Q, u, h, r):
    cosv = u[0] * h[0] + u[1] * h[1]; th = math.acos(max(-1, min(1, cosv)))
    t = r / math.tan(th / 2)
    T1 = (Q[0] + u[0] * t, Q[1] + u[1] * t); T2 = (Q[0] + h[0] * t, Q[1] + h[1] * t)
    b = _u((u[0] + h[0], u[1] + h[1])); dc = r / math.sin(th / 2)
    cc = (Q[0] + b[0] * dc, Q[1] + b[1] * dc)
    q0 = (Q[0] - b[0] * 3, Q[1] - b[1] * 3)
    T1i = (T1[0] - h[0] * 1.5, T1[1] - h[1] * 1.5); T2i = (T2[0] - u[0] * 1.5, T2[1] - u[1] * 1.5)
    return D(poly(q0, T1i, T2i), ell(cc[0] - r, cc[1] - r, cc[0] + r, cc[1] + r, 0.5523))


def serif(P, xl, ml, xr, mr, y, s, sides=(1, 1), L=None):
    """chân mảnh dày H ở đầu nét; mép nét x = xl + ml·(y' − y); s = −1 chân dưới, +1 chân trên"""
    H, r = P.H, SR * P.V; L = SL * P.V if L is None else L
    ys = y + s * H
    qL = (xl + ml * s * H, ys); qR = (xr + mr * s * H, ys)
    x0 = min(xl, qL[0]) - L * sides[0]; x1 = max(xr, qR[0]) + L * sides[1]
    parts = [R(x0, min(y, ys), x1, max(y, ys))]
    g('rect', x0, min(y, ys), x1, max(y, ys))
    for side, q, m, hx in ((sides[0], qL, ml, -1), (sides[1], qR, mr, 1)):
        if not side: continue
        u = _u((m * s, s)); h = (hx, 0.0)
        th = math.acos(max(-1, min(1, u[0] * h[0])))
        parts.append(bracket(q, u, h, min(r, 0.8 * L * math.tan(th / 2))))
    return U(*parts)


# ---------- D5: nét ngòi nhọn trục đứng ----------
def arc(cx, cy, rx, ry, a0, a1):
    """cung elip (độ, y xuống: −90 nóc, 0 phải, 90 đáy, 180 trái) → một đoạn Bézier"""
    t0, t1 = math.radians(a0), math.radians(a1); k = 4 / 3 * math.tan((t1 - t0) / 4)
    p0 = (cx + rx * math.cos(t0), cy + ry * math.sin(t0)); p3 = (cx + rx * math.cos(t1), cy + ry * math.sin(t1))
    p1 = (p0[0] - k * rx * math.sin(t0), p0[1] + k * ry * math.cos(t0))
    p2 = (p3[0] + k * rx * math.sin(t1), p3[1] - k * ry * math.cos(t1))
    return (p0, p1, p2, p3)


def arcs(cx, cy, rx, ry, a0, a1, step=90):
    n = max(1, math.ceil(abs(a1 - a0) / step - 1e-9)); out = []
    for i in range(n): out.append(arc(cx, cy, rx, ry, a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n))
    return out


def _bz(s, t):
    u = 1 - t; return np.array([u**3 * s[0][i] + 3 * u * u * t * s[1][i] + 3 * u * t * t * s[2][i] + t**3 * s[3][i] for i in (0, 1)])


def _bzd(s, t):
    u = 1 - t
    return np.array([3 * u * u * (s[1][i] - s[0][i]) + 6 * u * t * (s[2][i] - s[1][i]) + 3 * t * t * (s[3][i] - s[2][i]) for i in (0, 1)])


def _split(s, t=0.5):
    p = [np.array(q, float) for q in s]
    a = p[0] + (p[1] - p[0]) * t; b = p[1] + (p[2] - p[1]) * t; c = p[2] + (p[3] - p[2]) * t
    d = a + (b - a) * t; e = b + (c - b) * t; f = d + (e - d) * t
    return (tuple(p[0]), tuple(a), tuple(d), tuple(f)), (tuple(f), tuple(e), tuple(c), tuple(p[3]))


def _fit(pts, ts):
    """Bézier qua hai đầu, hướng tay nắm = đạo hàm số ở hai đầu, độ dài tay nắm bình phương tối thiểu"""
    P0, P3 = pts[0], pts[-1]
    d0 = _u(pts[1] - pts[0]); d3 = _u(pts[-1] - pts[-2]); d0, d3 = np.array(d0), np.array(d3)
    u = 1 - ts; b0, b1, b2, b3 = u**3, 3 * u * u * ts, 3 * u * ts * ts, ts**3
    A1 = (b1[:, None] * d0[None, :]); A2 = (-b2[:, None] * d3[None, :])
    rhs = pts - (b0 + b1)[:, None] * P0 - (b2 + b3)[:, None] * P3
    M = np.array([[np.sum(A1 * A1), np.sum(A1 * A2)], [np.sum(A1 * A2), np.sum(A2 * A2)]])
    v = np.array([np.sum(A1 * rhs), np.sum(A2 * rhs)])
    try: a, b = np.linalg.solve(M, v)
    except np.linalg.LinAlgError: a = b = np.linalg.norm(P3 - P0) / 3
    L = np.linalg.norm(P3 - P0); a = min(max(a, 0.05 * L), 1.2 * L); b = min(max(b, 0.05 * L), 1.2 * L)
    c = (tuple(P0), tuple(P0 + a * d0), tuple(P3 - b * d3), tuple(P3))
    err = max(np.linalg.norm(_bz(c, t) - p) for t, p in zip(ts, pts))
    return c, err


def stroke(P, segs, w=None, k=1.0, w0=None, w1=None, seg_w=None):
    """D5: nét theo xương segs (chuỗi Bézier G1). Độ dày t(φ) = k·(H + (V − H)·sin²φ), φ = góc tiếp tuyến với
    phương ngang; w0 / w1: độ dày ép ở đầu / cuối (nội suy cosin trên đoạn đầu / cuối). Hai đầu cắt vuông góc xương."""
    H, V = P.H, P.V
    law = w or (lambda phi: k * (H + (V - H) * math.sin(phi) ** 2))
    n = len(segs)
    def width(i, t, d):
        x = law(math.atan2(d[1], d[0]))
        if seg_w and i in seg_w: x = seg_w[i]
        if w0 is not None and i == 0: x = w0 + (x - w0) * (0.5 - 0.5 * math.cos(math.pi * t))
        if w1 is not None and i == n - 1: x = w1 + (x - w1) * (0.5 + 0.5 * math.cos(math.pi * t))
        return x
    def side(s, i, sg, t0=0.0, t1=1.0, depth=0):
        ts = np.linspace(t0, t1, 25); pts = []
        for t in ts:
            p = _bz(s, t); d = _bzd(s, t); d = d / np.linalg.norm(d); nrm = np.array([-d[1], d[0]])
            pts.append(p + sg * nrm * width(i, t, d) / 2)
        pts = np.array(pts)
        cl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]); cl /= cl[-1]
        c, err = _fit(pts, cl)
        if err < 0.2 or depth > 5: return [c]
        tm = (t0 + t1) / 2
        return side(s, i, sg, t0, tm, depth + 1) + side(s, i, sg, tm, t1, depth + 1)
    L_, R_ = [], []
    for i, s in enumerate(segs):
        L_ += side(s, i, +1); R_ += side(s, i, -1)
        g('skel', s)
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo(L_[0][0])
    for c in L_: pen.curveTo(c[1], c[2], c[3])
    pen.lineTo(R_[-1][3])
    for c in reversed(R_): pen.curveTo(c[2], c[1], c[0])
    pen.closePath()
    global ENDS
    ENDS = ((L_[0][0], R_[0][0]), (L_[-1][3], R_[-1][3]))      # biên hai đầu nét (cho mỏ)
    return pathops.simplify(p, fix_winding=True)


ENDS = None


def beak(P, end, c, up, h):
    """D6: mỏ đứng — vạch đứng dày 1.25 H, cao h, mép ngoài = góc ngoài của vết cắt (góc xa tâm bụng c)"""
    o = max(end, key=lambda q: (q[0] - c[0]) ** 2 + (q[1] - c[1]) ** 2)
    bw = 1.25 * P.H; sx = 1 if o[0] > c[0] else -1
    x0, x1 = sorted((o[0], o[0] - sx * bw))
    y0, y1 = (o[1] - h, o[1] + 2) if up else (o[1] - 2, o[1] + h)
    g('rect', x0, y0, x1, y1)
    return R(x0, y0, x1, y1)


def vbeak(P, p, xcut, side, y0, y1, h):
    """D6: mỏ chữ S s — cắt đầu nét bằng đường dọc x = xcut (side +1: bỏ phần bên phải, −1: bên trái, trong dải
    y0..y1), rồi treo vạch đứng dày 1.25 H, cao h từ mép ngoài của vết cắt (đầu trên: xuống; đầu dưới: lên)"""
    bw = 1.25 * P.H
    cut = R(xcut, y0, xcut + 400, y1) if side > 0 else R(xcut - 400, y0, xcut, y1)
    p = D(p, cut)
    sec = I(p, R(xcut - 1, y0, xcut + 1, y1)).bounds
    x0, x1 = (xcut - bw, xcut) if side > 0 else (xcut, xcut + bw)
    yy0, yy1 = (sec[1], max(sec[1] + h, sec[3])) if y0 < 0 else (min(sec[3] - h, sec[1]), sec[3])
    g('line', xcut, y0 if y0 > -100 else -10, xcut, y1 if y1 < 400 else 290); g('rect', x0, yy0, x1, yy1)
    return U(p, R(x0, yy0, x1, yy1))


def ball_end(P, end, k=BALL):
    """D6: đầu tròn tâm ở giữa vết cắt, hạ 0.2 r theo phương đứng — vết cắt nằm gọn trong vòng tròn"""
    r = k * P.V / 2; m = ((end[0][0] + end[1][0]) / 2, (end[0][1] + end[1][1]) / 2 + 0.2 * r)
    return circ(m[0], m[1], r)


def ball(P, x, y, k=BALL):
    return circ(x, y, k * P.V / 2)


# ================================ chữ hoa ================================
def s_H(P):
    V, H = P.V, P.H; W = 2 * V + Hc(P)
    BODY['H'] = (0, W)
    return U(R(0, 0, V, 276), R(W - V, 0, W, 276), R(V / 2, 128 - H / 2, W - V / 2, 128 + H / 2),
             serif(P, 0, 0, V, 0, 0, +1), serif(P, 0, 0, V, 0, 276, -1),
             serif(P, W - V, 0, W, 0, 0, +1), serif(P, W - V, 0, W, 0, 276, -1))


def s_O(P):
    V, H = P.V, P.H; W = 2 * V + Hc(P) + 8
    BODY['O'] = (0, W)
    return ring(0, -3, W, 279, V, H, V, H)


def s_A(P):
    """D7: chân trái (lên phải) mảnh 0.45 V, chân phải dày V; đỉnh: hai chân gặp nhau, cắt bằng ở đường chữ hoa;
    thanh mảnh H ở 0.68 cao (tâm y 190)"""
    V, H = P.V, P.H; W = Hc(P) + 2 * V + 26
    xa = W * 0.5 + 0.05 * V                               # mép trái chân dày ở đỉnh
    wR = V / math.cos(math.atan2(W - V / math.cos(0.3) - xa, 276))
    wR = V / math.cos(math.atan2((W - wR) - xa, 276))
    mR = ((W - wR) - xa) / 276
    tl = (xa + 0.12 * V, 0)                              # đỉnh chân mảnh (mép phải) nằm trong chân dày
    wT = THIN * V / math.cos(math.atan2(tl[0], 276)); mT = (wT - tl[0]) / 276
    leg_r = poly((xa, 0), (xa + wR, 0), (W, 276), (W - wR, 276))
    leg_l = poly((tl[0] - wT, 0), tl, (wT, 276), (0, 276))
    yb = 190; xbl = wT + (tl[0] - wT) * (1 - yb / 276) - 2; xbr = (W - wR) - mR * (276 - yb) + 2
    BODY['A'] = (0, W)
    return U(leg_r, leg_l, R(xbl - wT / 2, yb - H / 2, xbr + 2, yb + H / 2),
             serif(P, 0, mT, wT, mT, 276, -1), serif(P, W - wR, mR, W, mR, 276, -1))


def s_V(P):
    V, H = P.V, P.H; W = Hc(P) + 2 * V + 26
    xb = W * 0.5 - 0.05 * V                              # mép phải chéo dày ở đáy
    wL = V;
    for _ in range(4): wL = V / math.cos(math.atan2(xb - wL / 2 - wL / 2, 276))
    mL = (xb - wL) / 276
    tr = (xb - 0.12 * V, 276)
    wT = THIN * V / math.cos(math.atan2(W - tr[0], 276)); mR = (tr[0] - (W - wT)) / 276
    left = poly((0, 0), (wL, 0), (xb, 276), (xb - wL, 276))
    right = poly((W - wT, 0), (W, 0), (tr[0] + wT, 276), tr)
    BODY['V'] = (0, W)
    return U(left, right, serif(P, 0, mL, wL, mL, 0, +1), serif(P, W - wT, mR, W, mR, 0, +1))


def s_K(P):
    """thân V; tay (lên phải) mảnh 0.45 V từ thân (y 182) lên đỉnh; chân (xuống phải) dày V mọc từ tay"""
    V, H = P.V, P.H; W = Hc(P) + 2 * V + 22
    xt = W - 0.2 * V                                     # mép phải tay ở đỉnh
    yj = 182                                             # tay gặp mép phải thân (mép dưới tay)
    wA = THIN * V / math.cos(math.atan2(xt - V, yj)); mA = -(xt - V) / yj
    arm = poly((xt - wA, 0), (xt, 0), (V, yj), (V - 4, yj), (V - 4, yj - 30))
    # chân: mép trái mọc từ mép dưới tay ở y 118, chân chạm đường chân ở W
    yl = 112; xl_ = (xt - wA) + mA * yl
    wL = V
    for _ in range(4): wL = V / math.cos(math.atan2(W - wL - xl_, 276 - yl))
    mL = (W - wL - xl_) / (276 - yl)
    leg = poly((xl_ - mL * 80, yl - 80), (xl_ + wL - mL * 80, yl - 80), (W, 276), (W - wL, 276))
    leg = D(leg, poly((xt, 0), (V, yj), (-50, yj), (-50, -50), (xt + 50 * (xt - V) / yj, -50)))   # chân bắt đầu ở mép phải tay
    BODY['K'] = (0, W)
    return U(R(0, 0, V, 276), D(U(arm, leg), R(-10, -40, V - 6, 300)), R(V - 8, 0, V, 276),
             serif(P, 0, 0, V, 0, 0, +1), serif(P, 0, 0, V, 0, 276, -1),
             serif(P, xt - wA, mA, xt, mA, 0, +1), serif(P, W - wL, mL, W, mL, 276, -1))


def s_S(P):
    """D5 + D6: S ngòi nhọn — bụng trên 0.45 cao; đầu nét: mỏ đứng mảnh (D6)"""
    V, H = P.V, P.H; W = Hc(P) + 2 * V + 4
    xl, xr = V / 2, W - V / 2; yt, yb = -3 + H / 2, 279 - H / 2; yu, yl = 78, 172
    cx = W / 2; rx = cx - xl
    segs = arcs(cx, yu, rx, yu - yt, -5, -180)
    hs = 0.40 * (yl - yu)
    segs += [((xl, yu), (xl, yu + hs), (xr, yl - hs), (xr, yl))]
    segs += arcs(cx, yl, rx, yb - yl, 0, 175)
    p = stroke(P, segs, seg_w={2: V})                    # sống S: nét xuống — dày V suốt (D5)
    p = vbeak(P, p, W - 0.12 * V, +1, -50, yu, 0.9 * V)
    p = vbeak(P, p, 0.12 * V, -1, yl, 400, 0.9 * V)
    BODY['S'] = (0, W)
    return p


def s_2(P):
    """D5 + D6: vòm 2 ngòi nhọn, đầu trái tròn; cổ cong xuống trái; đáy dày 1.4 H, mỏ đứng ở đầu phải"""
    V, H = P.V, P.H; W = Hc(P) + 2 * V
    xl, xr = V / 2, W - V / 2; yt = -3 + H / 2; yc = 88; cx = W / 2; rx = cx - xl
    segs = arcs(cx, yc, rx, yc - yt, -158, 0)
    hb = 1.4 * H; yB = 276 - hb
    end = (0.32 * V + 4, yB + 2)
    segs += [((xr, yc), (xr, yc + 70), (end[0] + 60, end[1] - 70), end)]
    p = stroke(P, segs, w1=1.4 * H); e0 = ENDS[0]
    BODY['2'] = (0, W)
    return U(p, ball_end(P, e0), R(0, yB, W, 276), R(W - 1.25 * H, yB - 0.9 * V, W, yB + 2))


def s_quest(P):
    V, H = P.V, P.H; W = Hc(P) + 2 * V - 6
    xl, xr = V / 2, W - V / 2; yt = -3 + H / 2; yc = 80; cx = W / 2; rx = cx - xl
    xs = cx
    segs = arcs(cx, yc, rx, yc - yt, -158, 0)
    segs += [((xr, yc), (xr, yc + 50), (xs, 130), (xs, 172))]
    p = stroke(P, segs, k=0.9); e0, e1 = ENDS; r = BALL * V / 2
    xa, xb = sorted((e1[0][0], e1[1][0])); ye = 276 - 2 * r - 18
    BODY['?'] = (0, W)
    return U(p, poly((xa, 168), (xb, 168), (xb, 172), (xs + 0.36 * V, ye), (xs - 0.36 * V, ye), (xa, 172)), ball_end(P, e0),
             circ(xs, 276 - r, r))


# ================================ chữ thường (toạ độ riêng) ================================
def _arch(P, W):
    """vòm n: elip ngoài từ 0.4 V (chìm trong thân) tới W, xích đạo y 100; lòng từ mép thân V tới W − V —
    vòm rời thân bằng nét mảnh, nách sâu"""
    V, H = P.V, P.H; ye = 100
    a = X(ell(0.4 * V, 0, W, 2 * ye), ell(V, H, W - V, 2 * ye - H, KI))
    g('pt', (0.4 * V + W) / 2, ye); g('ell', V, H, W - V, 2 * ye - H)
    return D(a, R(-10, ye, W + 10, 300))


def s_n(P):
    V, H = P.V, P.H; W = 2 * V + Hc(P) + 2
    BODY['n'] = (0, W)
    return U(_arch(P, W), R(0, 3, V, 211), R(W - V, 98, W, 211),
             serif(P, 0, 0, V, 0, 3, +1, (1, 0), L=0.5 * V),
             serif(P, 0, 0, V, 0, 211, -1), serif(P, W - V, 0, W, 0, 211, -1))


def s_u(P):
    V, H = P.V, P.H; W = 2 * V + Hc(P) + 2
    a = C._xf(_arch(P, W), a=-1, d=-1, e=W, f=214)
    BODY['u'] = (0, W)
    return U(a, R(0, 3, V, 116), R(W - V, 3, W, 211),
             serif(P, 0, 0, V, 0, 3, +1, (1, 0), L=0.5 * V), serif(P, W - V, 0, W, 0, 3, +1, (1, 0), L=0.5 * V),
             serif(P, W - V, 0, W, 0, 211, -1, (0, 1)))


def s_o(P):
    V, H = P.V, P.H; W = 2 * V + Hc(P) + 4
    BODY['o'] = (0, W)
    return ring(0, 0, W, 214, V, H, V, H)


def s_c(P):
    """c: vòng o, đầu trên tròn (D6) treo dưới vết cắt y 52; đầu dưới cắt dọc ở 0.80 W (mảnh)"""
    V, H = P.V, P.H; W = 2 * V + Hc(P)
    o = ring(0, 0, W, 214, V, H, V, H)
    r = BALL * V / 2
    o = D(o, R(W * 0.52, 52, W + 10, 107), R(W * 0.80, 107, W + 10, 230))
    g('line', W * 0.52, 52, W + 10, 52); g('line', W * 0.80, 107, W * 0.80, 230)
    BODY['c'] = (0, W)
    return U(o, circ(W - r - 0.02 * V, 52 + 0.55 * r, r))


def s_e(P):
    """e: vòng o, thanh mảnh H (mép dưới y 112); đuôi cắt dọc ở 0.80 W"""
    V, H = P.V, P.H; W = 2 * V + Hc(P) + 2
    yb = 112
    o = D(ring(0, 0, W, 214, V, H, V, H), R(W * 0.80, yb, W + 10, 230))
    g('line', W * 0.80, yb, W * 0.80, 230)
    BODY['e'] = (0, W)
    return U(o, R(V - 2, yb - H, W - 1, yb))


def s_a(P):
    """a hai tầng: thân phải V (y 70..211) + gai chân phải; móc trên = nửa vòng o (đầu trái tròn);
    bụng dưới: vòng lệch trái (hông trái V, nóc / đáy H), nóc bụng nối thân bằng nét mảnh ở y 104"""
    V, H = P.V, P.H; W = 2 * V + Hc(P) - 4
    r = BALL * V / 2
    top = D(ring(0.15 * V, 0, W, 150, V, H, V, H), R(-10, 75, W + 10, 300), R(-10, 40, W / 2, 80))
    bowl = ring(0, 100, W - V / 2, 214, V * 0.95, H, V * 0.5, H)
    g('line', -10, 40, W / 2, 40)
    BODY['a'] = (0, W)
    return U(top, ball(P, 0.15 * V + r, 40 + 0.5 * r), R(W - V, 70, W, 211), bowl,
             serif(P, W - V, 0, W, 0, 211, -1, (0, 1)))


def s_s(P):
    V, H = P.V, P.H; W = Hc(P) + 2 * V - 8
    xl, xr = V / 2, W - V / 2; yt, yb = H / 2, 214 - H / 2; yu, yl = 58, 136
    cx = W / 2; rx = cx - xl
    segs = arcs(cx, yu, rx, yu - yt, -5, -180)
    hs = 0.40 * (yl - yu)
    segs += [((xl, yu), (xl, yu + hs), (xr, yl - hs), (xr, yl))]
    segs += arcs(cx, yl, rx, yb - yl, 0, 175)
    p = stroke(P, segs, k=0.95, seg_w={2: 0.95 * V})
    p = vbeak(P, p, W - 0.12 * V, +1, -50, yu, 0.8 * V)
    p = vbeak(P, p, 0.12 * V, -1, yl, 400, 0.8 * V)
    BODY['s'] = (0, W)
    return p


CAPS = {'H': s_H, 'O': s_O, 'A': s_A, 'V': s_V, 'K': s_K, 'S': s_S}
LOWER = {'n': s_n, 'o': s_o, 'a': s_a, 'c': s_c, 'e': s_e, 's': s_s, 'u': s_u}
DIGS = {'2': s_2}
SYMS = {'?': s_quest}


def install():
    C.CAPS.update(CAPS); C.LOWER.update(LOWER); C.DIGS.update(DIGS); C.SYMS.update(SYMS)
