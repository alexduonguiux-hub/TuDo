"""R18 — làm gọn outline (giảm điểm) trước khi ghi font, để mọi master variable dễ tương thích, không gãy.

Chạy trên kết quả pathops (toạ độ đơn vị font, chưa làm tròn), lặp tới khi không đổi:
  a. bỏ contour vụn: |diện tích| < 60 u²
  b. bỏ đoạn cực ngắn < 3.5 u (dồn điểm về điểm trước; đoạn cong sau nhận điểm đầu mới)
  c. đường cong phẳng (tay cầm lệch dây cung < 0.5 u) → đoạn thẳng
  d. hai đoạn thẳng thẳng hàng (lệch < 0.5 u, cùng hướng) → một đoạn
  e. hai đường cong nối trơn (lệch tiếp tuyến < 4°) mà điểm nối KHÔNG phải điểm cực (ngang / đứng)
     → một đường cong, giữ hướng tiếp tuyến hai đầu, độ dài tay cầm theo bình phương tối thiểu;
     chỉ nhận khi sai lệch ≤ 1 u trên 32 mẫu của cả hai đoạn cũ.
Giữ: điểm cực, góc sắc (mọi khớp / khấc / nhát cắt), điểm nối thẳng–cong.
"""
import math

TINY_AREA, SHORT, FLAT, COLL, SMOOTH_DEG, FIT_ERR = 60.0, 3.5, 0.5, 0.5, 4.0, 1.0


def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0],
            u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1])


def _dline(q, a, b):
    L = math.dist(a, b)
    if L < 1e-9: return math.dist(q, a)
    return abs((q[0]-a[0])*(b[1]-a[1]) - (q[1]-a[1])*(b[0]-a[0])) / L


def _area(pts):
    return 0.5 * sum(pts[i-1][0]*pts[i][1] - pts[i][0]*pts[i-1][1] for i in range(len(pts)))


def contours_of(segments):
    """pathops .segments → [[start, [(kind, pts...)...]]]"""
    out = []
    for verb, pts in segments:
        if verb == 'moveTo': cur = [pts[0], []]
        elif verb == 'lineTo': cur[1].append(('L', pts[0]))
        elif verb == 'curveTo': cur[1].append(('C', pts[0], pts[1], pts[2]))
        elif verb == 'qCurveTo':                               # không dùng, giữ cho đủ
            cur[1].append(('Q',) + tuple(pts))
        elif verb == 'closePath':
            if cur[1] and cur[1][-1][-1] != cur[0]: cur[1].append(('L', cur[0]))
            out.append(cur)
    return out


def _fit(p0, t0, p3, t3, samples):
    """cubic p0 → p3, tay cầm theo hướng t0 (tại p0) và -t3 (tại p3); tìm độ dài a, b tối thiểu bình phương."""
    n = len(samples)
    ts = [i / (n - 1) for i in range(n)]
    # chuẩn hoá tham số theo độ dài cung
    acc = [0.0]
    for i in range(1, n): acc.append(acc[-1] + math.dist(samples[i-1], samples[i]))
    ts = [a / acc[-1] for a in acc] if acc[-1] > 0 else ts
    best = None
    for _ in range(4):
        A11 = A12 = A22 = B1 = B2 = 0.0
        for t, q in zip(ts, samples):
            u = 1 - t
            b0, b1, b2, b3 = u*u*u, 3*u*u*t, 3*u*t*t, t*t*t
            v1 = (t0[0]*b1, t0[1]*b1); v2 = (t3[0]*b2, t3[1]*b2)
            r = (q[0] - (b0+b1)*p0[0] - (b2+b3)*p3[0], q[1] - (b0+b1)*p0[1] - (b2+b3)*p3[1])
            A11 += v1[0]*v1[0] + v1[1]*v1[1]; A12 += v1[0]*v2[0] + v1[1]*v2[1]; A22 += v2[0]*v2[0] + v2[1]*v2[1]
            B1 += v1[0]*r[0] + v1[1]*r[1]; B2 += v2[0]*r[0] + v2[1]*r[1]
        det = A11*A22 - A12*A12
        if abs(det) < 1e-12: return None
        a = (B1*A22 - B2*A12) / det; b = (A11*B2 - A12*B1) / det
        if a <= 0 or b <= 0: return None
        c1 = (p0[0] + t0[0]*a, p0[1] + t0[1]*a); c2 = (p3[0] + t3[0]*b, p3[1] + t3[1]*b)
        # chiếu lại tham số (Newton một bước đơn giản bằng tìm gần nhất trên lưới)
        grid = [_bez(p0, c1, c2, p3, i / 200) for i in range(201)]
        ts = [min(range(201), key=lambda i: (grid[i][0]-q[0])**2 + (grid[i][1]-q[1])**2) / 200 for q in samples]
        err = max(min(math.dist(g, q) for g in grid) for q in samples)
        best = (c1, c2, err)
    return best


def _unit(v):
    L = math.hypot(*v)
    return (v[0]/L, v[1]/L) if L > 1e-9 else None


def _pass(start, segs):
    changed = False
    # b. đoạn cực ngắn: điểm nối mới = giao của tiếp tuyến vào (đoạn trước) và tiếp tuyến ra (đoạn sau),
    #    để cạnh thẳng / nhát cắt kề bên giữ nguyên hướng (không nghiêng 2 u)
    i = 1
    while i < len(segs) - 1 and len(segs) > 2:
        p0 = segs[i-1][-1]; q = segs[i][-1]
        if math.dist(p0, q) < SHORT:
            pv, nx = segs[i-1], segs[i+1]
            pp = (start if i == 1 else segs[i-2][-1]) if pv[0] == 'L' else pv[2]
            tin = (p0[0]-pp[0], p0[1]-pp[1]); tout = ((nx[1] if nx[0] == 'C' else nx[-1])[0]-q[0], (nx[1] if nx[0] == 'C' else nx[-1])[1]-q[1])
            den = tin[0]*tout[1] - tin[1]*tout[0]; X = q
            if abs(den) > 1e-9:
                t = ((q[0]-p0[0])*tout[1] - (q[1]-p0[1])*tout[0]) / den
                Y = (p0[0] + tin[0]*t, p0[1] + tin[1]*t)
                if math.dist(Y, p0) <= 2*SHORT and math.dist(Y, q) <= 2*SHORT: X = Y
            sh = lambda c, o: (c[0] + X[0] - o[0], c[1] + X[1] - o[1])
            segs[i-1] = ('C', pv[1], sh(pv[2], p0), X) if pv[0] == 'C' else ('L', X)
            if nx[0] == 'C': segs[i+1] = ('C', sh(nx[1], q), nx[2], nx[3])
            del segs[i]; changed = True
            continue
        i += 1
    # c. cong phẳng → thẳng
    for i, s in enumerate(segs):
        p0 = start if i == 0 else segs[i-1][-1]
        if s[0] == 'C' and max(_dline(s[1], p0, s[3]), _dline(s[2], p0, s[3])) < FLAT:
            # tay cầm phải nằm trong đoạn (không quay đầu)
            d = (s[3][0]-p0[0], s[3][1]-p0[1]); L2 = d[0]**2 + d[1]**2
            if L2 > 0 and all(-0.01 <= ((c[0]-p0[0])*d[0] + (c[1]-p0[1])*d[1]) / L2 <= 1.01 for c in (s[1], s[2])):
                segs[i] = ('L', s[3]); changed = True
    # d. thẳng hàng; e. gộp cong trơn — xét điểm nối giữa segs[i] và segs[i+1] (vòng)
    i = 0
    while len(segs) > 2 and i < len(segs):
        j = (i + 1) % len(segs)
        a, b = segs[i], segs[j]
        p0 = start if i == 0 else segs[i-1][-1]
        p = a[-1]
        merged = None
        if a[0] == 'L' and b[0] == 'L':
            d1 = (p[0]-p0[0], p[1]-p0[1]); d2 = (b[1][0]-p[0], b[1][1]-p[1])
            if _dline(p, p0, b[1]) < COLL and d1[0]*d2[0] + d1[1]*d2[1] > 0: merged = ('L', b[1])
        elif a[0] == 'C' and b[0] == 'C':
            t_in = _unit((p[0]-a[2][0], p[1]-a[2][1])); t_out = _unit((b[1][0]-p[0], b[1][1]-p[1]))
            if t_in and t_out:
                ang = abs(math.degrees(math.atan2(t_in[0]*t_out[1]-t_in[1]*t_out[0], t_in[0]*t_out[0]+t_in[1]*t_out[1])))
                extremum = abs(t_out[0]) < 0.02 or abs(t_out[1]) < 0.02
                if ang < SMOOTH_DEG and not extremum:
                    t0 = _unit((a[1][0]-p0[0], a[1][1]-p0[1])); t3 = _unit((b[2][0]-b[3][0], b[2][1]-b[3][1]))
                    if t0 and t3:
                        smp = [_bez(p0, a[1], a[2], p, k/16) for k in range(16)] + [_bez(p, b[1], b[2], b[3], k/16) for k in range(17)]
                        r = _fit(p0, t0, b[3], t3, smp)
                        if r and r[2] <= FIT_ERR: merged = ('C', r[0], r[1], b[3])
        if merged and j != 0:
            segs[i] = merged; del segs[j]
            changed = True
            continue
        i += 1
    return start, segs, changed


def _rotate(start, segs):
    """đưa điểm đầu contour về một góc sắc (hoặc điểm cực) để không phải gộp qua điểm đầu"""
    n = len(segs)
    def corner(k):                                           # điểm cuối của segs[k]
        a, b = segs[k], segs[(k + 1) % n]; p = a[-1]
        p0 = start if k == 0 else segs[k-1][-1]
        tin = _unit((p[0]-(a[2] if a[0] == 'C' else p0)[0], p[1]-(a[2] if a[0] == 'C' else p0)[1]))
        tout = _unit(((b[1])[0]-p[0], (b[1])[1]-p[1]))
        if not tin or not tout: return 2
        ang = abs(math.degrees(math.atan2(tin[0]*tout[1]-tin[1]*tout[0], tin[0]*tout[0]+tin[1]*tout[1])))
        return 0 if ang > SMOOTH_DEG else (1 if abs(tout[0]) < 0.02 or abs(tout[1]) < 0.02 else 3)
    k = min(range(n), key=lambda k: (corner(k), k))
    return segs[k+1:] + segs[:k+1]


def simplify(segments):
    out = []
    for start, segs in contours_of(segments):
        segs = list(segs)
        for _ in range(20):
            segs = _rotate(start, segs); start = segs[-1][-1]
            start, segs, ch = _pass(start, segs)
            if not ch: break
        pts = [start] + [s[-1] for s in segs]
        if len(segs) < 2: continue
        # diện tích (kể cả cong, xấp xỉ bằng mẫu)
        poly = [start]
        for k, s in enumerate(segs):
            p0 = poly[-1] if k == 0 else segs[k-1][-1]
            if s[0] == 'C': poly += [_bez(p0, s[1], s[2], s[3], t/8) for t in range(1, 9)]
            else: poly.append(s[-1])
        if abs(_area(poly)) < TINY_AREA: continue
        out.append((start, segs))
    return out


def draw(contours, pen, r=lambda q: q):
    for start, segs in contours:
        p = r(start); pen.moveTo(p)
        body = segs[:-1] if segs[-1][0] == 'L' and r(segs[-1][1]) == r(start) else segs
        for s in body:
            q = r(s[-1])
            if s[0] == 'L':
                if q != p: pen.lineTo(q)                      # bỏ đoạn rỗng sau làm tròn
            else: pen.curveTo(r(s[1]), r(s[2]), q)
            p = q
        pen.closePath()
