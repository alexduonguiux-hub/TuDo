"""R45 — ZenDS Sans (bản rộng chuẩn sans). Mở rộng chữ của ZenDS bằng "chẻ dọc" (slice), không vẽ lại:

  Mỗi chữ có một (hoặc vài) đường chẻ đứng x = cut. Mọi điểm bên phải đường chẻ dời sang phải Δ.
  Ở chỗ đường chẻ cắt outline:
    · đường cong có tiếp tuyến NẰM NGANG tại điểm cắt (đỉnh / đáy vòng, nóc vòm) → tách đường cong tại đó và chèn
      một đoạn thẳng ngang dài Δ: cung giữ nguyên hình (vai vuông R37, cung r 70 của 5, lòng bo r 19), chỉ dài ra;
    · đoạn thẳng gần ngang (≤ 20°: thanh, nóc, sống S 12°) → kéo dài đoạn thẳng (dời đầu mút bên phải);
    · đường cong nghiêng nhẹ (≤ 30°, vd. sống s) → kéo giãn cả đoạn (dời đầu mút + tay nắm bên phải);
    · nét đứng / chéo dốc cắt ngang đường chẻ → KHÔNG được: chữ đó phải dựng lại có tham số bề rộng (V W X Y K …).
  Nét đứng không bao giờ bị chẻ ⇒ độ dày nét, bán kính, khấc, đầu nét giữ nguyên ở mọi weight.

  Đường chẻ tự chọn: trong các toạ độ x có cực trị ngang (đỉnh vòng …) và tâm mực, chọn x gần tâm mực nhất mà mọi
  giao điểm đều hợp lệ. Δ lấy từ bảng WIDTH (px, Regular = Bold: phần rộng thêm cố định, chữ vẫn rộng dần theo nét).
"""
import math
import numpy as np
import pathops

EPS = 2e-3          # điểm cách đường chẻ < EPS coi như nằm trên đường chẻ (bên trái)
H_TOL = 1.5          # độ: tiếp tuyến coi là nằm ngang
LINE_TOL = 20.0      # độ: đoạn thẳng được kéo dài
CURVE_TOL = 30.0     # độ: đường cong được kéo giãn

# ---------- bảng Δ (px, cap 276) — R45. Đích: tỉ lệ mực Inter Regular × 0.95 (vai vuông trông to hơn vòng tròn),
# làm tròn và gộp theo họ chữ (cùng cấu trúc → cùng Δ). Chữ có nhiều lòng (m) chẻ nhiều đường: Δ chia đều.
WIDTH = {
    # hoa
    'O': 100, 'Q': 100, 'C': 92, 'G': 92, 'D': 85, 'H': 80, 'U': 80, 'N': 80, 'A': 95, 'V': 95, 'T': 85,
    'E': 60, 'F': 60, 'L': 55, 'B': 50, 'P': 50, 'R': 50, 'S': 62, 'K': 60, 'J': 30, 'Z': 75,
    # thường
    'o': 50, 'c': 44, 'e': 44, 'b': 45, 'd': 45, 'p': 45, 'q': 45, 'g': 45, 'a': 30, 'n': 30, 'h': 30, 'u': 30,
    's': 25, 'k': 28, 'r': 10, 't': 14, 'f': 30,
    # số (đều bề ngang)
    '0': 50, '2': 50, '3': 50, '5': 50, '6': 50, '8': 50, '9': 50,
    '?': 40,
}


def _bz(P, t):
    u = 1 - t
    return u**3 * P[0] + 3 * u * u * t * P[1] + 3 * u * t * t * P[2] + t**3 * P[3]


def _dbz(P, t):
    u = 1 - t
    return 3 * u * u * (P[1] - P[0]) + 6 * u * t * (P[2] - P[1]) + 3 * t * t * (P[3] - P[2])


def _split(P, t):
    a, b, c, d = P
    ab, bc, cd = a + (b - a) * t, b + (c - b) * t, c + (d - c) * t
    abc, bcd = ab + (bc - ab) * t, bc + (cd - bc) * t
    m = abc + (bcd - abc) * t
    return [a, ab, abc, m], [m, bcd, cd, d]


def _xroots(P, x):
    a, b, c, d = (p[0] for p in P)
    co = [-a + 3 * b - 3 * c + d, 3 * a - 6 * b + 3 * c, -3 * a + 3 * b, a - x]
    rs = np.roots(co) if abs(co[0]) > 1e-12 else (np.roots(co[1:]) if abs(co[1]) > 1e-12 else np.roots(co[2:]))
    return sorted(min(max(float(r.real), 0.0), 1.0) for r in np.atleast_1d(rs) if abs(r.imag) < 1e-7 and -1e-3 <= r.real <= 1 + 1e-3)


def _ang(v):
    """góc so với phương ngang, 0..90"""
    return math.degrees(math.atan2(abs(v[1]), abs(v[0]) + 1e-12))


def contours(p):
    out = []
    for c in p.contours:
        segs, start = [], None
        for op, pts in c.segments:
            if op == 'moveTo': start = cur = np.array(pts[0], float)
            elif op == 'lineTo':
                e = np.array(pts[0], float); segs.append(('L', [cur, e])); cur = e
            elif op == 'curveTo':
                q = [np.array(x, float) for x in pts]; segs.append(('C', [cur] + q)); cur = q[-1]
            elif op == 'qCurveTo':
                q0, q1 = np.array(pts[0], float), np.array(pts[1], float)
                segs.append(('C', [cur, cur + 2 / 3 * (q0 - cur), q1 + 2 / 3 * (q0 - q1), q1])); cur = q1
            elif op in ('closePath', 'endPath'):
                if start is not None and np.linalg.norm(cur - start) > EPS: segs.append(('L', [cur, start]))
        out.append(segs)
    return out


def _classify(segs, cut):
    """→ danh sách (kind, info) của mọi giao với đường chẻ; kind ∈ bridge / stretchL / stretchC / bad"""
    res = []
    for k, P in segs:
        xs = [p[0] for p in P]
        if k == 'L':
            a, b = P
            if (a[0] > cut + EPS) != (b[0] > cut + EPS):
                ang = _ang(b - a)
                res.append(('stretchL' if ang <= LINE_TOL else 'bad', ang))
            continue
        if max(xs) <= cut + EPS or min(xs) > cut + EPS: continue
        ts = [t for t in _xroots(P, cut)]
        lo_in, hi_in = P[0][0] <= cut + EPS, P[3][0] <= cut + EPS
        if lo_in == hi_in and not ts: continue
        hor = [t for t in ts if _ang(_dbz(P, t)) <= H_TOL]
        if hor: res.append(('bridge', hor[0])); continue
        if lo_in == hi_in: res.append(('bad', 90.0)); continue
        ang = max(_ang(_dbz(P, t)) for t in ts) if ts else 0
        res.append(('stretchC' if ang <= CURVE_TOL else 'bad', ang))
    return res


def check(p, cut):
    bad = []
    for segs in contours(p):
        bad += [i for k, i in _classify(segs, cut) if k == 'bad']
    return bad


def auto_cut(p, prefer=None):
    x0, y0, x1, y1 = p.bounds
    xc = (x0 + x1) / 2 if prefer is None else prefer
    cands = {round(xc, 3)}
    for segs in contours(p):
        for k, P in segs:
            if k != 'C': continue
            for t in np.linspace(0, 1, 41):
                d = _dbz(P, t)
                if abs(d[1]) < 1e-9 or _ang(d) < 0.5:
                    cands.add(round(float(_bz(P, t)[0]), 3))
            # đỉnh / đáy đúng: giải dy/dt = 0
            ys = [q[1] for q in P]
            a, b, c = 3 * (-ys[0] + 3 * ys[1] - 3 * ys[2] + ys[3]), 6 * (ys[0] - 2 * ys[1] + ys[2]), 3 * (ys[1] - ys[0])
            rs = np.roots([a, b, c]) if abs(a) > 1e-12 else (np.roots([b, c]) if abs(b) > 1e-12 else [])
            for r in np.atleast_1d(rs):
                if abs(r.imag) < 1e-9 and 0 <= r.real <= 1: cands.add(round(float(_bz(P, r.real)[0]), 3))
    cands = [c for c in cands if x0 + 1 < c < x1 - 1]
    ok = [c for c in cands if not check(p, c)]
    pool = ok or cands
    return min(pool, key=lambda c: abs(c - xc)), not ok


def slice_path(p, cut, delta, right=None):
    """chẻ dọc ở x = cut, phần bên phải dời +delta (xem docstring module).
    right(pt) → True/False/None: ghi đè "điểm thuộc bên phải" (None = theo đường chẻ) — để mang cả một nét
    (thân ?, chéo 2) sang phải nguyên khối hoặc giữ nó lại bên trái."""
    if not delta: return p
    D = np.array([delta, 0.0])
    q = pathops.Path(); pen = q.getPen()
    def S(pt):                                              # độ dời ngang của một điểm neo
        if right is not None:
            r = right(pt)
            if r is not None and r is not False and r is not True: return float(r)
            if r is not None: return delta if r else 0.0
        return delta if pt[0] > cut + EPS else 0.0
    V = lambda x: np.array([x, 0.0])
    for segs in contours(p):
        out = []                                            # list of ('L'|'C', pts) với điểm đầu
        for k, P in segs:
            if k == 'L':
                a, b = P
                out.append(('L', [a + V(S(a)), b + V(S(b))])); continue
            sa, sb = S(P[0]), S(P[3])
            ts = _xroots(P, cut)
            hor = [t for t in ts if _ang(_dbz(P, t)) <= H_TOL]
            xs = [x[0] for x in P]
            geo = (delta if P[0][0] > cut + EPS else 0.0, delta if P[3][0] > cut + EPS else 0.0)
            if hor and max(xs) > cut + EPS and min(xs) <= cut + EPS and (sa, sb) == geo and sa != sb:
                ra = sa > 0; t = hor[0]
                if t <= 1e-6 or t >= 1 - 1e-6:                 # điểm cắt ở đầu mút: chèn đoạn ngang ở đó
                    if not ra:
                        out.append(('L', [P[0], P[0] + D])); out.append(('C', [P[0] + D] + [x + D for x in P[1:]]))
                    else:
                        out.append(('C', [x + D for x in P[:3]] + [P[3] + D])); out.append(('L', [P[3] + D, P[3]]))
                    continue
                A, B = _split(P, t)
                if ra: A = [x + D for x in A]
                else: B = [x + D for x in B]
                out.append(('C', A)); out.append(('L', [A[3], B[0]])); out.append(('C', B)); continue
            # dời / kéo giãn: mỗi đầu mút mang theo tay nắm gắn với nó
            out.append(('C', [P[0] + V(sa), P[1] + V(sa), P[2] + V(sb), P[3] + V(sb)]))
        if not out: continue
        pen.moveTo(tuple(out[0][1][0]))
        for k, pts in out:
            if k == 'L': pen.lineTo(tuple(pts[1]))
            else: pen.curveTo(*(tuple(x) for x in pts[1:]))
        pen.closePath()
    return pathops.simplify(q, fix_winding=True)


# ---------- R45c: chữ bụng tròn — giãn ngang trong lòng thay vì chèn đoạn thẳng ----------
ROUND = set('oabdpqgecOQCGD069nhu')
ROUND_ON = True
ROUND_REF = {'C': 'O', 'G': 'O', 'c': 'o'}   # chữ mở: lấy lòng của chữ kín cùng khung


def _area(segs):
    a = 0.0
    for k, P in segs:
        pts = np.array([_bz(P, t) for t in np.linspace(0, 1, 9)]) if k == 'C' else np.array(P)
        for i in range(len(pts) - 1): a += pts[i][0] * pts[i + 1][1] - pts[i + 1][0] * pts[i][1]
    return a / 2


def counter_span(p):
    """khoảng x của lòng chính (lỗ lớn nhất); chữ mở (c C G) → [xmin + nét trái, xmax − nét trái] ở giữa chiều cao"""
    cs = contours(p); ar = [_area(c) for c in cs]
    big = max(range(len(cs)), key=lambda i: abs(ar[i]))
    holes = [i for i in range(len(cs)) if ar[i] * ar[big] < 0]
    def xs(c): return [x[0] for k, P in c for x in P]
    if holes:
        h = max(holes, key=lambda i: abs(ar[i])); return min(xs(cs[h])), max(xs(cs[h]))
    x0, y0, x1, y1 = p.bounds; ym = (y0 + y1) / 2
    hits = sorted(x for c in cs for k, P in c for x in
                  ([_bz(P, t)[0] for t in _xroots([np.array([q[1], q[0]]) for q in P], ym)] if k == 'C' else
                   ([P[0][0] + (ym - P[0][1]) * (P[1][0] - P[0][0]) / (P[1][1] - P[0][1])]
                    if (P[0][1] - ym) * (P[1][1] - ym) < 0 else [])))
    t = hits[1] - hits[0] if len(hits) > 1 else 0
    return x0 + t, x1 - t


def round_path(p, a, b, delta):
    """x ≤ a giữ; x ≥ b dời +delta; a..b giãn tuyến tính (cả tay nắm) → cung dài ra, vẫn tròn; tiếp tuyến tại cực trị
    (nằm ngang / đứng) giữ nguyên nên không gãy; thân ngoài [a, b] giữ độ dày."""
    k = (b - a + delta) / (b - a)
    f = lambda x: x if x <= a else (x + delta if x >= b else a + (x - a) * k)
    q = pathops.Path(); pen = q.getPen()
    for segs in contours(p):
        if not segs: continue
        m = lambda v: (f(v[0]), v[1])
        pen.moveTo(m(segs[0][1][0]))
        for kk, P in segs:
            if kk == 'L': pen.lineTo(m(P[1]))
            else: pen.curveTo(m(P[1]), m(P[2]), m(P[3]))
        pen.closePath()
    return pathops.simplify(q, fix_winding=True)


def widen(ch, p, cuts=None, P=None):
    """→ (path rộng, [(cut, Δ, lỗi)]). cuts: [(x, Δ, right)] — mặc định một đường chẻ tự chọn."""
    d = WIDTH.get(ch, 0)
    if not d or ch in PARAM: return p, []
    log = []
    if cuts is None and ch in ROUND and ROUND_ON:
        import construct as C
        if ch == 'Q':
            return C.U(round_path(C.g_O(P), P.V, 94, d), round_path(C.q_tail(P), 0, 1, d)), [((P.V, 94), d, [])]
        a, b = counter_span(getattr(C, 'g_' + ROUND_REF[ch])(P)) if ch in ROUND_REF else counter_span(p)
        return round_path(p, a, b, d), [((a, b), d, [])]
    if cuts is None and ch in SPEC and P is not None: cuts = SPEC[ch](P, d)
    if cuts is None:
        c, bad = auto_cut(p); cuts = [(c, d, None)]
    for c, dd, rt in sorted(cuts, key=lambda x: -x[0]):        # phải → trái để toạ độ đường chẻ trái không đổi
        b = [] if rt is not None else check(p, c)
        p = slice_path(p, c, dd, rt); log.append((c, dd, b))
    return p, log


# ---------- chữ cần luật chẻ riêng (R45b) ----------
def _spec_2(P, d):
    """2: bụng chẻ ở đỉnh (x 75 − d), Δ. Nét chéo: đầu trên (mép phải, gặp bụng) dời Δ, đầu dưới đứng yên → chéo
    dẹt hơn; mép trên-trái của chéo dời thêm để độ dày vuông góc giữ đúng TWO_DIAG·F (đo trên chính hai mép)."""
    import construct as C
    dd_, dl = P.d, (lambda t: (t - P.F(t)) / 2)
    du = C._add((-dd_, 0), C._mul(C.TWO_N, dl(C.TWO_DIAG))); dn = C._add((-dd_, 0), C._mul(C.TWO_N, -dl(C.TWO_DIAG)))
    A = [s_[-1] for s_ in C.TWO_BOLD]
    pt = lambda i, o: np.array([A[i][0] + o[0], A[i][1] + o[1]])
    a2, a3 = pt(2, dn), pt(3, dn)                 # mép dưới-phải chéo: 2 (gặp bụng) → 3 (gặp chân)
    b10, b11 = pt(10, du), pt(11, du)             # mép trên-trái: 10 (gặp chân) → 11 (gặp bụng)
    n0 = np.array([a3[1] - a2[1], -(a3[0] - a2[0])]); n0 /= np.linalg.norm(n0)
    t = abs(np.dot(b11 - a2, n0))                 # độ dày vuông góc hiện tại
    a2n = a2 + [d, 0]
    u = a3 - a2n; n = np.array([u[1], -u[0]]) / np.linalg.norm(u)
    if np.dot(b11 - a2, n) < 0: n = -n
    xon = lambda y: (a2n + n * t)[0] + (y - (a2n + n * t)[1]) * u[0] / u[1]     # x trên mép mới ở độ cao y
    sh = {tuple(np.round(a2, 2)): d, tuple(np.round(a3, 2)): 0.0,
          tuple(np.round(b10, 2)): xon(b10[1]) - b10[0], tuple(np.round(b11, 2)): xon(b11[1]) - b11[0]}
    def rt(q):
        for k_, v in sh.items():
            if abs(q[0] - k_[0]) < 0.05 and abs(q[1] - k_[1]) < 0.05: return v
        return None
    return [(75 - dd_, d, rt)]


def _spec_q(P, d):
    """?: vòng chẻ ở đỉnh (75 − d) làm hai lần Δ/2; thân + chấm (x 31 … 31 + V) dời Δ/2 → vẫn ở giữa lòng"""
    c = 75 - P.d; x0, x1 = 31 - 1, 31 + P.V + 1
    stem = lambda pt: (x0 <= pt[0] <= x1 and pt[1] > 187 - P.B - 2) or (abs(pt[0] - c) < 0.05 and pt[1] > 85)   # + mép cắt vòng (ở tâm lòng)
    r1 = lambda pt: True if stem(pt) else None
    r2 = lambda pt: False if stem(pt) else None
    return [(c + 0.001, d / 2, r1), (c, d / 2, r2)]


SPEC = {'2': _spec_2, '?': _spec_q}
PARAM = {'V', 'K'}     # chữ tự rộng trong hàm dựng (construct.WX) — không chẻ
