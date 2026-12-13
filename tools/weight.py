"""R19 — master Thin (100) dựng từ outline Bold (700) bằng phép co nét có luật; GIỮ NGUYÊN cấu trúc điểm
(cùng số contour, cùng thứ tự đoạn, cùng loại đoạn) để hai master nội suy được.

Mỗi đoạn (thẳng / cong) đo độ dày t: bắn tia vào phía mực (bên phải hướng đi, viền TrueType) từ 5 điểm
(t = 0.2 … 0.8 của đoạn), lấy khoảng cách nhỏ nhất tới viền kế tiếp. Độ dày đích ở Thin: f(t) = 0.26 t + 4
(thân 140 → 40, thanh 120 → 35, nét dấu 42.5 → 15).
Độ lùi d của đoạn (dời song song vào phía mực):
  • đoạn ghim (cạnh ngang nằm trên đường kẻ 0 / −8 / 520 / 528 / 690 / 698 / chân descender, mực ở phía trong): d = 0
    → chiều cao chữ, x-height, overshoot, đường chân giữ nguyên ở mọi weight;
  • tia chạm cạnh ghim: d = t − f (bên đối diện đứng yên, bên này lùi cả phần);
  • đầu nét (cap): đoạn ngắn hơn tia (t > 1.3 · dài đoạn) và t > 1.7 · nét mảnh nhất của contour → d = 0
    (tay E, đầu ngang, dấu sắc… giữ chiều dài; chỉ mỏng đi);
  • còn lại: d = (t − f) / 2 mỗi bên.
Điểm mới: đa giác điều khiển (Tiller–Hanson): mỗi chân (p0→c1, c1→c2, c2→p3, đoạn thẳng) dời theo d của nó,
điểm mới = giao hai chân kề. Điểm nối trơn: hai chân kề dùng chung một d (có đoạn thẳng thì lấy d của đoạn thẳng,
hai cong thì lấy trung bình) → nối trơn vẫn trơn. Góc nhọn: giới hạn dời ≤ 3 · d.
Khoảng chữ: lề mỗi bên = lề Bold + 15. Chữ có dấu dùng đúng độ dời / độ rộng của chữ gốc (NFD).
"""
import math
import numpy as np

ZONES = (-185, -178, -170, -8, 0, 520, 528, 690, 698)
F = lambda t: min(t, 70.0 * math.sqrt(max(t, 0.0) / 140.0))   # master Light 300 (ví dụ à của designer): thân 140 → 70, thanh 120 → 65, chéo 182 → 80, nét dấu 42.5 → 39
SB_ADD = 8


def contours(rec):
    """RecordingPen (viền TrueType, bậc ba) → [[start, [('L', p) | ('C', c1, c2, p)]]]"""
    out = []
    for op, a in rec:
        if op == 'moveTo': cur = [tuple(a[0]), []]
        elif op == 'lineTo': cur[1].append(('L', tuple(a[0])))
        elif op == 'curveTo': cur[1].append(('C',) + tuple(tuple(p) for p in a))
        elif op in ('closePath', 'endPath'):
            if cur[1] and cur[1][-1][-1] != cur[0]: cur[1].append(('L', cur[0]))
            out.append(cur)
    return out


def _bez(p0, s, t):
    if s[0] == 'L': return (p0[0] + (s[1][0] - p0[0]) * t, p0[1] + (s[1][1] - p0[1]) * t)
    _, c1, c2, p3 = s; u = 1 - t
    return (u**3 * p0[0] + 3*u*u*t * c1[0] + 3*u*t*t * c2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3*u*u*t * c1[1] + 3*u*t*t * c2[1] + t**3 * p3[1])


def _tan(p0, s, t):
    if s[0] == 'L': d = (s[1][0] - p0[0], s[1][1] - p0[1])
    else:
        _, c1, c2, p3 = s; u = 1 - t
        d = (3*u*u*(c1[0]-p0[0]) + 6*u*t*(c2[0]-c1[0]) + 3*t*t*(p3[0]-c2[0]),
             3*u*u*(c1[1]-p0[1]) + 6*u*t*(c2[1]-c1[1]) + 3*t*t*(p3[1]-c2[1]))
        if math.hypot(*d) < 1e-6: d = (p3[0] - p0[0], p3[1] - p0[1])
    L = math.hypot(*d) or 1
    return (d[0] / L, d[1] / L)


def _len(p0, s):
    pts = [_bez(p0, s, i / 12) for i in range(13)]
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(12))


def _edges(cs, ids=False):
    A, B, I = [], [], []
    for ci, (start, segs) in enumerate(cs):
        p = start
        for si, s in enumerate(segs):
            n = 1 if s[0] == 'L' else 16
            pts = [_bez(p, s, i / n) for i in range(n + 1)]
            for i in range(n): A.append(pts[i]); B.append(pts[i + 1]); I.append((ci, si))
            p = s[-1]
    if ids: return np.array(A, float), np.array(B, float), I
    return np.array(A, float), np.array(B, float)


def _ray(o, d, A, B):
    """khoảng cách gần nhất > 0.5 từ o theo hướng d tới các cạnh AB; trả (dist, điểm chạm, hướng cạnh)"""
    e = B - A; w = A - np.array(o)
    den = d[0] * e[:, 1] - d[1] * e[:, 0]
    ok = np.abs(den) > 1e-9
    t = np.where(ok, (w[:, 0] * e[:, 1] - w[:, 1] * e[:, 0]) / np.where(ok, den, 1), np.inf)
    u = np.where(ok, (w[:, 0] * d[1] - w[:, 1] * d[0]) / np.where(ok, den, 1), -1)
    m = ok & (t > 0.5) & (u >= -1e-6) & (u <= 1 + 1e-6)
    if not m.any(): return None
    i = np.argmin(np.where(m, t, np.inf))
    return t[i], (o[0] + d[0] * t[i], o[1] + d[1] * t[i]), e[i]


def _zone(y):
    return any(abs(y - z) <= 1.0 for z in ZONES)


def _pinned_leg(a, b):
    """chân ngang trên đường kẻ, mực ở phía trong (đáy: mực trên; đỉnh: mực dưới)"""
    if abs(a[1] - b[1]) > 0.5 or math.dist(a, b) < 0.5 or not _zone(a[1]): return False
    dx = b[0] - a[0]; ink_up = dx < 0                    # pháp tuyến phải (dy, −dx) = (0, −dx)
    return ink_up if a[1] <= 0 else not ink_up


def _hit_pinned(pt, e):
    return abs(e[1]) <= 0.05 * abs(e[0]) and _zone(pt[1])


def _raster(cs):
    """mực của glyph trên lưới 1 u (even-odd, viền đã gộp không chồng) + khoảng cách tới nền (EDT)"""
    from PIL import Image, ImageDraw
    from scipy.ndimage import distance_transform_edt
    A, B = _edges(cs)
    x0, y0 = np.floor(min(A[:, 0].min(), B[:, 0].min())) - 4, np.floor(min(A[:, 1].min(), B[:, 1].min())) - 4
    W = int(max(A[:, 0].max(), B[:, 0].max()) - x0) + 6; H = int(max(A[:, 1].max(), B[:, 1].max()) - y0) + 6
    ink = np.zeros((H, W), bool)
    for start, segs in cs:
        p = start; poly = []
        for sg in segs:
            n = 1 if sg[0] == 'L' else 16
            poly += [_bez(p, sg, i / n) for i in range(1, n + 1)]; p = sg[-1]
        im = Image.new('1', (W, H), 0)
        ImageDraw.Draw(im).polygon([(q[0] - x0, q[1] - y0) for q in poly], fill=1)
        ink ^= np.array(im, bool)
    return distance_transform_edt(ink), x0, y0


def measure(cs):
    """độ dày + cờ cho từng đoạn: [(t, đối diện là cạnh ghim)].
    t = đường kính đường tròn nội tiếp lớn nhất chạm viền tại điểm mẫu (đi theo pháp tuyến vào mực tới khi
    khoảng cách-tới-nền nhỏ hơn bán kính) — không bị lừa ở góc / khấc / chỗ nối như tia thẳng."""
    E, x0, y0 = _raster(cs); H, W = E.shape
    def edt(q):
        i, j = int(round(q[1] - y0)), int(round(q[0] - x0))
        return E[i, j] if 0 <= i < H and 0 <= j < W else 0.0
    res = []
    for start, segs in cs:
        p = start; row = []
        for sg in segs:
            ts, pins = [], 0
            for tt in (0.2, 0.35, 0.5, 0.65, 0.8):
                o = _bez(p, sg, tt); tx, ty = _tan(p, sg, tt); n = (ty, -tx)
                R = 0.0; s_ = 1.0
                while s_ < 400:
                    if edt((o[0] + n[0] * s_, o[1] + n[1] * s_)) < s_ - 1.5: break
                    R = s_; s_ += 1.0
                ts.append(2 * R)
                far = o[1] + n[1] * 2 * R
                if abs(n[1]) > 0.9 and any(abs(far - z) <= 14 for z in ZONES): pins += 1
            ts.sort(); row.append((ts[2], pins >= 3)); p = sg[-1]
        res.append(row)
    # nét thẳng có cạnh đối diện song song (chéo N, tay K, chéo W…): độ dày thật = khoảng cách hai cạnh, đo ở
    # đoạn hai cạnh cùng chiếu lên nhau, giữa là mực. Đĩa nội tiếp ở các cạnh này bị khớp nối chiếm phần lớn
    # chiều dài → đo dày gấp đôi, Light thành khối (lỗi N K W 13/12).
    lines = []
    for ci, (start, segs) in enumerate(cs):
        p = start
        for si, sg in enumerate(segs):
            if sg[0] == 'L' and math.dist(p, sg[1]) >= 15:
                u = _unit((sg[1][0] - p[0], sg[1][1] - p[1])); lines.append((ci, si, p, sg[1], u, (u[1], -u[0])))
            p = sg[-1]
    partner = set()
    for ci, si, a, b, u, nr in lines:
        L = math.dist(a, b); best = None
        for cj, sj, c, d, w, _ in lines:
            if (cj, sj) == (ci, si) or u[0] * w[0] + u[1] * w[1] > -0.985: continue
            dc = (c[0] - a[0]) * nr[0] + (c[1] - a[1]) * nr[1]; dd = (d[0] - a[0]) * nr[0] + (d[1] - a[1]) * nr[1]
            if dc < 5 or dd < 5: continue
            pc = (c[0] - a[0]) * u[0] + (c[1] - a[1]) * u[1]; pd = (d[0] - a[0]) * u[0] + (d[1] - a[1]) * u[1]
            lo, hi = max(0.0, min(pc, pd)), min(L, max(pc, pd))
            if hi - lo < 30: continue
            m = (lo + hi) / 2; o = (a[0] + u[0] * m, a[1] + u[1] * m); dist = (dc + dd) / 2
            if all(edt((o[0] + nr[0] * dist * f, o[1] + nr[1] * dist * f)) > 0.5 for f in (0.2, 0.4, 0.6, 0.8)):
                if best is None or dist < best: best = dist; ov = hi - lo
        t0 = res[ci][si][0]
        if best is not None and ov >= 0.6 * L: partner.add((ci, si))
        if best is not None and (best < t0 - 4 or t0 + 4 < best < (1.6 if ov >= 0.5 * L else 1.3) * t0):
            res[ci][si] = (best, res[ci][si][1])
    # cạnh thẳng hàng cùng phía mực (hai nửa thanh t, thân bị thanh cắt ngang…) là một nét: dùng chung độ dày và cờ
    # của đoạn dài nhất trong nhóm → nét thẳng đều (13/12)
    seen = set()
    for x, (ci, si, a, b, u, nr) in enumerate(lines):
        if x in seen: continue
        grp = [x]
        for y in range(x + 1, len(lines)):
            cj, sj, c, d, w, _ = lines[y]
            if u[0] * w[0] + u[1] * w[1] < 0.999: continue
            if abs((c[0] - a[0]) * nr[0] + (c[1] - a[1]) * nr[1]) > 1 or abs((d[0] - a[0]) * nr[0] + (d[1] - a[1]) * nr[1]) > 1: continue
            grp.append(y)
        if len(grp) < 2: continue
        seen.update(grp)
        top = max(grp, key=lambda z: math.dist(lines[z][2], lines[z][3]))
        v = res[lines[top][0]][lines[top][1]]
        for z in grp: res[lines[z][0]][lines[z][1]] = v
    def disk(o, n):
        R = 0.0; s_ = 1.0
        while s_ < 400:
            if edt((o[0] + n[0] * s_, o[1] + n[1] * s_)) < s_ - 1.5: break
            R = s_; s_ += 1.0
        return 2 * R
    A_, B_, I_ = _edges(cs, ids=True)
    E_ = B_ - A_; L2 = np.maximum((E_ ** 2).sum(1), 1e-9)
    horiz_zone = np.array([abs(e[1]) < 0.05 * abs(e[0]) and _zone(a[1]) for a, e in zip(A_, E_)])
    def room(ci, skip, v, dv, length):
        """đi từ v theo dv tới khi cách viền khác (không thuộc hai đoạn kề) < độ lùi của viền đó + nét Thin"""
        mask = np.array([not (c == ci and s_ in skip) for c, s_ in I_])
        need = np.array([disk.dmap.get(i, 50.0) for i in I_]) + 36.0
        s_ = 0.0
        while s_ < length:
            x = np.array((v[0] + dv[0] * (s_ + 4), v[1] + dv[1] * (s_ + 4)))
            t = np.clip(((x - A_) * E_).sum(1) / L2, 0, 1)
            dist = np.sqrt((((A_ + E_ * t[:, None]) - x) ** 2).sum(1))
            if np.any(mask & (dist < need)): break
            s_ += 4
        return s_
    disk.room = room
    disk.partner = partner
    def ray(o, d):
        h = _ray(o, d, A_, B_)
        return (h[0], _hit_pinned(h[1], h[2])) if h else (1e9, False)
    disk.ray = ray
    return res, disk


def _inter(a, u, b, w):
    """giao đường (a, hướng u) và (b, hướng w)"""
    den = u[0] * w[1] - u[1] * w[0]
    if abs(den) < 1e-9: return None
    t = ((b[0] - a[0]) * w[1] - (b[1] - a[1]) * w[0]) / den
    return (a[0] + u[0] * t, a[1] + u[1] * t)


def _unit(v):
    L = math.hypot(*v)
    return (v[0] / L, v[1] / L) if L > 1e-9 else None


def _tin(p0, s):                                          # hướng tiếp tuyến cuối đoạn
    if s[0] == 'L': return _unit((s[1][0] - p0[0], s[1][1] - p0[1]))
    for q in (s[2], s[1], p0):
        u = _unit((s[3][0] - q[0], s[3][1] - q[1]))
        if u: return u


def _tout(p0, s):                                         # hướng tiếp tuyến đầu đoạn
    for q in ((s[1],) if s[0] == 'L' else (s[1], s[2], s[3])):
        u = _unit((q[0] - p0[0], q[1] - p0[1]))
        if u: return u


def thin_contour(start, segs, meas, disk, ci=0, shrink=None):
    n = len(segs); P = [start] + [s[-1] for s in segs[:-1]]   # điểm đầu của đoạn i (P[i]); điểm cuối = segs[i][-1]
    TI = [_tin(P[i], segs[i]) or (1, 0) for i in range(n)]
    TO = [_tout(P[i], segs[i]) or (1, 0) for i in range(n)]
    smooth = []; concave = []
    for k in range(n):
        u, w = TI[k], TO[(k + 1) % n]; cr = u[0] * w[1] - u[1] * w[0]; dt = u[0] * w[0] + u[1] * w[1]
        smooth.append(abs(cr) < 0.07 and dt > 0); concave.append(cr > 0.07)
    # cạnh thẳng ngắn sát đầu nét: một đầu nối trơn với đường cong, đầu kia là góc → đĩa nội tiếp bị nhát cắt chặn,
    # lấy độ dày của đường cong liền kề
    T = [m[0] for m in meas]
    for i, s in enumerate(segs):
        if s[0] != 'L': continue
        L = math.dist(P[i], s[1])
        for j, sm, other in ((i - 1, smooth[i - 1], smooth[i]), ((i + 1) % n, smooth[i], smooth[i - 1])):
            if sm and not other and segs[j][0] == 'C' and L < 1.2 * meas[j][0] and meas[j][0] > T[i]: T[i] = meas[j][0]
    # nhát cắt đầu nét: đoạn thẳng, hai đầu là góc lồi, đĩa nội tiếp ≈ chính chiều dài đoạn (đầu một nét),
    # hai cạnh kề dài hơn nó → đứng yên (đuôi / tay / dấu giữ nguyên tầm với ở mọi weight). Chấm (contour ≤ 4 đoạn,
    # hộp < 170) không tính.
    xs = [q[0] for q in P]; ys = [q[1] for q in P]
    blob = n <= 5 and max(xs) - min(xs) < 170 and max(ys) - min(ys) < 170
    cut = set()
    for i, s in enumerate(segs):
        if s[0] != 'L' or blob or smooth[i - 1] or smooth[i] or concave[i - 1] or concave[i]: continue
        L = math.dist(P[i], s[1])
        if T[i] < 0.6 * L or meas[i][1]: continue
        la, lb = _len(P[i - 1], segs[i - 1]), _len(P[(i + 1) % n], segs[(i + 1) % n])
        # đầu một nét thẳng: hai cạnh kề song song ngược chiều (đỉnh thân t, đầu thanh t / E) cũng là nhát cắt
        par = TO[i - 1 if False else i - 1] and (TI[i - 1][0] * TO[(i + 1) % n][0] + TI[i - 1][1] * TO[(i + 1) % n][1]) < -0.95
        if (la > L and lb > L) or (par and la >= 0.5 * L and lb >= 0.5 * L): cut.add(i)
    dseg = []
    for i, s in enumerate(segs):
        t, hp = T[i], meas[i][1]
        if i in cut: dseg.append(0.0); continue
        dseg.append(max(0.0, t - F(t)) if hp else max(0.0, (t - F(t)) / 2))
    # khấc: đoạn thẳng ngắn (< 70 u), hai đầu là góc, ít nhất một đầu lõm → đỉnh lõm đứng yên, đầu kia kéo về
    #    giữ nguyên hình khấc (sâu cố định ở mọi weight — type-qa-qc)
    notch = {}
    for i, s in enumerate(segs):
        if s[0] == 'L' and not meas[i][1] and (ci, i) not in disk.partner and math.dist(P[i], s[1]) < 70 and not smooth[i - 1] and not smooth[i] and (concave[i - 1] != concave[i]):
            dseg[i] = 0.0; notch[i] = 'end' if concave[i] else 'start'
    def leg_d(i, end):                                    # d của chân đầu / cuối đoạn i (chân ngang trên đường kẻ = 0)
        s = segs[i]
        if end: a, b = (P[i] if s[0] == 'L' else s[2]), s[-1]
        else: a, b = P[i], (s[1] if s[0] == 'L' else s[1])
        if s[0] == 'C' and math.dist(a, b) < 1e-6: a, b = P[i], s[-1]
        if _pinned_leg(a, b): return 0.0
        if s[0] == 'C' and abs(a[1] - b[1]) < 0.5 and math.dist(a, b) > 0.5:
            # chân ngang ở điểm cực của đường cong: đo đúng tại điểm cực; đối diện là đường kẻ → lùi cả phần
            o = b if end else a; u = _unit((b[0] - a[0], b[1] - a[1])); nn = (u[1], -u[0])
            t = disk(o, nn); far = o[1] + nn[1] * t
            if any(abs(far - z) <= 6 for z in ZONES): return max(0.0, t - F(t))
        return dseg[i]
    newP = []
    for k in range(n):
        v = segs[k][-1]; k2 = (k + 1) % n
        u, w = TI[k], TO[k2]; d1, d2 = leg_d(k, True), leg_d(k2, False)
        n1 = (u[1], -u[0]); n2 = (w[1], -w[0])
        if smooth[k]:
            sa, sb = segs[k][0], segs[k2][0]
            if d1 == 0 or d2 == 0: dd = 0.0
            elif sa == 'L' and sb != 'L': dd = d1
            elif sb == 'L' and sa != 'L': dd = d2
            else: dd = (d1 + d2) / 2
            nn = _unit(((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2)) or n1
            q = (v[0] + nn[0] * dd, v[1] + nn[1] * dd)
        else:
            q = _inter((v[0] + n1[0] * d1, v[1] + n1[1] * d1), u, (v[0] + n2[0] * d2, v[1] + n2[1] * d2), w) or v
            lim = 3 * max(d1, d2) + 1
            if concave[k] and math.dist(q, v) > 1.6 * max(d1, d2) + 1:     # chỉ góc lõm nhọn
                # góc lõm nhọn (nách R K, đỉnh lòng A V…): đi được tới khi còn cách viền đối diện một nét Thin
                # dừng khi đã cách viền khác (lòng, nét bên cạnh) đúng độ lùi của viền đó + một nét Thin
                dv = _unit((q[0] - v[0], q[1] - v[1]))
                lim = min(lim * 4, disk.room(ci, {k, k2}, v, dv, math.dist(q, v)))
            if math.dist(q, v) > lim:
                r = lim / math.dist(q, v); q = (v[0] + (q[0] - v[0]) * r, v[1] + (q[1] - v[1]) * r)
                # góc bị chặn: điểm rời cả hai đường lùi. Cạnh nào đứng / ngang (thân R, thân Æ) thì giữ điểm trên
                # đường lùi của nó, để thân không nghiêng
                # không có cạnh đứng / ngang: giữ trên đường lùi của cạnh thẳng dài hơn (chân k)
                cand = [(t_, nn_, dd_, sg_) for t_, nn_, dd_, sg_ in ((u, n1, d1, k), (w, n2, d2, k2))]
                cand.sort(key=lambda c_: (not (abs(c_[0][0]) < 0.02 or abs(c_[0][1]) < 0.02),
                                          -(_len(P[c_[3]], segs[c_[3]]) if segs[c_[3]][0] == 'L' else 0)))
                for t_, nn_, dd_, sg_ in cand:
                    if abs(t_[0]) < 0.02 or abs(t_[1]) < 0.02 or (segs[sg_][0] == 'L' and _len(P[sg_], segs[sg_]) > 100):
                        o_ = (v[0] + nn_[0] * dd_, v[1] + nn_[1] * dd_); s_ = (q[0] - o_[0]) * t_[0] + (q[1] - o_[1]) * t_[1]
                        q = (o_[0] + t_[0] * s_, o_[1] + t_[1] * s_); break
        newP.append(q)
    for i, which in notch.items():
        # neo = đầu khấc nằm trên cạnh ghim (đường chân / x-height: góc thân); không có thì neo ở đỉnh lõm.
        # đầu kia = neo + vectơ khấc Bold (khấc giữ nguyên hình, đi theo thân)
        a0, a1 = P[i], segs[i][1]
        pin0 = leg_d(i - 1, True) == 0 and _pinned_leg(P[i - 1] if segs[i - 1][0] == 'L' else segs[i - 1][2], a0)
        pin1 = _pinned_leg(a1, segs[(i + 1) % n][1] if segs[(i + 1) % n][0] == 'L' else segs[(i + 1) % n][1])
        anchor_start = pin0 or (not pin1 and which == 'start')
        # đầu kia đặt ở giao của hướng khấc Bold với đường lùi của cạnh kề (cạnh kề giữ song song — chân k)
        nd = (a1[0] - a0[0], a1[1] - a0[1]); Lb = math.hypot(*nd)
        if anchor_start:
            N = newP[i - 1]; q = _inter(N, nd, newP[i], TO[(i + 1) % n])
            newP[i] = q if q and 0.5 * Lb < math.dist(q, N) < 2 * Lb and (q[0] - N[0]) * nd[0] + (q[1] - N[1]) * nd[1] > 0 \
                else (N[0] + nd[0], N[1] + nd[1])
        else:
            N = newP[i]; q = _inter(N, nd, newP[i - 1], TI[i - 1])
            newP[i - 1] = q if q and 0.5 * Lb < math.dist(q, N) < 2 * Lb and (N[0] - q[0]) * nd[0] + (N[1] - q[1]) * nd[1] > 0 \
                else (N[0] - nd[0], N[1] - nd[1])
    if shrink:
        # sửa tự cắt (thin_glyph): kéo đỉnh về lại vị trí Bold theo hệ số
        for k, f in shrink.items():
            v = segs[k][-1]; q = newP[k]; newP[k] = (v[0] + (q[0] - v[0]) * f, v[1] + (q[1] - v[1]) * f)
    if blob and all(sg[0] == 'L' for sg in segs) and all(min(abs(TO[k][0]), abs(TO[k][1])) < 0.02 for k in range(n)):
        # chấm (i j ạ . : ;): hộp chữ nhật co theo F từng chiều, giữ tâm; đáy / đỉnh nằm trên đường kẻ thì giữ cạnh đó
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); w_, h_ = x1 - x0, y1 - y0
        cx = (x0 + x1) / 2; nw, nh = F(w_), F(h_)
        if _zone(y0): ny0 = y0
        elif _zone(y1): ny0 = y1 - nh
        else: ny0 = (y0 + y1) / 2 - nh / 2
        newP = [(cx + (sg[-1][0] - cx) * nw / w_ if w_ else sg[-1][0], ny0 + (sg[-1][1] - y0) * nh / h_ if h_ else sg[-1][1]) for sg in segs]
    # dựng lại: tay cầm giữ hướng, co giãn theo tỉ lệ hộp của đoạn (riêng x, y) → cong giữ tính chất, nối trơn vẫn trơn
    out = []
    for i, s in enumerate(segs):
        a0, a1 = P[i], s[-1]; b0, b1 = newP[i - 1], newP[i]
        if s[0] == 'L': out.append(('L', b1)); continue
        dx0, dy0 = a1[0] - a0[0], a1[1] - a0[1]; dx1, dy1 = b1[0] - b0[0], b1[1] - b0[1]
        sx = dx1 / dx0 if abs(dx0) > 1 else 1.0; sy = dy1 / dy0 if abs(dy0) > 1 else 1.0
        sx = min(max(sx, 0.2), 3.0); sy = min(max(sy, 0.2), 3.0)
        c1 = (b0[0] + (s[1][0] - a0[0]) * sx, b0[1] + (s[1][1] - a0[1]) * sy)
        c2 = (b1[0] + (s[2][0] - a1[0]) * sx, b1[1] + (s[2][1] - a1[1]) * sy)
        out.append(('C', c1, c2, b1))
    thin_contour.last_d = dseg
    return newP[-1], out


def thin_glyph(rec):
    cs = contours(rec)
    if not cs: return []
    meas, disk = measure(cs)
    out = []
    disk.dmap = {}
    for ci, ((start, segs), mrow) in enumerate(zip(cs, meas)):       # lượt 1: độ lùi của mọi đoạn
        thin_contour(start, segs, mrow, disk, ci)
        for si, d in enumerate(thin_contour.last_d): disk.dmap[(ci, si)] = d
    # lượt 2 + sửa tự cắt: đỉnh của hai đoạn cắt nhau (không kề) bị kéo dần về Bold, tối đa 8 vòng
    shrink = [dict() for _ in cs]
    for _ in range(9):
        out = [thin_contour(start, segs, mrow, disk, ci, shrink[ci]) for ci, ((start, segs), mrow) in enumerate(zip(cs, meas))]
        bad = _crossings(out)
        if not bad: break
        for ci, k in bad: shrink[ci][k] = shrink[ci].get(k, 1.0) * 0.6
    return out


def _flat(start, segs):
    """polyline của từng đoạn: [(đoạn i, p, q)]"""
    res = []; p = start
    for i, s in enumerate(segs):
        if s[0] == 'L': pts = [s[1]]
        else: pts = [_bez(p, s, t / 8) for t in range(1, 9)]
        for q in pts:
            res.append((i, p, q)); p = q
    return res


def _crossings(cs):
    """đỉnh (contour, đỉnh) ở hai đầu các đoạn cắt nhau (khác đoạn, không kề)"""
    F_ = [_flat(st, sg) for st, sg in cs]
    def cross(a, b, c, d):
        def o(p, q, r): return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        d1, d2, d3, d4 = o(c, d, a), o(c, d, b), o(a, b, c), o(a, b, d)
        return d1 * d2 < -1e-6 and d3 * d4 < -1e-6
    bad = set()
    for c1 in range(len(cs)):
        for c2 in range(c1, len(cs)):
            n1 = len(cs[c1][1])
            for x, (i, a, b) in enumerate(F_[c1]):
                for y, (j, c, d) in enumerate(F_[c2]):
                    if c1 == c2 and (y <= x or i == j or (i - j) % n1 in (1, n1 - 1)): continue
                    if max(a[0], b[0]) < min(c[0], d[0]) or max(c[0], d[0]) < min(a[0], b[0]): continue
                    if max(a[1], b[1]) < min(c[1], d[1]) or max(c[1], d[1]) < min(a[1], b[1]): continue
                    if cross(a, b, c, d):
                        for cc, ii in ((c1, i), (c2, j)):
                            nn = len(cs[cc][1]); bad.add((cc, ii)); bad.add((cc, (ii - 1) % nn))
    return bad


def draw(cs, pen, dx=0.0):
    for start, segs in cs:
        pen.moveTo((start[0] + dx, start[1]))
        for s in (segs[:-1] if segs[-1][0] == 'L' and math.dist(segs[-1][1], start) < 1e-6 else segs):
            if s[0] == 'L': pen.lineTo((s[1][0] + dx, s[1][1]))
            else: pen.curveTo(*((q[0] + dx, q[1]) for q in s[1:]))
        pen.closePath()


def bounds(cs):
    xs = [p[0] for st, segs in cs for p in [st] + [q for s in segs for q in s[1:]]]
    return (min(xs), max(xs)) if xs else None
