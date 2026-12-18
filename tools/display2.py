"""DS — ZenDS Display v2 (docs/07-display2.md): chữ hoa + số dựng lại theo Figma 2496:1347 (Bold, "Frame 10").

Hệ nét (Bold, px): thân V = 56, nét ngang mảnh H = 32, chéo "\\" đậm (bề ngang 56), chéo "/" mảnh (vuông góc ≈ 32),
lòng tròn viên thuốc rộng 38. Weight 400–700: V = P.V, H = P.F(32) (DS2), mọi chéo co theo slant_w.
Toạ độ như construct.py: y 0 = đường chữ hoa, 276 = chân, −3 / 279 = overshoot vòng.
Quy ước dời (DS3, như R21): mỗi thân giữ mép trái Bold, mỏng về bên phải; lòng nhận phần dư (lòng rộng ra ở weight
nhẹ); nét ngang giữ tâm (nóc giữ mép trên, đáy giữ mép dưới). Hình có đường cong lấy outline Bold của Figma rồi dời
theo vùng (DS4): vùng tường đứng co theo V/56, vùng tường ngang co theo H/32, vùng lòng giãn bù."""
import math, re
import construct as C
from construct import path, rect, poly, U, D, X, oring, K2, slant_w, para

FIG = {}   # outline Bold (SVG tuyệt đối từ Figma, gốc = góc trên-trái node) — chỉ đọc, dựng lại bằng zmap
FIG['B'] = ("M56 0C120.448 0 150 32.6832 150 73C150 95.3071 140.952 115.276 121.953 128.666C146.412 143.319 158 167.566 "
            "158 195C158 239.735 127.191 276 60 276H0V0H56ZM60 146C58.6508 146 57.3167 146.066 56 146.19V243.809C57.3167 "
            "243.933 58.6508 244 60 244C83.196 244 102 225.196 102 202V188C102 164.804 83.196 146 60 146ZM56 114C76.9868 "
            "114 94 96.9868 94 76V70C94 49.0132 76.9868 32 56 32V114Z")
FIG['D'] = ("M56 0C120.448 0 150 61.7847 150 138C150 214.215 120.448 276 56 276H0V0H56ZM56 244C76.9868 244 94 226.987 94 "
            "206V70C94 49.0132 76.9868 32 56 32V244Z")
FIG['P'] = ("M56 0C120.448 0 150 33.5786 150 75C150 116.421 120.448 150 56 150V276H0V0H56ZM56 118C76.9868 118 94 100.987 "
            "94 80V70C94 49.0132 76.9868 32 56 32V118Z")
FIG['R'] = ("M56 0C120.448 0 150 33.5786 150 75C150 99.5765 139.596 121.391 117.673 135.07L148 276H106L76.4561 150H56V276H0V0"
            "H56ZM56 118C76.9868 118 94 100.987 94 80V70C94 49.0132 76.9868 32 56 32V118Z")
FIG['S'] = ("M75 0C102.5 0 150 16.7847 150 93H94V51C94 40.5066 85.4934 32 75 32C64.5066 32 56 40.5066 56 51V98.8076C56 "
            "108.249 62.603 116.405 71.8379 118.37L97.1826 123.762C127.98 130.315 150 157.513 150 189C150 265.215 102.5 282 "
            "75 282C47.5 282 0 265.215 0 189H56V231C56 241.493 64.5066 250 75 250C85.4934 250 94 241.493 94 231V183.192C94 "
            "173.751 87.397 165.595 78.1621 163.63L52.8174 158.238C22.0199 151.685 0 124.487 0 93C0 16.7847 47.5 0 75 0Z")
FIG['2'] = ("M56 227.043V279H0V230.149C0 208.032 10.4525 187.216 28.1914 174.006L77.8906 136.996C88.0271 129.448 94 117.553 "
            "94 104.915V51C94 40.5066 85.4934 32 75 32C64.5066 32 56 40.5066 56 51V93H0C0 16.7847 47.5 0 75 0C102.5 0 150 "
            "16.7847 150 93C150 126.978 133.942 158.958 106.69 179.252L64.0547 211.002C58.9864 214.776 56 220.724 56 227.043Z")
FIG['3'] = ("M75 0C126.421 0 150 35.1492 150 76.5C150 100.977 141.737 123.279 124.329 137.406C141.738 152.272 150 175.743 150 "
            "201.5C150 245.013 126.421 282 75 282C23.7757 282 0.182056 245.296 0 202V189H56V231C56 241.493 64.5066 250 75 "
            "250C85.4934 250 94 241.493 94 231V153H56V121H94V51C94 40.5066 85.4934 32 75 32C64.5066 32 56 40.5066 56 51V93H0"
            "V76.5C0 35.1492 23.5786 0 75 0Z")
FIG['5'] = ("M56 90V0H0V122H74C85.0457 122 94 130.954 94 142V228C94 238.493 85.4934 247 75 247C64.5066 247 56 238.493 56 228"
            "V186H0C0 262.215 47.5 279 75 279C102.5 279 150 262.215 150 186V160C150 121.34 118.66 90 80 90H56Z")
FIG['6'] = ("M75 0C117.058 0 136.683 30.377 144.877 74H94V51C94 40.5066 85.4934 32 75 32C64.5066 32 56 40.5066 56 51V95.2109"
            "C61.8541 93.7647 68.1886 93 75.0137 93C126.435 93 150.014 136.42 150.014 187.5C150.014 238.58 126.435 282 "
            "75.0137 282C23.5923 282 0.0137 238.58 0.0137 187.5V138H0C0.358193 63.0924 14.3862 0 75 0ZM75.0137 125C64.5203 "
            "125 56.0137 133.507 56.0137 144V231C56.0137 241.493 64.5203 250 75.0137 250C85.5071 250 94.0137 241.493 "
            "94.0137 231V144C94.0137 133.507 85.5071 125 75.0137 125Z")
FIG['8'] = ("M75 0C126.421 0 150 35.1492 150 76.5C150 100.977 141.737 123.28 124.329 137.407C141.737 152.273 150 175.743 150 "
            "201.5C150 245.013 126.421 282 75 282C23.5786 282 0 245.013 0 201.5C0 175.743 8.26205 152.273 25.6699 137.407C8.26231 "
            "123.28 0 100.977 0 76.5C0 35.1492 23.5786 0 75 0ZM75 153C64.5066 153 56 161.507 56 172V231C56 241.493 64.5066 250 "
            "75 250C85.4934 250 94 241.493 94 231V172C94 161.507 85.4934 153 75 153ZM75 32C64.5066 32 56 40.5066 56 51V102"
            "C56 112.493 64.5066 121 75 121C85.4934 121 94 112.493 94 102V51C94 40.5066 85.4934 32 75 32Z")


def svg_contours(d, dx=0.0, dy=0.0):
    """SVG tuyệt đối M L H V C Z → contour dạng remap (khép kín)"""
    tk = re.findall(r'[MLHVCZ]|-?\d*\.?\d+(?:e-?\d+)?', d)
    out, cur, i, cmd, pt = [], None, 0, None, (0.0, 0.0)
    while i < len(tk):
        t = tk[i]
        if t in 'MLHVCZ': cmd = t; i += 1
        if cmd == 'Z':
            if math.dist(cur[-1][-1], cur[0][1]) > 1e-3: cur.append(('L', cur[0][1]))
            cmd = None; continue
        n = lambda k: float(tk[i + k])
        if cmd == 'M': pt = (n(0) + dx, n(1) + dy); cur = [('M', pt)]; out.append(cur); i += 2; cmd = 'L'
        elif cmd == 'L': pt = (n(0) + dx, n(1) + dy); cur.append(('L', pt)); i += 2
        elif cmd == 'H': pt = (n(0) + dx, pt[1]); cur.append(('L', pt)); i += 1
        elif cmd == 'V': pt = (pt[0], n(0) + dy); cur.append(('L', pt)); i += 1
        elif cmd == 'C':
            q = [(n(2 * k) + dx, n(2 * k + 1) + dy) for k in range(3)]; i += 6; pt = q[2]; cur.append(('C', *q))
    return out


def pl(bps):
    """hàm tuyến tính từng khúc qua các cặp (Bold → mới); ngoài hai đầu: dời song song"""
    bps = sorted(bps)
    def f(v):
        if v <= bps[0][0]: return v - bps[0][0] + bps[0][1]
        if v >= bps[-1][0]: return v - bps[-1][0] + bps[-1][1]
        for (a0, b0), (a1, b1) in zip(bps, bps[1:]):
            if a0 <= v <= a1: return b0 + (v - a0) * (b1 - b0) / (a1 - a0)
    return f


def zmap(ch, P, xs, ys, dy=0.0, xs2=None, ysplit=None):
    """DS4: outline Bold của Figma, dời điểm neo + tay nắm theo vùng. xs / ys: [(toạ độ Bold, toạ độ mới)];
    xs2 thay xs cho phần dưới ysplit (B: lòng dưới rộng hơn lòng trên)"""
    fx, fy = pl(xs), pl([(a + dy, b + dy) for a, b in ys]); fx2 = pl(xs2) if xs2 else fx
    F = lambda p: ((fx2 if (ysplit is not None and p[1] > ysplit) else fx)(p[0]), fy(p[1]))
    cs = []
    for c in svg_contours(FIG[ch], 0, dy):
        out = []; anchor = c[0][1]
        for s in c:
            if s[0] == 'C':
                a0 = out[-1][-1] if out else F(anchor)
                # tay nắm theo cùng hàm vùng của điểm neo nó bám (giữ hướng tiếp tuyến ngang / đứng)
                p0 = anchor; p3 = s[3]
                g0 = (fx2 if (ysplit is not None and p0[1] > ysplit) else fx); g3 = (fx2 if (ysplit is not None and p3[1] > ysplit) else fx)
                c1 = (F(p0)[0] + (g0(s[1][0]) - g0(p0[0])), F(p0)[1] + (fy(s[1][1]) - fy(p0[1])))
                c2 = (F(p3)[0] + (g3(s[2][0]) - g3(p3[0])), F(p3)[1] + (fy(s[2][1]) - fy(p3[1])))
                out.append(('C', c1, c2, F(p3)))
            else: out.append((s[0], F(s[1])))
            anchor = s[-1]
        cs.append(out)
    return C.T.to_path(cs, 'EVENODD')


def Hh(P): return P.F(32)


def XW(P, walls):
    """DS3: mỗi tường đứng (a, b) Bold giữ mép trái a, mỏng về bên phải: (a, a + (b − a)·V/56); lòng giữa các tường giãn bù
    (R21: đường tâm thân đứng yên, cả chữ dời −d → mép trái mỗi tường đứng yên)"""
    k = P.V / 56
    return [q for a, b in walls for q in ((a, a), (b, a + (b - a) * k))]


def YW(P, top=None, bot=None, mids=(), fix=()):
    """mốc y: nóc (y0, y1) giữ mép trên; đáy (y0, y1) giữ mép dưới; thanh giữa (y0, y1) giữ tâm; độ dày ×H/32;
    fix: các y đứng yên (đường chân, đỉnh thân)"""
    kh = Hh(P) / 32; out = [(y, y) for y in fix]
    if top: out += [(top[0], top[0]), (top[1], top[0] + (top[1] - top[0]) * kh)]
    for a, b in mids:
        c, h = (a + b) / 2, (b - a) * kh / 2; out += [(a, c - h), (b, c + h)]
    if bot: out += [(bot[0], bot[1] - (bot[1] - bot[0]) * kh), (bot[1], bot[1])]
    return out


# ---------------------------------------------------------------------------------------------------------- chữ
def ring(key, P, kx, x0=0.0):
    """vòng: elip (x0 … x0 + 94 + V) × (−3 … 279), lòng viên thuốc (x0 + V … x0 + 94) × (−3 + H … 279 − H)"""
    return oring('d2' + key, P, lambda Q: (x0, -3, x0 + 94 + Q.V, 279, K2(kx),
                                          path(rect(x0 + Q.V, -3 + Hh(Q), x0 + 94, 279 - Hh(Q), 60))))


KO2, KC2 = 0.6856, 0.8187       # DS5: O, 0 tròn hơn (tay nắm 51.4 / 75); C G Q U J vai vuông (61.4 / 75)
CTR = 134                       # DS6: tâm thanh giữa (E F H, nách K, đáy bụng P R) = 134 (Figma 118–150)


def g_A(P):
    """DS7: A đỉnh bằng 40…116, chân bề ngang 54 (mép trong song song mép ngoài, dốc 40 / 276); lòng tam giác nhọn
    đỉnh ở y = H (dưới nóc đúng một nét mảnh); thanh dày H, mép trên 188 (Figma)."""
    h = Hh(P); wl = slant_w(P, 54, 40, 276); W = 156 - 2 * (54 - wl)
    s = 40 / 276; xo = lambda y: s * (276 - y)                    # mép ngoài trái tại y
    yb = 204 - h / 2                                              # mép trên thanh (tâm thanh 204)
    xi = xo(yb) + wl
    out = path(poly((0, 276), (40, 0), (W - 40, 0), (W, 276), (W - wl, 276), (W - xo(204 + h / 2) - wl, 204 + h / 2),
                    (xo(204 + h / 2) + wl, 204 + h / 2), (wl, 276)))
    cnt = path(poly((xi, yb), (W - xi, yb), (W / 2, h)))
    return D(out, cnt)


def g_B(P):
    h = Hh(P)
    xs = XW(P, [(0, 56), (94, 150)]); xs2 = XW(P, [(0, 56), (102, 158)])
    return zmap('B', P, xs, YW(P, (0, 32), (244, 276), [(114, 146)]), xs2=xs2, ysplit=130)


def g_C(P):
    W = 94 + P.V; c = (P.V + 94) / 2
    return D(ring('C', P, KC2), path(rect(c, 118, W + 40, 158)))   # DS8: miệng 118–158 (cao 40, cố định)


def g_D(P): return zmap('D', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), (244, 276)))


def _EF(P, bottom=True):
    V, h = P.V, Hh(P); xr = V + 66
    ps = [path(rect(0, 0, V, 276)), path(rect(0, 0, xr, h)), path(rect(V / 2, CTR - h / 2, xr, CTR + h / 2))]
    if bottom: ps.append(path(rect(0, 276 - h, xr, 276)))
    return U(*ps)


def g_E(P): return _EF(P)
def g_F(P): return _EF(P, False)


def g_G(P):
    """DS9: G — vòng vai vuông mở từ 90 (đầu nét trên cắt ngang) tới thanh; thanh tâm 134 dày H, đầu trái thò vào lòng
    6 qua tâm lòng; khối phải đứng từ thanh xuống chân (mép phải thẳng), góc dưới khấc chéo (dốc 14.87 / 7.88) từ
    W − 22 trên đường chân"""
    V, h = P.V, Hh(P); W = 94 + V; c = (V + 94) / 2
    body = D(ring('G', P, KC2), path(rect(c, 90, W + 40, CTR + h / 2)))
    bar = path(rect(c - 6, CTR - h / 2, W, CTR + h / 2))
    sx, sy = 7.882, 14.872; xb = W - 22
    blk = path(poly((94, CTR - h / 2), (W, CTR - h / 2), (W, 276), (xb, 276), (94, 276 - sy * (xb - 94) / sx)))
    return U(body, bar, blk)


def g_H(P):
    V, h = P.V, Hh(P); W = 88 + V
    return U(path(rect(0, 0, V, 276)), path(rect(88, 0, W, 276)), path(rect(V / 2, CTR - h / 2, 88 + V / 2, CTR + h / 2)))


def g_I(P): return path(rect(0, 0, P.V, 276))


def g_J(P):
    """DS10: J — thân phải (mép trái 91.67) tới 138, vòng vai vuông x −2.33…, đầu nét trái cắt ngang ở 186"""
    V = P.V; x0 = -2.33; W = 91.67 + V
    r = ring('J', P, KC2, x0)
    body = D(r, path(rect(-30, -30, W + 30, 136)), path(rect(-30, 135, (x0 + V + 91.67) / 2, 186)))
    return U(body, path(rect(91.67, 0, W, 138.5)))


def g_K(P):
    """DS11: K — thân V; tay mảnh "/" (bề ngang 36, dốc 0.5077) từ góc trên-phải xuống thân; khối nối dày H tâm 134;
    chân đậm bề ngang 56 (dốc 17.2 / 123.5), góc trên-phải chân bo (cung Figma, co theo V/56), nách trong bo nhỏ"""
    V, h, k = P.V, Hh(P), P.k()
    wl = slant_w(P, 56, 17.2, 123.52); sl = 17.2 / 123.52
    W = 144 - (56 - V) - (56 - wl)
    xR = lambda y: W - sl * (276 - y); xL = lambda y: xR(y) - wl
    yt, yb = CTR - h / 2, CTR + h / 2
    wa = slant_w(P, 36, 59.9, 118); sa = 0.5077
    arm = path(poly((V - 1, (W - wa - V + 1) / sa), (W - wa, 0), (W, 0), (W - sa * yt, yt), (V - 1, yt)))
    p0 = (xR(yt) - 34.82 * k, yt); ye = yt + 34.48 * k
    yi = yb + 3.45 * k; e = (xL(yb) - 3.48 * k, yb)
    leg = [('M', (V - 1, yt)), ('L', p0), ('C', (p0[0] + 19.96 * k, yt), (xR(ye) - sl * 19.77 * k, ye - 19.77 * k), (xR(ye), ye)),
           ('L', (xR(276), 276)), ('L', (xL(276), 276)), ('L', (xL(yi), yi)),
           ('C', (xL(yi) - 0.28 * k, yi - 1.98 * k), (e[0] + 2.0 * k, yb), e), ('L', (V - 1, yb)), ('L', (V - 1, yt))]
    return U(path(rect(0, 0, V, 276)), arm, path(leg))


def g_L(P): return U(path(rect(0, 0, P.V, 276)), path(rect(0, 276 - Hh(P), P.V + 66, 276)))


def g_M(P):
    """DS12: M kiểu tương phản — thân trái mảnh (H), chéo "\\" đậm bề ngang 56 (dốc 58 / 276) từ góc trên-trái xuống
    đáy giữa, chéo "/" mảnh bề ngang 32 (dốc 60 / 276) từ đáy giữa lên thân phải V"""
    V, h = P.V, Hh(P)
    w1 = slant_w(P, 56, 58, 276); w2 = slant_w(P, 32, 60, 276)
    xb = 58 + w1                                                  # mép phải đáy chung
    xs = xb + 60 - w2                                             # mép trái thân phải = đầu trên chéo mảnh
    thin = path(poly((xb - w2, 276), (xb, 276), (xs + w2, 0), (xs, 0)))
    return U(path(rect(0, 0, h, 276)), para(0, w1 / 2, 276, 58 + w1 / 2, w1), thin, path(rect(xs, 0, xs + V, 276)))


def g_N(P):
    """DS13 / DS25: N — hai thân V (lòng 88 − V, giãn theo DS3), chéo mảnh nằm trong lòng, luôn nối góc trên thân trái
    (xa, 0) với góc dưới thân phải (xb, 276) ở mọi weight; độ dày vuông góc = F(31.2). Ở Bold (lòng 32) ra đúng hình Figma."""
    V = P.V; W = 88 + V; xa, xb = V, 88
    gw = xb - xa; t = P.F(32 * 138 / math.hypot(32, 138))
    vt = 138.0                                                    # độ dày theo phương đứng: giải t = vt·gw / hypot(gw, 276 − vt)
    for _ in range(60): vt = t * math.hypot(gw, 276 - vt) / gw
    s = gw / (276 - vt)
    top = lambda x: (x - xa) / s
    band = path(poly((xa - 1, top(xa - 1)), (xb + 1, top(xb + 1)), (xb + 1, top(xb + 1) + vt), (xa - 1, top(xa - 1) + vt)))
    band = C.T.combine([band, path(rect(xa - 2, 0, xb + 2, 276))], 'INTERSECT')
    return U(path(rect(0, 0, V, 276)), path(rect(88, 0, W, 276)), band)


def g_O(P): return ring('O', P, KO2)


def g_P(P): return zmap('P', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), None, [(118, 150)], fix=(276,)))


def g_Q(P):
    """DS14: Q — vòng vai vuông + đuôi mảnh: dải giữa hai đường song song dốc 66 / 114, bề ngang 36 (vuông góc ≈ 31),
    nóc đuôi ngang ở 162 trong lòng, mép trái qua (66 − d, 162)"""
    d = P.d; w = slant_w(P, 36, 66, 114); x0 = 66 - d
    tail = path(poly((x0, 162), (x0 + w, 162), (x0 + w + 66, 276), (x0 + 66, 276)))
    return U(ring('Q', P, KC2), tail)


def g_R(P):
    return zmap('R', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), None, [(118, 150)], fix=(276,)))


def g_S(P):
    return zmap('S', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), (250, 282)), dy=-3)


def g_T(P):
    V, h = P.V, Hh(P); c = 76 - P.d
    return U(path(rect(c - V / 2, 0, c + V / 2, 276)), path(rect(c - V / 2 - 48, 0, c + V / 2 + 48, h)))


def g_U(P):
    V = P.V; W = 94 + V
    # DS3b: bụng cắt ở 136, thân xuống 138.5 — hai mép trái trùng khít trên đoạn tiếp tuyến đứng làm phép hợp mất bụng (U 400)
    return U(D(ring('U', P, KC2), path(rect(-30, -30, W + 30, 136))), path(rect(0, 0, V, 138.5)), path(rect(94, 0, W, 138.5)))


def g_V(P):
    """DS15: V — chéo "\\" đậm bề ngang 56 (dốc 48 / 276), chéo "/" mảnh bề ngang 32 (dốc 51 / 276), đáy bằng"""
    w1 = slant_w(P, 56, 48, 276); w2 = slant_w(P, 32, 51, 276)
    W = 48 + w1 + 1 + 51                                          # đáy chéo mảnh vượt đáy chéo đậm 1 (Figma 105 / 104)
    return U(para(0, w1 / 2, 276, 48 + w1 / 2, w1), para(0, W - w2 / 2, 276, W - 51 - w2 / 2, w2))


def g_W(P):
    """DS16: W — hai chéo ngoài đậm thu nhẹ (đỉnh 54 → đáy 44), hai chéo trong mảnh 32 (dốc 34 / 276) gặp nhau thành
    đỉnh bằng 35 ở nóc; đối xứng"""
    w1 = slant_w(P, 54, 40, 276); w1b = w1 * 44 / 54; w2 = slant_w(P, 32, 34, 276); k = P.k()
    xr = 40 + w1b + 10 * k                                        # mép phải đáy chéo mảnh trái (Bold 94)
    aL = xr + 34 - w2                                             # mép trái đỉnh giữa (Bold 96)
    c = aL + (w2 + 3 * k) / 2                                     # trục đối xứng (Bold 113.5)
    left = path(poly((0, 0), (w1, 0), (40 + w1b, 276), (40, 276)))
    thin = path(poly((xr - w2, 276), (xr, 276), (aL + w2, 0), (aL, 0)))
    import pathops
    m = lambda p: pathops.simplify(C._xf(p, a=-1, e=2 * c), fix_winding=True)
    return U(left, thin, m(left), m(thin))


def g_X(P):
    """DS17: X — chéo "\\" đậm bề ngang 56 (dốc 120 / 276); chéo "/" mảnh bề ngang 32 gãy ở giao điểm: nửa trên (như tay
    phải Y) tới mép phải chéo đậm ở 138, nửa dưới từ mép trái chéo đậm ở 138 xuống — cùng dốc 60 / 138 (Figma)"""
    w1 = slant_w(P, 56, 120, 276); W = 120 + w1; w2 = slant_w(P, 32, 60, 138); s = 60 / 138
    up = path(poly((W - w2, 0), (W, 0), (60 + w1, 138), (60 + w1 - w2, 138)))
    lo = path(poly((60, 138), (60 + w2, 138), (w2, 276), (0, 276)))
    return U(para(0, w1 / 2, 276, 120 + w1 / 2, w1), up, lo)


def g_Y(P):
    """DS18: Y — hai tay như nửa trên X (gặp nhau ở 138), thân V canh giữa chéo đậm tại 138"""
    w1 = slant_w(P, 56, 120, 276); W = 120 + w1; w2 = slant_w(P, 32, 120, 276)
    s1 = s2 = 120 / 276                                           # hai tay đối xứng độ dốc (Figma 60 / 138)
    c = 60 + w1 / 2
    thick = path(poly((0, 0), (w1, 0), (w1 + 138 * s1, 138), (138 * s1, 138)))
    thin = path(poly((W - w2, 0), (W, 0), (W - 138 * s2, 138), (W - w2 - 138 * s2, 138)))
    arms = C.T.combine([U(thick, thin), path(rect(-10, -10, W + 10, 138))], 'INTERSECT')
    return U(arms, path(rect(c - P.V / 2, 137, c + P.V / 2, 276)))


def g_Z(P):
    h = Hh(P); wz = slant_w(P, 56, 76, 212); W = 76 + wz
    return U(path(rect(0, 0, W, h)), path(rect(0, 276 - h, W, 276)), para(h - 1, W - wz / 2, 277 - h, wz / 2, wz))


def g_Dcroat(P):
    h = Hh(P)
    return U(g_D(P), path(rect(-20, 138 - h / 2, P.V + 20, 138 + h / 2)))


# ---------------------------------------------------------------------------------------------------------- số
def g_0(P):
    """DS19: 0 = vòng O + vạch đứng giữa lòng rộng F(16), cao 48 (114–162)"""
    w = P.F(16); c = (P.V + 94) / 2
    return U(ring('0', P, KO2), path(rect(c - w / 2, 114, c + w / 2, 162)))


def g_0plain(P): return ring('0', P, KO2)


def g_1(P): return U(path(rect(32, 0, 32 + P.V, 276)), path(rect(0, 0, 32, Hh(P))))


def g_2(P):
    h = Hh(P)
    body = zmap('2', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), fix=(279,)), dy=-3)
    return U(body, path(rect(0, 276 - h, 148 - (56 - P.V), 276)))


def g_3(P):
    return zmap('3', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), (250, 282), [(121, 153)]), dy=-3)


def g_4(P):
    """DS20: 4 mở — thân V (mép trái 89); chéo mảnh: mép ngoài từ góc trên-trái thân (89, 0) dốc 89 / 186.6, bề ngang 32;
    thanh dày H tâm 202, đầu trái bằng mép ngoài chéo tại mép trên thanh, thò 20 qua mép phải thân"""
    V, h = P.V, Hh(P); x, s = 89, 89 / 186.56
    yt = 202 - h / 2; w2 = slant_w(P, 32.27, 89, 186.56)
    xo = lambda y: x - s * y
    diag = path(poly((x, 0), (x + w2, 0), (xo(yt + 1) + w2, yt + 1), (xo(yt + 1), yt + 1)))
    return U(path(rect(x, 0, x + V, 276)), diag, path(rect(xo(yt), yt, x + V + 20, 202 + h / 2)))


def g_5(P):
    h = Hh(P)
    body = zmap('5', P, XW(P, [(0, 56), (94, 150)]), YW(P, None, (247, 279), [(90, 122)], fix=(0,)))
    return U(body, path(rect(0, 0, 148 - (56 - P.V), h)))


def g_6(P):
    return zmap('6', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), (250, 282), [(93, 125)]), dy=-3)


def g_7(P):
    h = Hh(P); w = slant_w(P, 60, 70, 244); W = 148 - (60 - w)
    return U(path(rect(0, 0, W, h)), path(poly((W - w, h - 1), (W, h - 1), (W - 70, 276), (W - 70 - w, 276))))


def g_8(P):
    return zmap('8', P, XW(P, [(0, 56), (94, 150)]), YW(P, (0, 32), (250, 282), [(121, 153)]), dy=-3)


def g_9(P): return C._rot180(g_6(P), 94 + P.V, 276)


CAPS = dict(A=g_A, B=g_B, C=g_C, D=g_D, E=g_E, F=g_F, G=g_G, H=g_H, I=g_I, J=g_J, K=g_K, L=g_L, M=g_M, N=g_N, O=g_O,
            P=g_P, Q=g_Q, R=g_R, S=g_S, T=g_T, U=g_U, V=g_V, W=g_W, X=g_X, Y=g_Y, Z=g_Z)
CAPS['Đ'] = g_Dcroat
DIGS = {'0': g_0, '1': g_1, '2': g_2, '3': g_3, '4': g_4, '5': g_5, '6': g_6, '7': g_7, '8': g_8, '9': g_9}


def install():
    """DS1: thay chữ hoa + số của construct bằng bộ Display v2 (cả tên hàm toàn cục, để ký hiệu dựng từ chữ — $ ¥ ™ … —
    và chữ Latin mở rộng dùng hình mới)"""
    import glyphset as GS
    C.CAPS.update(CAPS); C.DIGS.update(DIGS)
    for ch, f in list(CAPS.items()) + list(DIGS.items()):
        nm = {'Đ': 'g_Dcroat'}.get(ch, 'g_' + ch)
        setattr(C, nm, f)
    C.g_0plain = g_0plain
    GS.CAP_DY.clear()                                     # hàm dựng mới đã đặt vòng ở −3
    # DS2: nguyên tắc nét của Display áp cho mọi ký hiệu dựng chung (ngoặc, gạch, toán, mũi tên, € £ ? …): nét ngang
    # "B" (Bold 48 ở ZenDS) = nét mảnh H = F(32). Hình dựng bằng dời điểm theo _hB (ẞ, Cyrillic) giữ khung ZenDS.
    C.P.B = property(lambda self: self.F(32))
    C._hB = lambda P: 32 - P.B
    C.SYMS['©'] = lambda P: g_circled(P, 'C'); C.SYMS['®'] = lambda P: g_circled(P, 'R'); C.SYMS['™'] = g_tm
    GS.LIGA[:] = ['T_T']                                  # DS21: chỉ chữ hoa → bỏ ff ft tt tf; giữ T_T (dlig)


def _src(P):
    """bảng nét nguồn cho chữ nhỏ (R25: thân × 1.15)"""
    fw = P.w + 1
    if fw not in C.STEMS: C.STEMS[fw] = C.STEMS[P.w] * 1.15
    return C.P(fw)


def _scaled(ch, P, s):
    g = CAPS[ch](_src(P)); return C._xf(g, a=s, d=s)


SM = 0.5                         # DS23: chữ trong © ® cao 0.5 cap; ™ cao 140 / 276


def g_circled(P, ch):
    """DS23: © ® — vòng oval (tay nắm như O) thành đứng 0.575 V, thành ngang 0.575 H, lòng viên thuốc; chữ C / R của
    Display ở nét nguồn × 1.15, thu 0.5, canh tâm (tâm 138); khe chữ–vòng 24"""
    sv, sh = 0.575 * P.V, 0.575 * Hh(P)
    L = _scaled(ch, P, SM); b = L.bounds; lw = b[2] - b[0]
    W = lw + 2 * (sv + 24); cx = W / 2
    ring_ = X(path(C.ellipse(0, -3, W, 279, KO2, 0.5404)), path(rect(sv, -3 + sh, W - sv, 279 - sh, 60)))
    return U(ring_, C._shift(L, cx - (b[0] + b[2]) / 2, 138 - (b[1] + b[3]) / 2))


def g_tm(P):
    """DS23: ™ — T và M của Display ở nét nguồn × 1.15, thu 140 / 276, đỉnh ở đường chữ hoa, khe 12"""
    s = 140 / 276
    T_ = _scaled('T', P, s); M_ = _scaled('M', P, s); bt = T_.bounds
    return U(T_, C._shift(M_, bt[2] + 12 - M_.bounds[0], 0))


LOWER_MAP = {'ĸ': 'K', 'ı': 'I', 'ȷ': 'J', 'ſ': 'S'}


def _up(c):
    if c in LOWER_MAP: return LOWER_MAP[c]
    u = c.upper()
    return u if len(u) == 1 and u != c else None


def caps_only(G):
    """DS21: Display chỉ có chữ hoa — mọi chữ thường (Latin, Việt, Cyrillic, ĸ ı ȷ ſ) không có glyph riêng: bảng mã trỏ
    thẳng vào glyph chữ hoa (cùng kerning, cùng ss01). ß giữ glyph (hình ẞ) để ccmp tách thành SS.
    → {chữ thường: chữ hoa}, đã xoá chữ thường khỏi G"""
    alias = {}
    for c in list(G):
        if len(c) != 1 or not c.islower() or c == 'ß': continue
        u = _up(c)
        if u and u in G: alias[c] = u
    for c in alias: del G[c]
    for c in [c for c in G if c.endswith('.ss01') and c[0].islower()]: del G[c]
    if 'ß' in G and 'ẞ' in G: G['ß'] = G['ẞ']
    return alias
