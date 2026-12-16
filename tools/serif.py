"""ZenDS Serif — control set (docs/03-serif-concept.md, S1–S12 + S3b / S11b).

Khung ZenDS (construct.py) giữ nguyên; module này chỉ:
  • đổi bảng nét: nét ngang mảnh H (SP.B = SP.E = H) — S1;
  • nới lòng chữ Δ theo weight cho chân có chỗ — S11b;
  • thêm chân có bracket (S3 / S4), đầu tròn (S6), chéo tương phản (S5).
ZenDS / ZenDS Display không đổi: chỉ script proof / build serif import file này.

Toạ độ như construct: chữ hoa y 0..276 (y xuống); chữ thường toạ độ riêng (x-height 3, chân 211), đặt +65.
Mọi hàm ghi guide dựng hình vào GUIDE (cùng toạ độ với hình) để proof vẽ hàng dựng hình từ chính phép dựng.
"""
import math
import construct as C

ZP = C.P                                    # bảng nét ZenDS (để giữ vòng ngoài đúng ZenDS)


class SP(ZP):
    """S1: nét đứng V như ZenDS; nét ngang H = V · (0.42 → 0.32) nội suy tuyến tính 400 → 700"""
    @property
    def H(self): return self.V * (0.42 - 0.10 * (self.w - 400) / 300)
    @property
    def B(self): return self.H
    @property
    def E(self): return self.H


# vòng ngoài luôn dò theo ZenDS (lòng của SP cao hơn — dò theo SP sẽ méo vòng ngoài)
_kfit0, _hfit0 = C.kfit, C.hfit
C.kfit = lambda key, P, geo: _kfit0(key, ZP(P.w), geo)
C.hfit = lambda key, P, shape, n: _hfit0(key, ZP(P.w), shape, n)

SL, SR, SG = 0.40, 0.30, 0.30               # S3b: chân dài 0.40 V, bracket r 0.30 V, khe chân–chân ≥ 0.30 V
BALL = 1.05                                 # S6: đầu tròn đường kính 1.05 V
THIN = 0.45                                 # S5: chéo mảnh 0.45 V (vuông góc)


def dW(P):
    """S11b: lòng rộng thêm Δ = 1.415 (V − V400) — 0 / 10.2 / 19.8 / 30.0 px — để chân trong lòng H n không chạm"""
    return 1.415 * (P.V - ZP(400).V)


GUIDE = []                                  # ('rect', x0,y0,x1,y1) · ('circ', cx,cy,r) · ('line', x0,y0,x1,y1) · ('pt', x,y)
BODY = {}                                   # thân chữ không tính chân (để canh dấu)


def g(*a): GUIDE.append(a)


def R(x0, y0, x1, y1): return C.path(C.rect(x0, y0, x1, y1))
def poly(*pts): return C.path(C.poly(*pts))
def circ(cx, cy, r): return C.path(C.ellipse(cx - r, cy - r, cx + r, cy + r, 0.5523, 0.5523))
def _u(v): l = math.hypot(*v); return (v[0] / l, v[1] / l)


def bracket(Q, u, h, r):
    """S3: góc trong giữa mép thân (hướng u, đi vào thân) và mặt chân (hướng h, đi ra đầu chân) lấp bằng cung tròn r
    tiếp tuyến cả hai (G1). Hình = tam giác (Q, T1, T2) trừ đường tròn; lấn 1.5 vào mực để phép hợp không trùng cạnh."""
    cosv = u[0] * h[0] + u[1] * h[1]; th = math.acos(max(-1, min(1, cosv)))
    t = r / math.tan(th / 2)
    T1 = (Q[0] + u[0] * t, Q[1] + u[1] * t); T2 = (Q[0] + h[0] * t, Q[1] + h[1] * t)
    b = _u((u[0] + h[0], u[1] + h[1])); dc = r / math.sin(th / 2)
    cc = (Q[0] + b[0] * dc, Q[1] + b[1] * dc)
    q0 = (Q[0] - b[0] * 3, Q[1] - b[1] * 3)
    T1i = (T1[0] - h[0] * 1.5, T1[1] - h[1] * 1.5); T2i = (T2[0] - u[0] * 1.5, T2[1] - u[1] * 1.5)
    g('circ', cc[0], cc[1], r)
    return C.D(poly(q0, T1i, T2i), circ(cc[0], cc[1], r))


def serif(P, xl, ml, xr, mr, y, s, sides=(1, 1)):
    """S3 / S4: chân ở đầu nét. Mép trái / phải của nét: x = xl + ml·(y' − y) (ml = dx/dy). s = −1: nét nằm trên
    đường y (chân dưới), +1: nét nằm dưới (chân trên). sides = (trái, phải). Chân dày H, dài SL·V, bracket SR·V."""
    H, L, r = P.H, SL * P.V, SR * P.V
    ys = y + s * H
    qL = (xl + ml * s * H, ys); qR = (xr + mr * s * H, ys)
    x0 = min(xl, qL[0]) - L * sides[0]; x1 = max(xr, qR[0]) + L * sides[1]
    parts = [R(x0, min(y, ys), x1, max(y, ys))]
    g('rect', x0, min(y, ys), x1, max(y, ys))
    for side, q, m, hx in ((sides[0], qL, ml, -1), (sides[1], qR, mr, 1)):
        if not side: continue
        u = _u((m * s, s)); h = (hx, 0.0)
        th = math.acos(max(-1, min(1, u[0] * h[0])))
        rr = min(r, 0.9 * L * math.tan(th / 2))           # bracket không vượt đầu chân
        parts.append(bracket(q, u, h, rr))
    return C.U(*parts)


def sring(key, P, geo):
    """vòng: vòng ngoài = ZenDS (κ dò theo ZenDS, khung nới Δ), lòng theo SP (nóc / đáy mảnh H)"""
    dd = dW(P)
    x0, y0, x1, y1, _, cnt = geo(P, dd)
    k = C.kfit(key, P, lambda Q: geo(Q, 0))
    g('pt', (x0 + x1) / 2, (y0 + y1) / 2)
    return C.X(C.path(C.ell4(x0, y0, x1, y1, k)), cnt)


def ball_left(P, p, x0, yc, xcut, ycut2):
    """S6: đầu tròn. Cắt nét ở y = yc (bỏ phần dưới, x < xcut), đặt vòng tròn Ø 1.05 V tiếp mép ngoài x0; tâm hạ sao
    cho vòng đi qua mép trong của nét tại vết cắt → nét mảnh dần rồi nở thành giọt tròn"""
    r = BALL * P.V / 2
    p = C.D(p, R(x0 - 20, yc, xcut, ycut2))
    sec = C.T.combine([p, R(x0 - 20, yc - 1, xcut, yc)], 'INTERSECT').bounds
    xi = sec[2]; cx = x0 + r
    cy = yc + math.sqrt(max(r * r - (xi - cx) ** 2, 0)) if abs(xi - cx) < r else yc
    g('circ', cx, cy, r); g('line', x0 - 10, yc, xcut, yc)
    return C.U(p, circ(cx, cy, r))


class widen:
    """S11b cho chữ dựng bằng remap (s S 2): điểm neo bên phải lòng (x ≥ 94) dời +Δ, bên trái (x ≤ 56) đứng yên,
    ở giữa nội suy"""
    def __init__(self, P, xa=56, xb=94): self.d, self.xa, self.xb = dW(P), xa, xb
    def __enter__(self):
        self.orig = C.remap; d, xa, xb, orig = self.d, self.xa, self.xb, C.remap
        def r(contour, off):
            off = [(o[0] + d * min(max((s[-1][0] - xa) / (xb - xa), 0), 1), o[1]) for s, o in zip(contour, off)]
            return orig(contour, off)
        C.remap = r
    def __exit__(self, *a): C.remap = self.orig


# ================================ chữ hoa ================================
def s_H(P):
    V, H, d = P.V, P.H, dW(P); W = 88 + V + d
    BODY['H'] = (0, W)
    g('line', V / 2, -20, V / 2, 296); g('line', W - V / 2, -20, W - V / 2, 296)
    return C.U(R(0, 0, V, 276), R(W - V, 0, W, 276), R(V / 2, 132 - H / 2, W - V / 2, 132 + H / 2),
               serif(P, 0, 0, V, 0, 0, +1), serif(P, 0, 0, V, 0, 276, -1),
               serif(P, W - V, 0, W, 0, 0, +1), serif(P, W - V, 0, W, 0, 276, -1))


def s_O(P):
    W = 94 + P.V + dW(P); BODY['O'] = (0, W)
    return sring('O', P, lambda Q, dd: (0, 0, 94 + Q.V + dd, 282, C.K2(C.KO), C.path(C.rect(Q.V, Q.B, 94 + dd, 282 - Q.B, 60))))


def s_A(P):
    """S5: chân trái (đi lên phải) mảnh 0.45 V, chân phải dày như ZenDS; mép ngoài hai chân giữ; đỉnh bằng dày H"""
    V, H, d = P.V, P.H, P.d; W = 150 - 2 * d + dW(P)
    wl = C.slant_w(P, 56, 21, 276); wt = THIN * V / math.cos(math.atan2(21, 276)); m = 21 / 276
    BODY['A'] = (0, W)
    leg_l = C.para(0, 21 + wt / 2, 276, wt / 2, wt); leg_r = C.para(0, W - 21 - wl / 2, 276, W - wl / 2, wl)
    top = R(21 + wt / 2, 0, W - 21 - wl / 2, H)
    bar = R(wt / 2, 210 - H / 2, W - wl / 2, 210 + H / 2)
    return C.U(leg_l, leg_r, top, bar, serif(P, 0, -m, wt, -m, 276, -1), serif(P, W - wl, m, W, m, 276, -1))


def s_V(P):
    """S5: chéo trái (xuống phải) dày, chéo phải (lên phải) mảnh 0.45 V; mép ngoài đỉnh phải giữ; đáy: mép trong chéo
    mảnh chồng 18k lên chéo dày (như R21h)"""
    e = dW(P); V = P.V
    w = C.slant_w(P, 54, 33 + e / 2, 276); ov = 18 * P.k()
    cl0, cl1 = 27, 78 + e / 2 + ov / 2 - w / 2                      # tâm chéo dày: đỉnh / đáy
    xr_top = 129 + e + w / 2                                        # mép ngoài đỉnh phải
    xb_l = 78 + e / 2 + ov / 2 - ov                                 # mép trái chéo mảnh ở đáy
    ang = math.atan2(xr_top - xb_l, 276); wt = THIN * V / math.cos(ang)
    cr0, cr1 = xr_top - wt / 2, xb_l + wt / 2
    mL, mR = (cl1 - cl0) / 276, (cr1 - cr0) / 276
    BODY['V'] = (cl0 - w / 2, xr_top)
    return C.U(C.para(0, cl0, 276, cl1, w), C.para(0, cr0, 276, cr1, wt),
               serif(P, cl0 - w / 2, mL, cl0 + w / 2, mL, 0, +1), serif(P, cr0 - wt / 2, mR, cr0 + wt / 2, mR, 0, +1))


def s_K(P):
    """K ZenDS (R21m) nới Δ (WX 'K'); tay (lên phải) mảnh 0.45 V giữ mép dưới-trái; chân (xuống phải) dày.
    Chân S3 ở: thân trên / dưới, đầu tay, đầu chân"""
    V, d, k = P.V, P.d, P.k(); e = dW(P)
    wl = C.slant_w(P, 56, 25.2 + e, 124.5); hw = (56 - wl) / 2
    j = C._dl(P, 32)
    so, si = (25.2 + e) / 124.5, (26.6 + e) / 121.8
    sc = k
    yT, yB = 118 + j, 150 - j
    xo = lambda y: 164 + e - d - hw - so * (276 - y)
    xi = lambda y: 108 + e - d + hw - si * (276 - y)
    xs = xo(yT) - 33.8 * sc; ye = yT + 33.5 * sc
    y1 = yB + 4.2 * sc; xe = xi(yB) - 3.4 * sc
    leg = [('M', (xs, yT)), ('C', (xs + 19.1 * sc, yT), (xo(ye) - 3.8 * sc, ye - 18.6 * sc), (xo(ye), ye)),
           ('L', (xo(276), 276)), ('L', (xi(276), 276)), ('L', (xi(y1), y1)),
           ('C', (xi(y1) - 0.4 * sc, y1 - 1.8 * sc), (xe + 1.9 * sc, yB), (xe, yB)),
           ('L', (49 - 2 * d, yB)), ('L', (49 - 2 * d, yT)), ('L', (xs, yT))]
    wa = C.slant_w(P, 56, 66 + e, 130)
    a0 = 136 + e - d - wa / 2; a1 = (56 - 2 * d) - 14 * k        # mép trái tay: đỉnh / đáy (giữ như ZenDS)
    wt = THIN * V / math.cos(math.atan2(a0 - a1, 130)); mA = (a1 - a0) / 130
    arm = C.para(0, a0 + wt / 2, 130, a1 + wt / 2, wt)
    BODY['K'] = (0, xo(276))
    return C.U(R(0, 0, V, 276), C.path(leg), arm,
               serif(P, 0, 0, V, 0, 0, +1), serif(P, 0, 0, V, 0, 276, -1),
               serif(P, a0, mA, a0 + wt, mA, 0, +1), serif(P, xi(276), si, xo(276), so, 276, -1))


def s_S(P):
    """S8: khung S ZenDS (R21g) — nóc / đáy mảnh H (qua SP.B), sống giữ ZenDS; đầu nét là đoạn đứng dày V
    (= mỏ S6, cao ≥ 0.9 V) có sẵn"""
    with widen(P): p = C.g_S(P)
    BODY['S'] = (p.bounds[0], p.bounds[2]); return p


def s_2(P):
    """S9: 2 ZenDS — chéo (lên phải) mảnh 0.45 V, đáy mảnh H, đầu trái tròn S6"""
    d = P.d; hB = 48 - P.B
    sh = (C.TWO_DIAG - THIN * P.V) / 2
    du = C._add((-d, 0), C._mul(C.TWO_N, sh)); dd = C._add((-d, 0), C._mul(C.TWO_N, -sh))
    o = [None] * 19
    o[0] = o[18] = (-d, 0); o[1] = (-2 * d, 0); o[2] = o[3] = dd; o[4] = (-2 * d, 0); o[5] = o[6] = (-2 * d, hB)
    o[7] = (-2 * d, 0); o[8] = o[9] = (0, 0); o[10] = o[11] = du; o[12] = (0, 0); o[13] = (0, -hB + d)
    o[14] = (-d, -hB); o[15] = (-2 * d, -hB + d); o[16] = (-2 * d, 0); o[17] = (0, 0)
    with widen(P): p = C.path(C.remap(C.TWO_BOLD, o))
    BODY['2'] = (p.bounds[0], p.bounds[2])
    return ball_left(P, p, 0, 42, P.V + 3, 100)


# ================================ chữ thường (toạ độ riêng) ================================
def s_n(P):
    """S4: chân đầu trái (chỉ phía trái, dày H) ở x-height; chân dưới hai phía ở cả hai thân"""
    V, k = P.V, P.k(); W = 94 + V + dW(P)
    arch = C.D(sring('n', P, lambda Q, dd: (20 * Q.k(), 0, 94 + Q.V + dd, 214, C.K2(0.8446),
                                          C.path(C.rect(Q.V, Q.B, 94 + dd, 214 - Q.B, 60)))), R(-20, 107, W + 20, 230))
    BODY['n'] = (0, W)
    return C.U(arch, R(0, 53, V, 211), C.notch(P, 0, 3, +1, +1), R(W - V, 107, W, 211),
               serif(P, 0, 0, 32 * k, 0, 3, +1, (1, 0)),
               serif(P, 0, 0, V, 0, 211, -1), serif(P, W - V, 0, W, 0, 211, -1))


def s_u(P):
    """u ZenDS (n xoay): chân đầu trái ở cả hai thân, chân dưới phải (gai) ở thân phải"""
    V, k = P.V, P.k(); W = 94 + V + dW(P)
    bowl = C.D(sring('u', P, lambda Q, dd: (0, 0, 94 + Q.V + dd - 20 * Q.k(), 214, (0.686, 0.5402, 0.8446, 0.5402),
                                          C.path(C.rect(Q.V, 16, 94 + dd, 214 - Q.B, 60)))), R(-12, 0, W + 13, 107))
    BODY['u'] = (0, W)
    return C.U(bowl, R(W - V, 3, W, 161), C.notch(P, W, 211, -1, -1), R(0, 3, V, 107),
               serif(P, 0, 0, V, 0, 3, +1, (1, 0)), serif(P, W - V, 0, W, 0, 3, +1, (1, 0)),
               serif(P, W - 32 * k, 0, W, 0, 211, -1, (0, 1)))


def s_o(P):
    W = 94 + P.V + dW(P); BODY['o'] = (0, W)
    return sring('o', P, lambda Q, dd: (0, 0, 94 + Q.V + dd, 214, C.K2(0.6853), C.path(C.rect(Q.V, Q.B, 94 + dd, 214 - Q.B, 60))))


def s_a(P):
    """ɑ ZenDS (vòng + thân khấc hai đầu), chân dưới phải (gai) ở thân"""
    V, k = P.V, P.k(); W = 94 + V + dW(P)
    bowl = sring('a', P, lambda Q, dd: (0, 0, 94 + Q.V + dd - 20 * Q.k(), 214, C.K2(0.8446),
                                       C.path(C.rect(Q.V, Q.B, 94 + dd, 214 - Q.B, 60))))
    BODY['a'] = (0, W)
    return C.U(bowl, C.notch(P, W, 211, -1, -1), C.notch(P, W, 3, -1, +1), serif(P, W - 32 * k, 0, W, 0, 211, -1, (0, 1)))


def s_e(P):
    """S6 / S7: thanh H (tâm 104 như ZenDS); đuôi dưới cắt dọc ở x = tâm + 0.62 bán kính — đầu nét mảnh, khoảng mở rộng"""
    V, H = P.V, P.H; W = 94 + V + dW(P)
    yb = 104 + H / 2
    xc = W / 2 + 0.62 * W / 2
    body = C.D(sring('e', P, lambda Q, dd: (0, 0, 94 + Q.V + dd, 214, C.K2(0.8187), C.path(C.rect(Q.V, Q.B, 94 + dd, 214 - Q.B, 60)))),
               R(xc, yb, W + 40, 260))
    g('line', xc, yb, xc, 230)
    BODY['e'] = (0, W)
    return C.U(body, R(V - 1, yb - H, W - 1, yb))


def s_s(P):
    with widen(P): p = C.g_s(P)
    BODY['s'] = (p.bounds[0], p.bounds[2]); return p


def s_quest(P):
    """?: vòng ZenDS nới Δ; đầu trái tròn S6 (cắt ở y 50); chấm tròn Ø 1.05 V (S10)"""
    V, d, dd = P.V, P.d, dW(P); r = BALL * V / 2
    ring_ = C.oring('?', P, lambda Q: (0, -3, 94 + Q.V + dW(Q), 187, C.K2(0.6853, 0.541),
                                       C.path(C.rect(Q.V, -3 + Q.B, 94 + dW(Q), 187 - Q.B, 60))))
    body = C.D(ring_, R(-41, 90, 75 - d + dd / 2, 233))
    body = ball_left(P, body, 0, 50, 75 - d + dd / 2, 233)
    xs = 31 + dd / 2
    g('circ', xs + V / 2, 276 - r, r)
    BODY['?'] = (0, 94 + V + dd)
    return C.U(body, R(xs, 187 - P.B, xs + V, 276 - 2 * r - 20), circ(xs + V / 2, 276 - r, r))


CAPS = {'H': s_H, 'O': s_O, 'A': s_A, 'V': s_V, 'K': s_K, 'S': s_S}
LOWER = {'n': s_n, 'o': s_o, 'a': s_a, 'e': s_e, 's': s_s, 'u': s_u}
DIGS = {'2': s_2}
SYMS = {'?': s_quest}


def install():
    """đặt các hàm serif vào bảng của construct (để glyphset.compose / horn_place dùng)"""
    C.CAPS.update(CAPS); C.LOWER.update(LOWER); C.DIGS.update(DIGS); C.SYMS.update(SYMS)
