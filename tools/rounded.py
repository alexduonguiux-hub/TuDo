"""ZenDS Rounded — RD1–RD4 (docs/04-rounded.md): bo góc nhẹ trên outline ZenDS hoàn chỉnh.

Không vẽ lại chữ: mỗi glyph ZenDS (đã dựng, đã ghép dấu) đi qua bộ lọc bo góc. Góc = điểm neo có tiếp tuyến gãy
≥ 12°. Góc lồi bo bán kính RO·V, góc lõm RI·V (V = nét đứng của weight) — bo theo nét nên mọi weight trông như nhau.
Cung bo: một đoạn Bézier, tay nắm 4/3·tan(α/4)·r (α = góc quay) — tiếp tuyến liền (G1) với hai cạnh.
Bán kính co lại nếu cạnh kề ngắn: đoạn cắt ≤ 0.45 độ dài cạnh (góc nhỏ như khấc vẫn còn hình).
"""
import math
import pathops

RO, RI = 0.20, 0.0             # RD1 / RD2: góc lồi 0.20 V; góc gấp (lõm) giữ sắc — designer 2026-12-17
TURN_MIN = 12                  # RD3: gãy dưới 12° coi là trơn
SHARP = 135                    # RD3b: góc nhọn (trong < 45°, gãy > 135°) giữ sắc — mũi dấu trăng, mũi nhọn
CAP = 0.45                     # RD4: đoạn cắt tối đa 0.45 cạnh kề
D_MIN = 1.5                    # RD4b: cung bo nhỏ hơn 1.5 px (3.75 u) không thấy được, lại méo khi đổi bậc hai → giữ sắc


def _bz(p, t):
    u = 1 - t
    return (u**3 * p[0][0] + 3 * u * u * t * p[1][0] + 3 * u * t * t * p[2][0] + t**3 * p[3][0],
            u**3 * p[0][1] + 3 * u * u * t * p[1][1] + 3 * u * t * t * p[2][1] + t**3 * p[3][1])


def _split(p, t):
    a = [(p[i][0] + (p[i + 1][0] - p[i][0]) * t, p[i][1] + (p[i + 1][1] - p[i][1]) * t) for i in range(3)]
    b = [(a[i][0] + (a[i + 1][0] - a[i][0]) * t, a[i][1] + (a[i + 1][1] - a[i][1]) * t) for i in range(2)]
    c = (b[0][0] + (b[1][0] - b[0][0]) * t, b[0][1] + (b[1][1] - b[0][1]) * t)
    return (p[0], a[0], b[0], c), (c, b[1], a[2], p[3])


def _sub(p, t0, t1):
    if t1 < 1: p = _split(p, t1)[0]
    if t0 > 0: p = _split(p, t0 / t1)[1]
    return p


class Seg:
    def __init__(self, p):                      # p: 4 điểm (đường thẳng: tay nắm ở 1/3, 2/3)
        self.p = p; self.line = False
        n = 32; pts = [_bz(p, i / n) for i in range(n + 1)]
        self.cum = [0.0]
        for i in range(n): self.cum.append(self.cum[-1] + math.dist(pts[i], pts[i + 1]))
        self.L = self.cum[-1]

    def t_at(self, s):                          # tham số tại độ dài cung s
        s = min(max(s, 0), self.L); n = len(self.cum) - 1
        for i in range(n):
            if self.cum[i + 1] >= s:
                f = (s - self.cum[i]) / max(self.cum[i + 1] - self.cum[i], 1e-9); return (i + f) / n
        return 1.0

    def tan(self, end):
        p = self.p
        if end == 0:
            for q in (p[1], p[2], p[3]):
                if math.dist(q, p[0]) > 1e-6: return _u((q[0] - p[0][0], q[1] - p[0][1]))
        else:
            for q in (p[2], p[1], p[0]):
                if math.dist(q, p[3]) > 1e-6: return _u((p[3][0] - q[0], p[3][1] - q[1]))
        return (1, 0)


def _u(v): l = math.hypot(*v) or 1; return (v[0] / l, v[1] / l)


def round_contour(segs, ro, ri, orient):
    """segs: [Seg] khép kín (seg i kết thúc ở neo i). orient: +1 / −1 chiều contour (dấu diện tích)"""
    n = len(segs)
    if n < 2: return [s.p for s in segs], 0
    d = [0.0] * n; turn = [0.0] * n                   # góc tại neo i = cuối seg i / đầu seg i+1
    for i in range(n):
        a = segs[i].tan(1); b = segs[(i + 1) % n].tan(0)
        cr = a[0] * b[1] - a[1] * b[0]; dt = a[0] * b[0] + a[1] * b[1]
        ang = math.atan2(cr, dt)
        if abs(math.degrees(ang)) < TURN_MIN or abs(math.degrees(ang)) > SHARP: continue
        convex = (ang * orient) > 0
        r = ro if convex else ri
        if r <= 0: continue
        al = abs(ang); dd = r * math.tan(al / 2)
        dd = min(dd, CAP * segs[i].L, CAP * segs[(i + 1) % n].L)
        if dd < D_MIN: continue
        d[i] = dd; turn[i] = al
    out = []; cnt = 0
    for i in range(n):
        s = segs[i]
        t0 = s.t_at(d[i - 1]) if d[i - 1] > 0 else 0.0
        t1 = s.t_at(s.L - d[i]) if d[i] > 0 else 1.0
        if t1 <= t0 + 1e-6: t1 = min(1.0, t0 + 1e-6)
        out.append(_sub(s.p, t0, t1))
        if d[i] > 0:
            nx = segs[(i + 1) % n]
            A = out[-1][3]; tB = nx.t_at(d[i]); B = _bz(nx.p, tB)
            ta = Seg(out[-1]).tan(1)                        # tiếp tuyến tại điểm cắt (không phải tại góc cũ)
            tb = Seg(_split(nx.p, tB)[1]).tan(0) if tB < 1 else nx.tan(1)
            al = math.acos(max(-1, min(1, ta[0] * tb[0] + ta[1] * tb[1])))
            if al > 1e-3: turn[i] = al
            rr = d[i] / math.tan(turn[i] / 2); h = 4 / 3 * math.tan(turn[i] / 4) * rr
            out.append((A, (A[0] + ta[0] * h, A[1] + ta[1] * h), (B[0] - tb[0] * h, B[1] - tb[1] * h), B)); cnt += 1
    # đoạn đầu đã cắt theo góc cuối (neo n−1): ổn vì d[i−1] với i = 0 là d[−1]
    return out, cnt


def _carea(c):
    from fontTools.pens.areaPen import AreaPen
    q = pathops.Path(); c.draw(q.getPen()); a = AreaPen(); q.draw(a); return a.value


def _area(segs):
    a = 0
    for s in segs:
        for k in range(8):
            p = _bz(s.p, k / 8); q = _bz(s.p, (k + 1) / 8); a += p[0] * q[1] - q[0] * p[1]
    return a


ITALIC = False          # IT3 (build_r21 … italic)
K_DOT = 1.128                  # RD6: chấm tròn cùng diện tích chấm vuông (Ø = 1.128·√(w·h))
K_MARK = 1.15                  # RD9 (designer 18/12: "tăng size các chấm dấu lên một chút trừ chấm chữ i"): chấm dấu Ø × 1.15


def is_mark_dot(w, h, V):
    """RD9: chấm của dấu = chấm dẹt (nặng, chấm trên hoa: V × F(17)) hoặc vuông nhỏ hơn nét (hai chấm ¨: E × E).
    Không phải: chấm i / j / ˙ thường (V × E), chấm câu (V × V)."""
    return h < 0.6 * w or (abs(w - h) < 0.05 * max(w, h) and w < 0.85 * V)


_EC = {}


def _E(V):
    """E (= F(36), cao chấm i / cạnh chấm ¨) của weight có nét V"""
    if V not in _EC:
        import construct as C
        w = min(C.STEMS, key=lambda w: abs(C.P(w).V - V)); _EC[V] = C.P(w).E
    return _EC[V]


def dot_d(w, h, V):
    """RD9b (designer 18/12: "sao chấm G còn nhỏ"): mọi chấm dấu (nặng, chấm trên hoa, ¨) cùng một Ø = chấm ¨ đã tăng
    = 1.128 · E · 1.15 — chấm dẹt V × F(17) không còn nhỏ hơn chấm ¨. Chấm i / chấm câu: cùng diện tích chấm vuông."""
    if is_mark_dot(w, h, V): return K_DOT * K_MARK * _E(V)
    return K_DOT * math.sqrt(w * h)


def _dot(c, V):
    """RD6: contour là chấm (hình chữ nhật trục đứng, rộng đúng V, hoặc vuông ≤ V) → (x0, y0, x1, y1) hoặc None"""
    pts = []
    for op, a in c.segments:
        if op in ('moveTo', 'lineTo'): pts.append(tuple(a[0]))
        elif op == 'closePath': pass
        else: return None
    if len(pts) > 4 and math.dist(pts[0], pts[-1]) < 1e-6: pts = pts[:-1]
    if len(pts) != 4: return None
    xs = sorted(set(round(p[0], 2) for p in pts)); ys = sorted(set(round(p[1], 2) for p in pts))
    if len(xs) != 2 or len(ys) != 2: return None
    w, h = xs[1] - xs[0], ys[1] - ys[0]
    if (abs(w - V) < 0.6 and h <= 1.05 * V) or (abs(w - h) < 0.05 * max(w, h) and w <= 1.05 * V):
        return xs[0], ys[0], xs[1], ys[1]
    return None


def dot_circle(b, base=276, V=None):
    """chấm vuông → chấm tròn Ø = 1.128·√(w·h); chấm dẹt dưới đường chân (nặng) giữ mép trên, chấm dẹt trên chữ (i j,
    chấm trên) giữ mép dưới — khe chấm–chữ không đổi; chấm vuông giữ tâm (vượt như chữ tròn)"""
    x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; cx = (x0 + x1) / 2
    mark = V is not None and is_mark_dot(w, h, V)
    d = dot_d(w, h, V) if V is not None else K_DOT * math.sqrt(w * h)
    if (h < 0.95 * w or mark) and y0 >= base - 1: cy = y0 + d / 2
    elif h < 0.95 * w or mark: cy = y1 - d / 2              # RD9: chấm dấu trên chữ giữ đáy → khe dấu–chữ không đổi
    else: cy = (y0 + y1) / 2
    r = d / 2; k = 0.5523 * r
    p = pathops.Path(); pen = p.getPen()
    pen.moveTo((cx, cy - r)); pen.curveTo((cx + k, cy - r), (cx + r, cy - k), (cx + r, cy))
    pen.curveTo((cx + r, cy + k), (cx + k, cy + r), (cx, cy + r)); pen.curveTo((cx - k, cy + r), (cx - r, cy + k), (cx - r, cy))
    pen.curveTo((cx - r, cy - k), (cx - k, cy - r), (cx, cy - r)); pen.closePath()
    if ITALIC:                                             # IT3: dựng sẵn nghiêng ngược → sau phép nghiêng vẫn tròn
        import italic as IT; p = IT.unshear_about(p, cx, cy)
    return p


def round_path(path, V, ro=RO, ri=RI):
    """chiều mực: lấy theo contour có |diện tích| lớn nhất (luôn là viền ngoài) — lòng chữ ngược chiều nên góc
    lồi của lòng là góc lõm của mực"""
    path = pathops.simplify(path, fix_winding=True)
    big = max(path.contours, key=lambda c: abs(_carea(c)), default=None)
    og = 1 if big is not None and _carea(big) > 0 else -1
    out = pathops.Path(); pen = out.getPen(); dots = []
    for c in path.contours:
        b = _dot(c, V)
        if b is not None: dots.append(dot_circle(b, V=V)); continue
        segs = []; cur = st = None
        for op, pts in c.segments:
            if op == 'moveTo': cur = st = tuple(pts[0])
            elif op == 'lineTo':
                q = tuple(pts[0])
                if math.dist(cur, q) > 1e-6:
                    s = Seg((cur, (cur[0] + (q[0] - cur[0]) / 3, cur[1] + (q[1] - cur[1]) / 3),
                             (cur[0] + 2 * (q[0] - cur[0]) / 3, cur[1] + 2 * (q[1] - cur[1]) / 3), q)); s.line = True
                    segs.append(s)
                cur = q
            elif op == 'curveTo':
                q = tuple(pts[2]); segs.append(Seg((cur, tuple(pts[0]), tuple(pts[1]), q))); cur = q
            elif op == 'closePath':
                if math.dist(cur, st) > 1e-6:
                    s = Seg((cur, (cur[0] + (st[0] - cur[0]) / 3, cur[1] + (st[1] - cur[1]) / 3),
                             (cur[0] + 2 * (st[0] - cur[0]) / 3, cur[1] + 2 * (st[1] - cur[1]) / 3), st)); s.line = True
                    segs.append(s)
        if not segs: continue
        res, _ = round_contour(segs, ro * V, ri * V, og)
        pen.moveTo(res[0][0])
        for i, p in enumerate(res):
            straight = abs((p[3][0] - p[0][0]) * (p[1][1] - p[0][1]) - (p[3][1] - p[0][1]) * (p[1][0] - p[0][0])) < 1e-6 and \
                       abs((p[3][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[3][1] - p[0][1]) * (p[2][0] - p[0][0])) < 1e-6
            if straight: pen.lineTo(p[3])
            else: pen.curveTo(p[1], p[2], p[3])
        pen.closePath()
    for q in dots: out = pathops.op(out, q, pathops.PathOp.UNION)
    out = pathops.simplify(out, fix_winding=True)
    import glyphset as GS
    return GS.drop_slivers(out, 4.0)


def comma(P):
    """RD7: dấu phẩy (và ; ‚ „ ’ ‘ “ ” dựng từ nó): đầu = chấm tròn RD6 (Ø 1.128 V, tâm như chấm vuông); đuôi giữ bề ngang
    và độ dốc ZenDS (R22b: 22 / 44, ngang ½ V), mép phải tiếp tuyến vòng đầu, đáy ở y 320 như ZenDS"""
    import construct as C
    V = P.V; w = C.slant_w(P, 28, 22, 44)
    r = K_DOT * V / 2; cx, cy = V / 2, 276 - V / 2
    d = (-22 / math.hypot(22, 44), 44 / math.hypot(22, 44)); n = (d[1], -d[0])          # n: pháp tuyến bên phải đuôi
    if n[0] < 0: n = (-n[0], -n[1])
    wp = w * abs(n[0])                                         # bề dày vuông góc của đuôi
    T = (cx + n[0] * r, cy + n[1] * r)
    s = (320 - T[1]) / d[1]; Tb = (T[0] + d[0] * s, 320)
    q = [T, Tb, (Tb[0] - wp / n[0], 320), (T[0] - n[0] * wp, T[1] - n[1] * wp)]
    tail = C.path(C.poly(*q))
    return C.U(dot_circle((0, 276 - V, V, 276)), tail)


def install():
    """build_r21.py rounded: thay dấu phẩy ZenDS bằng RD7 trước khi dựng glyph"""
    import construct as C
    C._comma = comma
    import tucap as TC                                  # TC13: chấm nặng tròn to hơn chấm vuông → ss01 nâng chân theo Ø
    TC.DOT_H = lambda w, h: dot_d(w, h, w)
