"""TUDO — R20: đổi weight trên CÂY DỰNG HÌNH (không gọt outline đã hợp).

Mỗi hình cơ bản là một nét riêng → độ dày đo trên chính nó (không có khớp nối làm sai số đo):
- nét mực (+): mỗi cạnh lùi vào trong (t − F(t)) / 2 theo pháp tuyến, t = khoảng cách tới cạnh đối diện của
  chính hình đó. Đường tâm nét đứng yên (khung giữ nguyên), chữ hẹp lại đúng phần nét mất đi.
- cạnh nằm trên đường kẻ (chân, x-height, cap, overshoot, descender): đứng yên, cạnh đối diện lùi cả (t − F).
- cạnh đầu nét (t đo theo chiều dài nét > T_END): đứng yên — tầm với đầu nét / đuôi cố định.
- vòng (elip loại trừ viên thuốc): elip co theo mép ngoài, viên thuốc nở theo mép trong, mỗi phía (t − F) / 2.
- khối trừ còn lại (nhát cắt): giữ nguyên.
Đơn vị px Figma (1 px = 2.5 u).
"""
import math
import pathops
import tree as T

K = 2.5
T_END = 72.0             # px: dày hơn = đang đo dọc thân nét → cạnh đó là đầu nét
BASES = (423, 808)
ZONE_OFF = (0, 3, -208, -211, -276, -279, 74, 71, 68)


def zones():
    return [b + o for b in BASES for o in ZONE_OFF]
ZONES = zones()


def on_zone(y): return any(abs(y - z) <= 1.2 for z in ZONES)


class Weight:
    def __init__(self, stem_u):
        self.s = stem_u                      # thân đích (u) — Bold 140

    def F(self, tpx):
        t = tpx * K
        return min(t, self.s * math.sqrt(max(t, 0) / 140.0)) / K


# ---------- tiện ích ----------
def _unit(v):
    L = math.hypot(*v); return (v[0] / L, v[1] / L) if L > 1e-9 else None


def _bz(p0, s, t):
    if s[0] == 'L': return (p0[0] + (s[1][0] - p0[0]) * t, p0[1] + (s[1][1] - p0[1]) * t)
    _, c1, c2, p3 = s; u = 1 - t
    return (u**3 * p0[0] + 3*u*u*t * c1[0] + 3*u*t*t * c2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3*u*u*t * c1[1] + 3*u*t*t * c2[1] + t**3 * p3[1])


def _tan(p0, s, t):
    if s[0] == 'L': return _unit((s[1][0] - p0[0], s[1][1] - p0[1]))
    _, c1, c2, p3 = s; u = 1 - t
    d = (3*u*u*(c1[0]-p0[0]) + 6*u*t*(c2[0]-c1[0]) + 3*t*t*(p3[0]-c2[0]),
         3*u*u*(c1[1]-p0[1]) + 6*u*t*(c2[1]-c1[1]) + 3*t*t*(p3[1]-c2[1]))
    return _unit(d) or _unit((p3[0] - p0[0], p3[1] - p0[1]))


def path_contours(p):
    """pathops.Path → [(start, [('L', p) | ('C', c1, c2, p)])] (bỏ đoạn rỗng)"""
    out = []
    for c in p.contours:
        segs = []; start = None; cur = None
        for op, pts in c.segments:
            if op == 'moveTo': start = cur = pts[0]
            elif op == 'lineTo':
                if math.dist(cur, pts[0]) > 1e-6: segs.append(('L', pts[0])); cur = pts[0]
            elif op == 'curveTo': segs.append(('C',) + tuple(pts)); cur = pts[-1]
            elif op == 'qCurveTo':
                q0 = cur; q1, q2 = pts[0], pts[-1]
                segs.append(('C', (q0[0] + 2/3*(q1[0]-q0[0]), q0[1] + 2/3*(q1[1]-q0[1])),
                             (q2[0] + 2/3*(q1[0]-q2[0]), q2[1] + 2/3*(q1[1]-q2[1])), q2)); cur = q2
            elif op in ('closePath', 'endPath'):
                if segs and math.dist(cur, start) > 1e-6: segs.append(('L', start))
        if start is not None and segs: out.append((start, segs))
    return out


def contours_path(cs):
    p = pathops.Path(); pen = p.getPen()
    for st, segs in cs:
        pen.moveTo(st)
        for s in segs:
            if s[0] == 'L': pen.lineTo(s[1])
            else: pen.curveTo(*s[1:])
        pen.closePath()
    return pathops.simplify(p, fix_winding=True)


def _flat(cs):
    A, B = [], []
    for st, segs in cs:
        p = st
        for s in segs:
            n = 1 if s[0] == 'L' else 24
            pts = [_bz(p, s, i / n) for i in range(n + 1)]
            for i in range(n): A.append(pts[i]); B.append(pts[i + 1])
            p = s[-1]
    return A, B


def _ray(o, d, A, B):
    best = None
    for a, b in zip(A, B):
        e = (b[0] - a[0], b[1] - a[1]); den = d[0] * e[1] - d[1] * e[0]
        if abs(den) < 1e-12: continue
        w = (a[0] - o[0], a[1] - o[1])
        t = (w[0] * e[1] - w[1] * e[0]) / den; u = (w[0] * d[1] - w[1] * d[0]) / den
        if t > 0.5 and -1e-6 <= u <= 1 + 1e-6 and (best is None or t < best[0]):
            best = (t, (o[0] + d[0] * t, o[1] + d[1] * t), e)
    return best


def _inter(a, u, b, w):
    den = u[0] * w[1] - u[1] * w[0]
    if abs(den) < 1e-9: return None
    t = ((b[0] - a[0]) * w[1] - (b[1] - a[1]) * w[0]) / den
    return (a[0] + u[0] * t, a[1] + u[1] * t)


def _partner(p, cs, a, b, nr):
    """cạnh thẳng song song ngược chiều gần nhất ở phía mực, cùng chiếu ≥ 10 px, giữa là mực → khoảng cách"""
    L = math.dist(a, b); u = _unit((b[0] - a[0], b[1] - a[1]))
    if not u: return None
    best = None
    for st, segs in cs:
        q = st
        for s in segs:
            if s[0] == 'L':
                c, d = q, s[1]; w = _unit((d[0] - c[0], d[1] - c[1]))
                if w and u[0] * w[0] + u[1] * w[1] < -0.985:
                    dc = (c[0] - a[0]) * nr[0] + (c[1] - a[1]) * nr[1]; dd = (d[0] - a[0]) * nr[0] + (d[1] - a[1]) * nr[1]
                    if dc > 2 and dd > 2:
                        pc = (c[0] - a[0]) * u[0] + (c[1] - a[1]) * u[1]; pd = (d[0] - a[0]) * u[0] + (d[1] - a[1]) * u[1]
                        lo, hi = max(0.0, min(pc, pd)), min(L, max(pc, pd))
                        if hi - lo >= 10:
                            mm = (lo + hi) / 2; o = (a[0] + u[0] * mm, a[1] + u[1] * mm); dist = (dc + dd) / 2
                            if all(p.contains((o[0] + nr[0] * dist * f, o[1] + nr[1] * dist * f)) for f in (0.15, 0.5, 0.85)):
                                if best is None or dist < best: best = dist
            q = s[-1]
    return best


# ---------- lùi viền một hình nét ----------
def thin_leaf(p, W, U=None):
    """p: pathops.Path của MỘT hình cơ bản (mực). U: khối mực chung của cả chữ (mọi hình +).
    Cạnh lộ ra ngoài U: độ dày đo trên U (nét có thể ghép từ nhiều hình). Cạnh chìm trong U: đo trên chính hình."""
    cs = path_contours(p)
    if not cs: return p
    A, B = _flat(cs)
    if U is not None:
        ucs = path_contours(U); UA, UB = _flat(ucs)
    out = []
    for st, segs in cs:
        n = len(segs); P = [st] + [s[-1] for s in segs[:-1]]
        # pháp tuyến vào trong: thử hai phía
        info = []
        for i, s in enumerate(segs):
            m = _bz(P[i], s, 0.5); tg = _tan(P[i], s, 0.5)
            nr = (tg[1], -tg[0])
            probe = (m[0] + nr[0] * 0.8, m[1] + nr[1] * 0.8)
            if not p.contains(probe): nr = (-nr[0], -nr[1])
            exposed = U is not None and not U.contains((m[0] - nr[0] * 1.0, m[1] - nr[1] * 1.0))
            src, sA, sB, scs = (U, UA, UB, ucs) if exposed else (p, A, B, cs)
            h = _ray(m, nr, sA, sB)
            t = h[0] if h else 1e9
            if s[0] == 'L':
                tp = _partner(src, scs, P[i], s[1], nr)
                if tp is not None and tp < t - 1: t = tp; h = None
            far_fixed = bool(h) and abs(h[2][1]) < 0.02 * max(abs(h[2][0]), 1e-9) and on_zone(h[1][1])
            horiz = s[0] == 'L' and abs(s[1][1] - P[i][1]) < 0.3
            fixed = horiz and on_zone(P[i][1])
            info.append((t, nr, far_fixed, fixed))
        dseg = []
        for i, (t, nr, ff, fx) in enumerate(info):
            if fx or t > T_END: dseg.append(0.0); continue
            dd = t - W.F(t)
            dseg.append(dd if ff else dd / 2)
        # đỉnh mới
        TI = [None] * n; TO = [None] * n
        for i, s in enumerate(segs):
            TO[i] = _tan(P[i], s, 0.0); TI[i] = _tan(P[i], s, 1.0)
        newP = []
        for k in range(n):
            v = segs[k][-1]; k2 = (k + 1) % n
            u, w = TI[k], TO[k2]; n1, n2 = info[k][1], info[k2][1]
            d1, d2 = dseg[k], dseg[k2]
            # pháp tuyến ở đầu / cuối đoạn (cong: theo tiếp tuyến tại đó, cùng phía với pháp tuyến giữa đoạn)
            e1 = (u[1], -u[0]); e1 = e1 if e1[0] * n1[0] + e1[1] * n1[1] >= 0 else (-e1[0], -e1[1])
            e2 = (w[1], -w[0]); e2 = e2 if e2[0] * n2[0] + e2[1] * n2[1] >= 0 else (-e2[0], -e2[1])
            cr = u[0] * w[1] - u[1] * w[0]; dt = u[0] * w[0] + u[1] * w[1]
            if abs(cr) < 0.05 and dt > 0:                 # nối trơn
                dd = d1 if segs[k][0] == 'L' and segs[k2][0] != 'L' else d2 if segs[k2][0] == 'L' and segs[k][0] != 'L' else (d1 + d2) / 2
                nn = _unit((e1[0] + e2[0], e1[1] + e2[1])) or e1
                q = (v[0] + nn[0] * dd, v[1] + nn[1] * dd)
            else:
                q = _inter((v[0] + e1[0] * d1, v[1] + e1[1] * d1), u, (v[0] + e2[0] * d2, v[1] + e2[1] * d2), w) or v
                lim = 4 * max(d1, d2) + 0.5
                if math.dist(q, v) > lim:
                    r = lim / math.dist(q, v); q = (v[0] + (q[0] - v[0]) * r, v[1] + (q[1] - v[1]) * r)
            newP.append(q)
        segs2 = []
        for i, s in enumerate(segs):
            a0, a1 = P[i], s[-1]; b0, b1 = newP[i - 1], newP[i]
            if s[0] == 'L': segs2.append(('L', b1)); continue
            dx0, dy0 = a1[0] - a0[0], a1[1] - a0[1]; dx1, dy1 = b1[0] - b0[0], b1[1] - b0[1]
            sx = dx1 / dx0 if abs(dx0) > 0.5 else 1.0; sy = dy1 / dy0 if abs(dy0) > 0.5 else 1.0
            sx = min(max(sx, 0.2), 3.0); sy = min(max(sy, 0.2), 3.0)
            segs2.append(('C', (b0[0] + (s[1][0] - a0[0]) * sx, b0[1] + (s[1][1] - a0[1]) * sy),
                          (b1[0] + (s[2][0] - a1[0]) * sx, b1[1] + (s[2][1] - a1[1]) * sy), b1))
        out.append((newP[-1], segs2))
    return contours_path(out)


# ---------- vòng: elip loại trừ viên thuốc ----------
def _box(p): return p.bounds


def _fit(p, box, newbox):
    """co giãn affine hình p từ box sang newbox"""
    x0, y0, x1, y1 = box; X0, Y0, X1, Y1 = newbox
    sx = (X1 - X0) / (x1 - x0) if x1 > x0 else 1; sy = (Y1 - Y0) / (y1 - y0) if y1 > y0 else 1
    q = pathops.Path(); pen = q.getPen()
    f = lambda pt: (X0 + (pt[0] - x0) * sx, Y0 + (pt[1] - y0) * sy)
    for c in p.contours:
        for op, pts in c.segments:
            if op == 'moveTo': pen.moveTo(f(pts[0]))
            elif op == 'lineTo': pen.lineTo(f(pts[0]))
            elif op == 'curveTo': pen.curveTo(*map(f, pts))
            elif op == 'qCurveTo': pen.qCurveTo(*map(f, pts))
            elif op == 'closePath': pen.closePath()
    return q


def ring(outer_node, inner_node, W):
    """trả (elip mới, viên thuốc mới)"""
    o = T.eval_node(outer_node); i = T.eval_node(inner_node)
    ox0, oy0, ox1, oy1 = o.bounds; ix0, iy0, ix1, iy1 = i.bounds
    tl, tr, tt, tb = ix0 - ox0, ox1 - ix1, iy0 - oy0, oy1 - iy1
    dl, dr, dt_, db = (tl - W.F(tl)) / 2, (tr - W.F(tr)) / 2, (tt - W.F(tt)) / 2, (tb - W.F(tb)) / 2
    top_fix, bot_fix = on_zone(oy0), on_zone(oy1)
    O = (ox0 + dl, oy0 + (0 if top_fix else dt_), ox1 - dr, oy1 - (0 if bot_fix else db))
    I = (ix0 - dl, iy0 - (2 * dt_ if top_fix else dt_), ix1 + dr, iy1 + (2 * db if bot_fix else db))
    # viên thuốc dựng lại (bán kính đầy) — không co giãn để đầu tròn vẫn tròn
    n = inner_node
    if n['ty'] == 'RECTANGLE':
        cr = n.get('cr') or (0, 0, 0, 0)
        ip = T.to_path([T.rect_contour(I[0], I[1], I[2], I[3], cr)])
    else:
        ip = _fit(i, (ix0, iy0, ix1, iy1), I)
    return _fit(o, (ox0, oy0, ox1, oy1), O), ip


def ink_union(top):
    """mọi hình + của chữ, hợp lại (trước nhát cắt)"""
    acc = []
    def walk(n, sign):
        if n['ty'] in ('BOOLEAN_OPERATION', 'GROUP', 'FRAME') and 'c' in n:
            for i, k in enumerate(n['c']):
                sg = -sign if n.get('op') in ('SUBTRACT', 'EXCLUDE') and i > 0 else sign
                walk(k, sg)
            return
        if sign > 0: acc.append(T.eval_node(n))
    walk(top, 1)
    return T.combine(acc, 'UNION')


def make_P(W, top=None):
    """hàm đổi lá cho tree.eval_node (top: nút chữ — để đo nét trên khối mực chung)"""
    U = ink_union(top) if top is not None else None
    def P(n, ctx):
        par = ctx.get('parent')
        if par is not None and par.get('op') == 'EXCLUDE' and len(par['c']) == 2 and 'Ellipse' in par['c'][0]['nm']:
            o, i = ring(par['c'][0], par['c'][1], W)
            return o if ctx['index'] == 0 else i
        if ctx['sign'] < 0: return None                       # nhát cắt: giữ nguyên
        p = None
        for w, cs in T.leaf_local(n):
            q = T.to_path(cs, w, n['t']); p = q if p is None else pathops.op(p, q, pathops.PathOp.UNION)
        return thin_leaf(p, W, U)
    return P
