"""TUDO — R21 cho toàn bộ bảng chữ: dựng lại một chữ ở weight bất kỳ từ CÂY DỰNG HÌNH Figma (Bold).

1. Bản đồ nét của chữ (R21e): từ các hình mực của chính chữ đó lấy các VÙNG NÉT
     x: thân (chữ nhật đứng rộng ≤ 64), hai cạnh vòng (elip − viên thuốc)
     y: thanh (chữ nhật nằm cao ≤ 64), nóc / đáy vòng
   f(x), g(y) tuyến tính từng khúc: trong vùng nét dày t → co về F(t) quanh ĐƯỜNG TÂM (vùng chạm đường kẻ thì
   co về phía đường kẻ — cạnh trên đường kẻ đứng yên); lòng giữa hai vùng giãn ra cho vừa; phần thò ra ngoài vùng
   ngoài cùng (tay T, đuôi) giữ chiều dài; đường kẻ (chân, x-height, cap, overshoot, descender) đứng yên.
2. Mỗi hình cơ bản dựng lại theo loại (R21f):
     chữ nhật (thân, thanh, nhát cắt, viên thuốc lòng) → bốn cạnh qua f / g, giữ bán kính (viên thuốc vẫn tròn đầy)
     elip vòng → hộp qua f / g, khớp affine
     hình bình hành (nét chéo) → trung điểm hai đầu qua f / g, bề ngang × F(t⊥)/t⊥
     đa giác khác (mảnh khấc, ...) → từng đỉnh qua f / g
     hình gộp phẳng (B D E F M S 2 5 k s ...) → mỗi cạnh lùi (t − F(t))/2 vào trong (weightgeo.thin_leaf)
3. Tính lại phép boolean của cây.
"""
import math
import pathops
import tree as T
import weightgeo as WG
import construct as C

ZL = WG.ZONES


class Wt:
    """bảng nét của một weight, dạng weightgeo cần (F theo px)"""
    def __init__(self, wght): self.P = C.P(wght); self.F = self.P.F


# ---------- phân loại hình ----------
def _pts(p):
    """các đỉnh của một contour đa giác duy nhất (None nếu có đường cong / nhiều contour)"""
    cs = WG.path_contours(p)
    if len(cs) != 1: return None
    st, segs = cs[0]
    if any(s[0] != 'L' for s in segs): return None
    pts = [st] + [s[1] for s in segs]
    out = []
    for q in pts:
        if not out or math.dist(out[-1], q) > 0.05: out.append(q)
    if len(out) > 1 and math.dist(out[0], out[-1]) < 0.05: out.pop()
    # bỏ đỉnh thẳng hàng
    k = 0
    while k < len(out) and len(out) > 3:
        a, b, c = out[k - 1], out[k], out[(k + 1) % len(out)]
        if abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) < 0.05 * math.dist(a, c): out.pop(k)
        else: k += 1
    return out


def _axis_rect(pts):
    if not pts or len(pts) != 4: return False
    return all(abs(pts[i][0] - pts[i - 1][0]) < 0.05 or abs(pts[i][1] - pts[i - 1][1]) < 0.05 for i in range(4))


def _parallelogram(pts):
    """→ ('h' | 'v', đầu 1, đầu 2): hình bình hành có một cặp cạnh song song trục (hai đầu nét)"""
    if not pts or len(pts) != 4 or _axis_rect(pts): return None
    e = [(pts[i], pts[(i + 1) % 4]) for i in range(4)]
    for i in (0, 1):
        a, b = e[i], e[i + 2]
        for ax in ('h', 'v'):
            j = 1 if ax == 'h' else 0
            if abs(a[0][j] - a[1][j]) < 0.05 and abs(b[0][j] - b[1][j]) < 0.05:
                la, lb = math.dist(*a), math.dist(*b)
                if abs(la - lb) < 0.5: return (ax, a, b)
    return None


def leaves(top):
    """[(node, sign, ctx_parent, index)] theo thứ tự cây"""
    out = []
    def walk(n, sign, par, idx):
        if n['ty'] in ('BOOLEAN_OPERATION', 'GROUP', 'FRAME') and 'c' in n:
            for i, k in enumerate(n['c']):
                sg = -sign if n.get('op') in ('SUBTRACT', 'EXCLUDE') and i > 0 else sign
                walk(k, sg, n, i)
            return
        out.append((n, sign, par, idx))
    walk(top, 1, None, 0)
    return out


def _is_ring(par):
    return par is not None and par.get('op') == 'EXCLUDE' and len(par['c']) == 2 and 'Ellipse' in par['c'][0]['nm']


def leaf_path(n):
    p = None
    for w, cs in T.leaf_local(n):
        q = T.to_path(cs, w, n['t']); p = q if p is None else pathops.op(p, q, pathops.PathOp.UNION)
    return p


def classify(n, sign, par, idx):
    p = leaf_path(n)
    if _is_ring(par): return ('ring_o' if idx == 0 else 'ring_i'), p
    if 'Ellipse' in n['nm']: return 'ellipse', p
    pts = _pts(p)
    if n['ty'] == 'RECTANGLE':
        t = n['t']; aligned = abs(t[0][1]) < 1e-6 or abs(t[0][0]) < 1e-6
        if aligned: return 'rect', p
    if _axis_rect(pts): return 'rect', p
    if _parallelogram(pts): return 'para', p
    if pts and len(pts) <= 6:                            # mảnh khấc: gần như toàn cạnh song song trục
        ob = sum(1 for i in range(len(pts)) if abs(pts[i][0] - pts[i - 1][0]) > 0.05 and abs(pts[i][1] - pts[i - 1][1]) > 0.05)
        if ob <= 1: return 'poly', p
    return 'flat', p


# ---------- vùng nét ----------
def zones(items):
    """R21e: thân (rộng 40–64, cao ≥ 0.9 rộng), thanh (cao 30–64, dài ≥ 0.6 cao), mảnh khấc như thân;
    vòng: elip mực nhỏ nhất chứa viên thuốc lòng → bốn cạnh vòng"""
    xs, ys, xr, yr = [], [], [], []
    ells = [p.bounds for kind, p, n, sign, par, idx in items if sign > 0 and kind in ('ring_o', 'ellipse')]
    for kind, p, n, sign, par, idx in items:
        x0, y0, x1, y1 = p.bounds; w, h = x1 - x0, y1 - y0
        if sign > 0 and kind in ('rect', 'poly'):
            if 40 <= w <= 64 and h >= 0.9 * w: xs.append([x0, x1])
            if 30 <= h <= 64 and w >= 0.6 * h: ys.append([y0, y1])
        elif sign < 0 and kind in ('rect', 'ring_i') and any((n.get('cr') or [0])):
            box = [o for o in ells if o[0] - 0.5 <= x0 and x1 <= o[2] + 0.5 and o[1] - 0.5 <= y0 and y1 <= o[3] + 0.5]
            if not box: continue
            o = min(box, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
            xr += [[o[0], x0], [x1, o[2]]]; yr += [[o[1], y0], [y1, o[3]]]
    return _merge2(_merge(xs), xr), _merge2(_merge(ys), yr)


def _merge2(prim, ring):
    """thêm vùng cạnh vòng: chồng lên thân mà hợp lại vẫn ≤ 64 thì gộp, chồng mà to hơn (phần vòng đã bị cắt) thì bỏ"""
    out = [list(z) for z in prim]
    for a, b in ring:
        if b - a <= 1: continue
        hit = [z for z in out if a < z[1] - 0.5 and b > z[0] + 0.5]
        if not hit: out.append([a, b]); continue
        lo, hi = min([a] + [z[0] for z in hit]), max([b] + [z[1] for z in hit])
        if hi - lo <= 64:
            out = [z for z in out if z not in hit] + [[lo, hi]]
    return _merge(out)


def _merge(zs):
    zs = sorted(z for z in zs if z[1] - z[0] > 1)
    out = []
    for a, b in zs:
        if out and a < out[-1][1] - 0.5:
            out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out


def _on_zone(y): return any(abs(y - z) <= 1.2 for z in ZL)


def make_map(zs, F, anchor=False, lo=None, hi=None):
    """knots (cũ → mới) của hàm tuyến tính từng khúc"""
    kn = []
    for a, b in zs:
        t = b - a; s = F(t) / t if t > 0 else 1
        if anchor and _on_zone(a) and not _on_zone(b): na, nb = a, a + t * s
        elif anchor and _on_zone(b) and not _on_zone(a): na, nb = b - t * s, b
        elif anchor and _on_zone(a) and _on_zone(b): na, nb = a, b
        else: c = (a + b) / 2; na, nb = c - t / 2 * s, c + t / 2 * s
        kn += [(a, na), (b, nb)]
    if anchor:                                            # đường kẻ không nằm trong vùng nét: đứng yên
        for z in ZL:
            if lo is not None and not (lo - 2 <= z <= hi + 2): continue
            if not any(a - 0.01 < z < b + 0.01 for a, b in zs): kn.append((z, z))
    kn.sort()
    ded = []
    for k in kn:
        if ded and abs(k[0] - ded[-1][0]) < 1e-6: continue
        ded.append(k)
    return ded


def apply(kn, v):
    if not kn: return v
    if v <= kn[0][0]: return kn[0][1] + (v - kn[0][0])
    if v >= kn[-1][0]: return kn[-1][1] + (v - kn[-1][0])
    for (a, na), (b, nb) in zip(kn, kn[1:]):
        if a <= v <= b:
            return na + (v - a) * (nb - na) / (b - a) if b > a else na
    return v


# ---------- dựng lại từng hình ----------
def _xform_path(p, fx):
    q = pathops.Path(); pen = q.getPen()
    for c in p.contours:
        for op, pts in c.segments:
            pts = [fx(pt) for pt in pts]
            if op == 'moveTo': pen.moveTo(pts[0])
            elif op == 'lineTo': pen.lineTo(pts[0])
            elif op == 'curveTo': pen.curveTo(*pts)
            elif op == 'qCurveTo': pen.qCurveTo(*pts)
            elif op == 'closePath': pen.closePath()
    return q


def _fit(p, nb):
    x0, y0, x1, y1 = p.bounds; X0, Y0, X1, Y1 = nb
    sx = (X1 - X0) / (x1 - x0) if x1 > x0 else 1; sy = (Y1 - Y0) / (y1 - y0) if y1 > y0 else 1
    return _xform_path(p, lambda q: (X0 + (q[0] - x0) * sx, Y0 + (q[1] - y0) * sy))


def rebuild(kind, p, n, fx, fy, W):
    mp = lambda q: (apply(fx, q[0]), apply(fy, q[1]))
    if kind in ('rect', 'ring_i'):
        x0, y0, x1, y1 = p.bounds
        X0, X1, Y0, Y1 = apply(fx, x0), apply(fx, x1), apply(fy, y0), apply(fy, y1)
        cr = n.get('cr') or (0, 0, 0, 0)
        if n['ty'] == 'RECTANGLE' and any(cr):
            t = n['t']
            if abs(t[0][1]) > 1e-6:                       # xoay 90°: bán kính theo thứ tự cục bộ — gần đúng
                cr = (cr[0], cr[1], cr[2], cr[3])
            if abs(t[0][0] + 1) < 1e-6: cr = (cr[1], cr[0], cr[3], cr[2])
            return T.to_path([T.rect_contour(X0, Y0, X1, Y1, cr)])
        return _fit(p, (X0, Y0, X1, Y1))
    if kind in ('ring_o', 'ellipse'):
        x0, y0, x1, y1 = p.bounds
        return _fit(p, (apply(fx, x0), apply(fy, y0), apply(fx, x1), apply(fy, y1)))
    if kind == 'para':
        ax, e1, e2 = _parallelogram(_pts(p))
        m1 = ((e1[0][0] + e1[1][0]) / 2, (e1[0][1] + e1[1][1]) / 2); m2 = ((e2[0][0] + e2[1][0]) / 2, (e2[0][1] + e2[1][1]) / 2)
        L = math.dist(*e1)                                # bề ngang (đầu nằm) / bề cao (đầu đứng)
        ang = math.atan2(abs(m2[0] - m1[0]), abs(m2[1] - m1[1])) if ax == 'h' else math.atan2(abs(m2[1] - m1[1]), abs(m2[0] - m1[0]))
        tp = L * math.cos(ang)                            # độ dày vuông góc
        nL = L * W.F(tp) / tp if tp > 0 else L
        M1, M2 = mp(m1), mp(m2)
        if ax == 'h':
            q = [(M1[0] - nL / 2, M1[1]), (M1[0] + nL / 2, M1[1]), (M2[0] + nL / 2, M2[1]), (M2[0] - nL / 2, M2[1])]
        else:
            q = [(M1[0], M1[1] - nL / 2), (M1[0], M1[1] + nL / 2), (M2[0], M2[1] + nL / 2), (M2[0], M2[1] - nL / 2)]
        return T.to_path([C.poly(*q)])
    if kind == 'poly':
        return T.to_path([C.poly(*[mp(q) for q in _pts(p)])])
    # flat: lùi cạnh theo độ dày đo trên chính hình, rồi dời theo bản đồ nét tại tâm hình
    q = WG.thin_leaf(p, W)
    x0, y0, x1, y1 = p.bounds; cx = (x0 + x1) / 2
    dx = apply(fx, cx) - cx
    return _xform_path(q, lambda pt: (pt[0] + dx, pt[1])) if abs(dx) > 1e-6 else q


def glyph(top, wght):
    W = Wt(wght)
    items = []
    for n, sign, par, idx in leaves(top):
        kind, p = classify(n, sign, par, idx)
        items.append((kind, p, n, sign, par, idx))
    xz, yz = zones(items)
    b = T.eval_node(top).bounds
    fx = make_map(xz, W.F)
    fy = make_map(yz, W.F, anchor=True, lo=b[1], hi=b[3])
    new = {id(n): rebuild(kind, p, n, fx, fy, W) for kind, p, n, sign, par, idx in items}
    return T.eval_node(top, lambda n, ctx: new.get(id(n)))
