"""TUDO — cây dựng hình Figma (frame 2516:10349): mỗi chữ là phép hợp / trừ / loại trừ của hình cơ bản
(chữ nhật = thân / thanh, hình bình hành = chéo, elip − viên thuốc = vòng, khối trừ = nhát cắt).

    eval_node(node, P) → pathops.Path (toạ độ frame Figma, px, y hướng xuống)

P = None: dựng đúng như bản vẽ (Bold). P = Weight(...): mỗi hình cơ bản đổi theo bảng nét (R20).
"""
import json, math, os, re
import pathops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TREE = os.path.join(ROOT, 'source', 'figma_tree_2516-10349.json')
KAPPA = 0.5522847498


def load(path=TREE):
    return json.load(open(path))['nodes']


# ---------- hình cơ bản → contour (toạ độ cục bộ) ----------
def parse(d):
    toks = re.findall(r'[MLCQZ]|-?\d+(?:\.\d+)?(?:e-?\d+)?', d)
    cs, cur, i = [], None, 0
    while i < len(toks):
        t = toks[i]
        if t == 'M':
            if cur: cs.append(cur)
            cur = [('M', (float(toks[i + 1]), float(toks[i + 2])))]; i += 3
        elif t == 'L': cur.append(('L', (float(toks[i + 1]), float(toks[i + 2])))); i += 3
        elif t == 'Q': cur.append(('Q', (float(toks[i + 1]), float(toks[i + 2])), (float(toks[i + 3]), float(toks[i + 4])))); i += 5
        elif t == 'C': cur.append(('C',) + tuple((float(toks[i + 1 + 2 * k]), float(toks[i + 2 + 2 * k])) for k in range(3))); i += 7
        elif t == 'Z': cs.append(cur); cur = None; i += 1
        else: raise ValueError(t)
    if cur: cs.append(cur)
    return cs


def rect_contour(x0, y0, x1, y1, r=(0, 0, 0, 0)):
    """chữ nhật bo góc kiểu Figma: bán kính tự co khi tổng hai góc vượt cạnh"""
    w, h = x1 - x0, y1 - y0
    tl, tr, br, bl = r
    s = 1.0
    for a, b, L in ((tl, tr, w), (bl, br, w), (tl, bl, h), (tr, br, h)):
        if a + b > L > 0: s = min(s, L / (a + b))
    tl, tr, br, bl = tl * s, tr * s, br * s, bl * s
    k = KAPPA
    c = [('M', (x0 + tl, y0)), ('L', (x1 - tr, y0))]
    if tr: c.append(('C', (x1 - tr + tr * k, y0), (x1, y0 + tr - tr * k), (x1, y0 + tr)))
    c.append(('L', (x1, y1 - br)))
    if br: c.append(('C', (x1, y1 - br + br * k), (x1 - br + br * k, y1), (x1 - br, y1)))
    c.append(('L', (x0 + bl, y1)))
    if bl: c.append(('C', (x0 + bl - bl * k, y1), (x0, y1 - bl + bl * k), (x0, y1 - bl)))
    c.append(('L', (x0, y0 + tl)))
    if tl: c.append(('C', (x0, y0 + tl - tl * k), (x0 + tl - tl * k, y0), (x0 + tl, y0)))
    return c


def xf(t, p):
    (a, c, e), (b, d, f) = t
    return (a * p[0] + c * p[1] + e, b * p[0] + d * p[1] + f)


def to_path(contours, wind='NONZERO', t=None):
    p = pathops.Path(); p.fillType = pathops.FillType.EVEN_ODD if wind == 'EVENODD' else pathops.FillType.WINDING
    pen = p.getPen()
    T = (lambda q: xf(t, q)) if t else (lambda q: q)
    for c in contours:
        for s in c:
            if s[0] == 'M': pen.moveTo(T(s[1]))
            elif s[0] == 'L': pen.lineTo(T(s[1]))
            elif s[0] == 'Q': pen.qCurveTo(T(s[1]), T(s[2]))
            else: pen.curveTo(*(T(q) for q in s[1:]))
        pen.closePath()
    return pathops.simplify(p, fix_winding=True)


def leaf_local(n):
    """[(winding, contours)] của hình cơ bản, toạ độ cục bộ"""
    if n['ty'] == 'RECTANGLE':
        return [('NONZERO', [rect_contour(0, 0, n['w'], n['h'], n.get('cr') or (0, 0, 0, 0))])]
    if n['ty'] == 'VECTOR':
        if n.get('vn'): return vn_contours(n['vn'], n['vp'][0][0] if n.get('vp') else 'NONZERO')
        return [(w, parse(d)) for w, d in n['vp']]
    raise ValueError(n['ty'])


# ---------- mạng vector có bo góc theo đỉnh (Figma vectorNetwork) ----------
def _bz(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3 * a + 3*u*u*t * b + 3*u*t*t * c + t**3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def _split(seg, t):
    """seg = (p0, p1, p2, p3) → hai nửa tại t"""
    p0, p1, p2, p3 = seg
    L = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    a, b, c = L(p0, p1), L(p1, p2), L(p2, p3); d, e = L(a, b), L(b, c); f = L(d, e)
    return (p0, a, d, f), (f, e, c, p3)


def _seglen(seg):
    pts = [_bz(*seg, i / 16) for i in range(17)]
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(16))


def _t_at(seg, d, from_end=False):
    """tham số t cách đầu (hoặc cuối) đoạn một khoảng d theo chiều dài cung"""
    n = 64; acc = 0.0; prev = _bz(*seg, 1.0 if from_end else 0.0)
    for i in range(1, n + 1):
        t = 1 - i / n if from_end else i / n
        q = _bz(*seg, t); acc += math.dist(prev, q); prev = q
        if acc >= d: return t
    return 0.0 if from_end else 1.0


def _unit(v):
    L = math.hypot(*v); return (v[0] / L, v[1] / L) if L > 1e-9 else (0.0, 0.0)


def vn_contours(vn, wind):
    V = [(x, y) for x, y, r in vn['v']]; R = [r for x, y, r in vn['v']]
    segs = []
    for a, b, tsx, tsy, tex, tey in vn['s']:
        p0, p3 = V[a], V[b]
        segs.append((a, b, (p0, (p0[0] + tsx, p0[1] + tsy), (p3[0] + tex, p3[1] + tey), p3)))
    loops = []
    if vn.get('rg'):
        for w, ls in vn['rg']:
            wind = w; loops += ls
    else:
        loops = [list(range(len(segs)))]
    out = []
    for loop in loops:
        # định hướng từng đoạn theo vòng
        chain = []
        for k, si in enumerate(loop):
            a, b, sg = segs[si]
            nxt = segs[loop[(k + 1) % len(loop)]]
            if k == 0:
                if b not in (nxt[0], nxt[1]): a, b, sg = b, a, sg[::-1]
            else:
                if a != chain[-1][1]: a, b, sg = b, a, sg[::-1]
            chain.append((a, b, sg))
        n = len(chain)
        # độ dài cắt ở mỗi đỉnh (đỉnh = điểm cuối của đoạn k)
        cut = []
        for k in range(n):
            v = chain[k][1]; r = R[v]
            if r <= 0: cut.append(0.0); continue
            A = chain[k][2]; B = chain[(k + 1) % n][2]
            uin = _unit((A[3][0] - A[2][0], A[3][1] - A[2][1])) if A[2] != A[3] else _unit((A[3][0] - A[0][0], A[3][1] - A[0][1]))
            uout = _unit((B[1][0] - B[0][0], B[1][1] - B[0][1])) if B[1] != B[0] else _unit((B[3][0] - B[0][0], B[3][1] - B[0][1]))
            cosang = max(-1.0, min(1.0, uin[0] * uout[0] + uin[1] * uout[1]))
            phi = math.acos(cosang)                   # góc quay
            if phi < 1e-3: cut.append(0.0); continue
            cut.append(r * math.tan(phi / 2))
        lens = [_seglen(c[2]) for c in chain]
        for k in range(n):                            # không vượt nửa đoạn khi hai đầu cùng bo, cả đoạn khi một đầu
            for j in (k, (k + 1) % n):
                L = lens[(k + 1) % n] if j == k else lens[(k + 1) % n]
        cl = list(cut)
        for k in range(n):
            # đoạn k nằm giữa đỉnh k-1 (đầu) và đỉnh k (cuối)
            L = lens[k]; a_, b_ = cl[k - 1], cl[k]
            if a_ + b_ > L:
                s_ = L / (a_ + b_); cut[k - 1] = min(cut[k - 1], a_ * s_); cut[k] = min(cut[k], b_ * s_)
        # cắt đoạn
        trimmed = []
        for k in range(n):
            sg = chain[k][2]; L = lens[k]
            t0 = _t_at(sg, cut[k - 1]) if cut[k - 1] > 0 else 0.0
            t1 = _t_at(sg, cut[k], from_end=True) if cut[k] > 0 else 1.0
            if t1 < 1.0: sg = _split(sg, t1)[0]
            if t0 > 0.0:
                tt = t0 / t1 if t1 > 0 else 0.0
                sg = _split(sg, min(tt, 1.0))[1]
            trimmed.append(sg)
        c = [('M', trimmed[0][0])]
        for k in range(n):
            sg = trimmed[k]
            if math.dist(sg[0], sg[3]) < 0.05 and math.dist(sg[0], sg[1]) < 0.05: pass
            elif sg[1] == sg[0] and sg[2] == sg[3]: c.append(('L', sg[3]))
            else: c.append(('C', sg[1], sg[2], sg[3]))
            if cut[k] > 0:
                A, B = sg, trimmed[(k + 1) % n]
                p1, p2 = A[3], B[0]
                def tin(S_):
                    for q in (S_[2], S_[1], S_[0]):
                        if math.dist(q, S_[3]) > 0.3: return _unit((S_[3][0] - q[0], S_[3][1] - q[1]))
                def tout(S_):
                    for q in (S_[1], S_[2], S_[3]):
                        if math.dist(q, S_[0]) > 0.3: return _unit((q[0] - S_[0][0], q[1] - S_[0][1]))
                u1 = tin(A) or tin(chain[k][2]); u2 = tout(B) or tout(chain[(k + 1) % n][2])
                phi = math.acos(max(-1.0, min(1.0, u1[0] * u2[0] + u1[1] * u2[1])))
                d = cut[k]; r_ = d / math.tan(phi / 2) if phi > 1e-3 else 0
                h = 4 / 3 * math.tan(phi / 4) * r_
                c.append(('C', (p1[0] + u1[0] * h, p1[1] + u1[1] * h), (p2[0] - u2[0] * h, p2[1] - u2[1] * h), p2))
        out.append(c)
    return [(wind, out)]


# ---------- phép dựng ----------
def _op(a, b, op):
    return pathops.op(a, b, op, fix_winding=True)


def combine(paths, op):
    paths = [p for p in paths if p is not None]
    if not paths: return pathops.Path()
    acc = paths[0]
    for q in paths[1:]:
        if op == 'UNION': acc = _op(acc, q, pathops.PathOp.UNION)
        elif op == 'SUBTRACT': acc = _op(acc, q, pathops.PathOp.DIFFERENCE)
        elif op == 'INTERSECT': acc = _op(acc, q, pathops.PathOp.INTERSECTION)
        elif op == 'EXCLUDE': acc = _op(acc, q, pathops.PathOp.XOR)
        else: raise ValueError(op)
    return acc


def eval_node(n, P=None, ctx=None):
    """P: hàm đổi hình cơ bản (weight) hoặc None. ctx: thông tin cho P (cực của hình, cha…)"""
    ctx = ctx or {'sign': 1}
    if 'c' in n and n['ty'] in ('BOOLEAN_OPERATION', 'GROUP', 'FRAME'):
        op = n.get('op', 'UNION')
        kids = []
        for i, k in enumerate(n['c']):
            sign = ctx['sign']
            if op == 'SUBTRACT' and i > 0: sign = -sign
            if op == 'EXCLUDE' and i > 0: sign = -sign            # loại trừ: hình sau đục lòng hình đầu
            kids.append(eval_node(k, P, dict(ctx, sign=sign, parent=n, index=i)))
        return combine(kids, op)
    if P is not None:
        r = P(n, ctx)
        if r is not None: return r
    out = pathops.Path()
    for w, cs in leaf_local(n):
        out = _op(out, to_path(cs, w, n['t']), pathops.PathOp.UNION) if list(out.contours) else to_path(cs, w, n['t'])
    return out


def bounds(p):
    try: return p.bounds
    except Exception: return None
