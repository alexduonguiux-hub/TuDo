"""R22b — làm các master cùng cấu trúc điểm để nội suy (variable font).

Mỗi glyph ở mỗi weight được dựng độc lập (R21), nên số đoạn có thể lệch (một đoạn ngắn sinh / mất ở chỗ
boolean, điểm đầu contour khác). Cách khớp: lấy master Bold làm chuẩn; với từng master khác
  1. ghép contour theo tâm (toạ độ chuẩn hoá theo hộp chữ) và cùng chiều;
  2. chọn điểm đầu + căn hàng đoạn bằng quy hoạch động (như edit distance): hai bên cùng tiến = hai đoạn
     tương ứng; một bên đứng = chèn ĐOẠN DÀI 0 tại điểm hiện tại (hình không đổi);
  3. cột nào có bên là cong thì đổi các đoạn thẳng cùng cột thành cong (điểm điều khiển ở 1/3, 2/3).
Contour: (start, [('L', p) | ('C', c1, c2, p)]), đoạn cuối về lại start.
"""
import math


def contours(path):
    out = []
    for c in path.contours:
        st, segs = None, []
        for op, pts in c.segments:
            if op == 'moveTo': st = tuple(pts[0])
            elif op == 'lineTo': segs.append(('L', tuple(pts[0])))
            elif op == 'curveTo': segs.append(('C', tuple(pts[0]), tuple(pts[1]), tuple(pts[2])))
            elif op == 'qCurveTo':
                p0 = segs[-1][-1] if segs else st
                q = [tuple(x) for x in pts]
                # chuỗi bậc hai (điểm ngầm ở giữa) → bậc ba
                ctrl, end = q[:-1], q[-1]
                pts2 = []
                for i, cp in enumerate(ctrl):
                    e = end if i == len(ctrl) - 1 else ((cp[0] + ctrl[i + 1][0]) / 2, (cp[1] + ctrl[i + 1][1]) / 2)
                    pts2.append((cp, e))
                for cp, e in pts2:
                    segs.append(('C', (p0[0] + 2 / 3 * (cp[0] - p0[0]), p0[1] + 2 / 3 * (cp[1] - p0[1])),
                                 (e[0] + 2 / 3 * (cp[0] - e[0]), e[1] + 2 / 3 * (cp[1] - e[1])), e)); p0 = e
            elif op in ('closePath', 'endPath'):
                if st is None: continue
                if not segs or segs[-1][-1] != st: segs.append(('L', st))
                # bỏ đoạn thẳng dài 0
                clean = []; prev = st
                for s in segs:
                    if s[0] == 'L' and math.dist(prev, s[1]) < 1e-6: continue
                    clean.append(s); prev = s[-1]
                if clean and clean[-1][-1] != st: clean.append(('L', st))
                out.append((st, clean))
    return out


def area(c):
    st, segs = c; a = 0; p = st
    for s in segs:
        q = s[-1]; a += p[0] * q[1] - q[0] * p[1]; p = q
    return a / 2


def reverse(c):
    st, segs = c
    pts = [st] + [s[-1] for s in segs]
    out = []
    for i in range(len(segs) - 1, -1, -1):
        s = segs[i]; p0 = pts[i]
        out.append(('L', p0) if s[0] == 'L' else ('C', s[2], s[1], p0))
    return (pts[-1], out)


def rotate(c, r):
    """điểm đầu mới = điểm cuối của đoạn r−1"""
    st, segs = c
    if r == 0: return c
    pts = [st] + [s[-1] for s in segs]
    return (pts[r], segs[r:] + segs[:r])


def _norm(gb):
    x0, y0, x1, y1 = gb; sx = max(x1 - x0, 1); sy = max(y1 - y0, 1)
    return lambda p: ((p[0] - x0) / sx, (p[1] - y0) / sy)


def centroid(c):
    pts = [c[0]] + [s[-1] for s in c[1]]
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def align2(a, b, na, nb):
    """căn contour b theo a → danh sách bước ('both' | 'a' | 'b'), contour b đã xoay"""
    A = [na(s[-1]) for s in a[1]]; n = len(A)
    best = None
    m = len(b[1])
    cands = sorted(range(m), key=lambda r: math.dist(na(a[0]), nb(([b[0]] + [s[-1] for s in b[1]])[r])))[:6]
    for r in cands:
        bb = rotate(b, r); B = [nb(s[-1]) for s in bb[1]]
        sa, sb = na(a[0]), nb(bb[0])
        INF = float('inf'); PEN = 0.02
        Dm = [[INF] * (m + 1) for _ in range(n + 1)]; Bk = [[None] * (m + 1) for _ in range(n + 1)]
        Dm[0][0] = 0
        for i in range(n + 1):
            for j in range(m + 1):
                v = Dm[i][j]
                if v == INF: continue
                if i < n and j < m:
                    c = v + math.dist(A[i], B[j])
                    if c < Dm[i + 1][j + 1]: Dm[i + 1][j + 1] = c; Bk[i + 1][j + 1] = 'both'
                if i < n:
                    c = v + math.dist(A[i], B[j - 1] if j else sb) + PEN
                    if c < Dm[i + 1][j]: Dm[i + 1][j] = c; Bk[i + 1][j] = 'a'
                if j < m:
                    c = v + math.dist(A[i - 1] if i else sa, B[j]) + PEN
                    if c < Dm[i][j + 1]: Dm[i][j + 1] = c; Bk[i][j + 1] = 'b'
        cost = Dm[n][m] + math.dist(sa, sb) * 3
        if best is None or cost < best[0]:
            steps = []; i, j = n, m
            while i or j:
                s = Bk[i][j]; steps.append(s)
                if s == 'both': i -= 1; j -= 1
                elif s == 'a': i -= 1
                else: j -= 1
            best = (cost, steps[::-1], bb)
    return best[1], best[2]


def _line_to_curve(p0, s):
    p = s[1]
    return ('C', (p0[0] + (p[0] - p0[0]) / 3, p0[1] + (p[1] - p0[1]) / 3),
            (p0[0] + 2 * (p[0] - p0[0]) / 3, p0[1] + 2 * (p[1] - p0[1]) / 3), p)


def _split_seg(p0, sg, u):
    """tách đoạn (thẳng / cong bậc ba) tại tham số u (de Casteljau) → hai đoạn"""
    lerp = lambda a, b: (a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1]))
    if sg[0] == 'L':
        x = lerp(p0, sg[1]); return ('L', x), ('L', sg[1])
    c1, c2, p3 = sg[1:]
    a, b, c = lerp(p0, c1), lerp(c1, c2), lerp(c2, p3)
    d, e = lerp(a, b), lerp(b, c); x = lerp(d, e)
    return ('C', a, d, x), ('C', e, c, p3)


def _split_inserted(cols, keys):
    """IT8f: đoạn dài 0 được chèn (master k thiếu một điểm) → không để điểm chèn nằm ở góc mà tách đoạn kề (thẳng
    hoặc cong) đúng tỉ lệ như ở master có điểm thật. Để ở góc thì khi nội suy điểm trượt dọc cạnh, cạnh bị gãy
    (ч Rounded: điểm thừa giữa thân ghép vào góc chân → gờ ở mức nghiêng −5; Ŧ ț Ⅻ ẽ: góc bo)."""
    L = len(cols[keys[0]])
    end = lambda k, t: cols[k][t][-1]
    zero = lambda k, t: all(math.dist(end(k, t - 1), q) < 1e-9 for q in cols[k][t][1:])
    for k in keys:
        for t in range(1, L):
            if not zero(k, t): continue
            src = next((o for o in keys if o != k and not zero(o, t)), None)
            if src is None: continue
            for nb in (t + 1, t - 1):                      # đoạn kề ở sau, rồi ở trước
                if not 1 <= nb < L or zero(k, nb) or zero(src, nb): continue
                a, b = (t, t + 1) if nb == t + 1 else (t - 1, t)
                if b > L - 1 or a == L - 1: continue
                la = math.dist(end(src, a - 1), end(src, a)); lb = math.dist(end(src, b - 1), end(src, b))
                if la + lb < 1e-6: continue
                u = la / (la + lb)
                cols[k][a], cols[k][b] = _split_seg(end(k, a - 1), cols[k][nb], u)
                break


def simplify(c, tol=0.3):
    """IT8g: bỏ đoạn dài 0 và điểm thừa thẳng hàng (L–L) — mỗi weight có điểm thừa ở chỗ khác nhau (ч: 600 ở đáy,
    700 giữa thân) làm phép khớp ghép chéo, nội suy ra gờ"""
    st, segs = c
    pts = [st]; out = []
    for sg in segs:
        if all(math.dist(pts[-1], q) < 1e-6 for q in sg[1:]): continue
        out.append(sg); pts.append(sg[-1])
    changed = True
    while changed and len(out) > 2:
        changed = False
        for i in range(len(out) - 1):
            a, b = out[i], out[i + 1]
            if a[0] != 'L' or b[0] != 'L': continue
            p0 = out[i - 1][-1] if i else st; p1, p2 = a[1], b[1]
            d = math.dist(p0, p2)
            if d < 1e-6: continue
            cr = abs((p1[0] - p0[0]) * (p2[1] - p0[1]) - (p1[1] - p0[1]) * (p2[0] - p0[0])) / d
            dot = (p1[0] - p0[0]) * (p2[0] - p0[0]) + (p1[1] - p0[1]) * (p2[1] - p0[1])
            if cr < tol and 0 < dot < d * d:
                del out[i]; changed = True; break
    return (st, out)


def make_compatible(masters, ref):
    """masters: {key: [contour]} (cùng glyph) → {key: [contour]} cùng cấu trúc, hoặc None nếu số contour lệch"""
    masters = {k: [simplify(c) for c in cs] for k, cs in masters.items()}
    keys = list(masters)
    if len({len(v) for v in masters.values()}) != 1: return None
    gbs = {}
    for k, cs in masters.items():
        pts = [p for c in cs for p in [c[0]] + [s[-1] for s in c[1]]]
        gbs[k] = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)) if pts else (0, 0, 1, 1)
    N = {k: _norm(gbs[k]) for k in keys}
    R = masters[ref]
    out = {k: [] for k in keys}
    match = {}
    tot = {k: sum(abs(area(c)) for c in masters[k]) or 1 for k in keys}
    for k in keys:                                   # ghép contour một-một: cùng chiều, tâm gần, diện tích tương đối gần
        def cost(rc, c):
            sign = 0 if (area(rc) > 0) == (area(c) > 0) else 10
            return sign + math.dist(N[ref](centroid(rc)), N[k](centroid(c))) + abs(abs(area(rc)) / tot[ref] - abs(area(c)) / tot[k])
        pairs = sorted((cost(rc, c), i, j) for i, rc in enumerate(R) for j, c in enumerate(masters[k]))
        mi, used = {}, set()
        for _, i, j in pairs:
            if i in mi or j in used: continue
            mi[i] = j; used.add(j)
        match[k] = mi
    for ci, rc in enumerate(R):
        # ghép contour
        rows = {ref: rc}
        for k in keys:
            if k == ref: continue
            c = masters[k][match[k][ci]]
            if (area(c) > 0) != (area(rc) > 0): c = reverse(c)
            rows[k] = c
        # căn từng master theo chuẩn, mở rộng các hàng đã căn
        cols = {ref: [('S', rc[0])] + [s for s in rc[1]]}     # cột 0 = điểm đầu
        done = [ref]
        for k in keys:
            if k == ref: continue
            refc = (cols[ref][0][1], cols[ref][1:])
            steps, bb = align2(refc, rows[k], N[ref], N[k])
            new = {kk: [cols[kk][0]] for kk in done}; newk = [('S', bb[0])]
            i = j = 0
            for s in steps:
                if s in ('both', 'a'):
                    for kk in done: new[kk].append(cols[kk][1 + i])
                    i += 1
                else:
                    for kk in done: new[kk].append(('L', new[kk][-1][-1]))
                if s in ('both', 'b'):
                    newk.append(bb[1][j]); j += 1
                else:
                    newk.append(('L', newk[-1][-1]))
            new[k] = newk; cols = new; done.append(k)
        _split_inserted(cols, keys)
        # đồng bộ loại đoạn
        L = len(cols[ref])
        for t in range(1, L):
            if any(cols[k][t][0] == 'C' for k in keys):
                for k in keys:
                    if cols[k][t][0] == 'L': cols[k][t] = _line_to_curve(cols[k][t - 1][-1], cols[k][t])
        for k in keys:
            out[k].append((cols[k][0][1], cols[k][1:]))
    # kiểm tra
    sig = {k: [''.join(s[0] for s in c[1]) for c in out[k]] for k in keys}
    if any(sig[k] != sig[ref] for k in keys): return None
    return out
