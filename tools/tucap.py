"""TC — thụt chữ hoa có dấu (ss01), docs/05-tucap.md.

Chữ hoa mang dấu trên: thân thấp xuống sao cho đỉnh cụm dấu chạm đúng đường chữ hoa (CAPY). Thân không bị co đều:
- các dải nét ngang (nóc, thanh, đáy vòng) giữ nguyên độ dày (vùng cứng, f' = 1);
- phần còn lại (thân đứng, lòng) co cùng một hệ số k (vùng mềm);
- y' = f(y), f(BASE) = BASE, đi từ chân lên. Điểm neo đi theo f; tay nắm đi theo f'(điểm neo) → giữ G1.
Dấu giữ nguyên hình, khe dấu–chữ giữ nguyên (gap), chỉ hạ xuống cùng đỉnh thân."""
import pathops
import construct as C
import compat as CP
import glyphset as GS

STEM_RUN = 1.6          # TC2: cạnh ngang có mực chạy dọc > 1.6 B là đầu thân, không phải nét ngang → không giữ
K_FREE = 0.45           # TC4: vùng mềm (lòng, thân đứng) co không quá 0.45; cần thấp hơn nữa thì nét ngang mới mỏng đi
KR_MIN = 0.75           # TC5: nét ngang mỏng đi tối đa còn 0.75 (≈ nét ngang của weight nhẹ hơn một bậc); dưới nữa: báo lỗi


def _flat(cs, n=24):
    polys = []
    for st, segs in cs:
        pts, p0 = [st], st
        for s in segs:
            if s[0] == 'L': pts.append(s[1]); p0 = s[1]; continue
            c1, c2, p3 = s[1:]
            for i in range(1, n + 1):
                t = i / n; u = 1 - t
                pts.append((u ** 3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p3[0],
                            u ** 3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p3[1]))
            p0 = p3
        polys.append(pts)
    return polys


def _vcross(polys, x):
    ys = []
    for pts in polys:
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i - 1], pts[i]
            if (x1 > x) != (x2 > x): ys.append(y1 + (x - x1) * (y2 - y1) / (x2 - x1))
    return sorted(ys)


def _hedges(cs):
    """cạnh ngang: đoạn thẳng nằm ngang và cực trị y của đường cong → (y, x giữa)"""
    out = []
    for st, segs in cs:
        p0 = st
        for s in segs:
            if s[0] == 'L':
                p1 = s[1]
                if abs(p1[1] - p0[1]) < 0.01 and abs(p1[0] - p0[0]) > 2: out.append((p0[1], (p0[0] + p1[0]) / 2))
            else:
                c1, c2, p1 = s[1:]
                for i in range(1, 64):
                    t = i / 64; u = 1 - t
                    dy = 3 * u * u * (c1[1] - p0[1]) + 6 * u * t * (c2[1] - c1[1]) + 3 * t * t * (p1[1] - c2[1])
                    t2 = (i + 1) / 64; u2 = 1 - t2
                    dy2 = 3 * u2 * u2 * (c1[1] - p0[1]) + 6 * u2 * t2 * (c2[1] - c1[1]) + 3 * t2 * t2 * (p1[1] - c2[1])
                    if dy == 0 or (dy > 0) != (dy2 > 0):
                        x = u ** 3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p1[0]
                        y = u ** 3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p1[1]
                        out.append((y, x))
                if abs(c1[1] - p0[1]) < 0.01 and abs(c1[0] - p0[0]) > 0.01: out.append((p0[1], p0[0]))
            p0 = s[-1]
    return out


def zones(path, P):
    """TC1: dải cứng = mỗi nét ngang, từ cạnh ngang tới mép đối diện theo phương đứng"""
    cs = CP.contours(path); polys = _flat(cs); z = []
    for y, x in _hedges(cs):
        ys = _vcross(polys, x)
        for a, b in zip(ys[::2], ys[1::2]):
            if a - 0.6 <= y <= b + 0.6:
                if b - a <= STEM_RUN * P.B: z.append((a, b))
                break
    z.sort(); m = []
    for a, b in z:
        if m and a <= m[-1][1] + 0.5: m[-1] = (m[-1][0], max(m[-1][1], b))
        else: m.append((a, b))
    return m


def remap_fn(path, P, delta, db=0.0):
    """f: y → y' sao cho đỉnh thân hạ delta, chân nâng db (TC11: dấu nặng thụt; db = 0: chân giữ nguyên)"""
    top = path.bounds[1]; bot = GS.BASE; delta = delta + db
    rig = [(max(a, top), min(b, bot)) for a, b in zones(path, P) if b > top and a < bot]
    free = (bot - top) - sum(b - a for a, b in rig)
    R = (bot - top) - free
    k, kr = 1 - delta / free, 1.0
    if k < K_FREE:                                       # TC5
        k = K_FREE; kr = 1 - (delta - (1 - K_FREE) * free) / R
        if kr < KR_MIN: raise ValueError(f'TC5: nét ngang {kr:.2f} < {KR_MIN}')
    def fp(y):
        return kr if any(a <= y <= b for a, b in rig) else k
    def f(y):
        if y >= bot: return y - db
        # tích phân f' từ chân lên
        L = bot - y; rl = sum(max(0.0, min(b, bot) - max(a, y)) for a, b in rig)
        return bot - db - (kr * rl + k * (L - rl))
    return f, fp, (k, kr), rig


def compress(path, P, delta, db=0.0):
    f, fp, k, rig = remap_fn(path, P, delta, db)
    def h(node, hd):                       # tay nắm theo hệ số tại điểm neo, phía của tay nắm
        s = fp(node[1] + (0.01 if hd[1] > node[1] else -0.01))
        return (hd[0], f(node[1]) + s * (hd[1] - node[1]))
    out = pathops.Path(); pen = out.getPen()
    for st, segs in CP.contours(path):
        pen.moveTo((st[0], f(st[1]))); p0 = st
        for s in segs:
            if s[0] == 'L': pen.lineTo((s[1][0], f(s[1][1])))
            else:
                c1, c2, p1 = s[1:]
                pen.curveTo(h(p0, c1), h(p1, c2), (p1[0], f(p1[1])))
            p0 = s[-1]
        pen.closePath()
    return pathops.simplify(out, fix_winding=True, clockwise=False), f, k


def _dense(path, step=0.5):
    import numpy as np
    out = []
    for pts in _flat(CP.contours(path), 12):
        for a, b in zip(pts, pts[1:] + pts[:1]):
            n = max(1, int(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5 / step))
            for i in range(n): out.append((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n))
    return np.array(out)


def _gap(a, b, win=30):
    """TC14: khe nhỏ nhất giữa hai hình (px) — chỉ xét điểm trong dải ±win quanh chỗ hai hình gần nhau theo y"""
    import numpy as np
    A, B = _dense(a), _dense(b)
    lo, hi = max(A[:, 1].min(), B[:, 1].min()) - win, min(A[:, 1].max(), B[:, 1].max()) + win
    A = A[(A[:, 1] >= lo) & (A[:, 1] <= hi)]; B = B[(B[:, 1] >= lo) & (B[:, 1] <= hi)]
    if not len(A) or not len(B): return 1e9
    return float(np.sqrt(((A[:, None, :] - B[None, :, :]) ** 2).sum(-1)).min())


def _keep_gap(build, mk, ref_body, delta):
    """TC14 (designer 18/12: "không để dấu dính vào chữ khi thụt"): khe dấu ↔ thân của bản thụt không nhỏ hơn bản
    thường. Thân co nốt phần hụt (đỉnh dấu vẫn ở đường chữ hoa). build(extra) → (thân để đo, kết quả)."""
    g0 = _gap(mk, ref_body); extra = 0.0
    for _ in range(5):
        body, res = build(extra)
        g1 = _gap(GS.sh(mk, 0, delta), body)
        if g1 >= g0 + 0.4: break                        # +0.4 px: dư cho làm tròn toạ độ khi xuất font
        extra += round((g0 - g1 + 0.4) * C.K + 0.5) / C.K
    return res


def compose_ss01(ch, P, G):
    """bản ss01 của chữ hoa có dấu trên: (Glyph, k) hoặc None"""
    import unicodedata
    nfd = unicodedata.normalize('NFD', ch); b = nfd[0]
    if b not in C.CAPS or any(m not in GS.COMB for m in nfd[1:]): return None   # TC0: chữ Latin hoa, dấu Việt (COMB)
    marks = [GS.COMB[m] for m in nfd[1:]]
    if not [m for m in marks if m != 'horn']: return None   # TC11: chỉ có dấu nặng (Ạ Ọ Ụ) cũng thụt
    g0 = GS.compose(ch, P, G)
    mod = next((m for m in marks if m in ('circ', 'breve')), None)
    tone = next((m for m in marks if m in ('grave', 'acute', 'hook', 'tilde')), None)
    key = '+'.join(x for x in (mod, tone) if x)
    gb = G[b]; xc = (gb.body[0] + gb.body[1]) / 2
    mk = GS.mark_place(key, P, xc, True) if key else None
    if mk and 'horn' in marks:                           # R22k: dấu thanh không chạm râu (như bản thường)
        raw0 = C.CAPS[b](P); hx, hy = C.horn_place(b, P, raw0)
        mk = GS.mark_clear_horn(mk, GS.sh(C.MARKS['horn'](P), hx, hy), True, tone)
    if mk and 'horn' not in marks:                       # TC16: dấu ngang đúng chỗ bản thường (Ĵ: dấu trên thân, không giữa chữ)
        ymax = lambda c: max([c[0][1]] + [q[1] for sg in c[1] for q in sg[1:]])
        top = [c for c in CP.contours((G[ch] if ch in G else g0).path) if ymax(c) < GS.CAPY - MARK_CLEAR]   # glyph thật (Ĵ dựng ở latin)
        if top:
            tb = _cpath(top).bounds; dx = (tb[0] + tb[2]) / 2 - (mk.bounds[0] + mk.bounds[2]) / 2
            if abs(dx) > 0.01: mk = GS.sh(mk, dx, 0)
    delta = (GS.CAPY - mk.bounds[1]) if mk else 0.0     # TC: đỉnh dấu về đúng đường chữ hoa
    delta = round(delta * C.K) / C.K                     # TC9: hạ số nguyên đơn vị font → dấu làm tròn y như bản gốc
    db, dot = 0.0, None
    if 'dotbelow' in marks:                              # TC11: đáy dấu nặng về đúng đường chân, thân nâng theo
        dot = GS.dot_below(P, xc=xc); x0, y0, x1, y1 = dot.bounds
        sd = round((y1 - GS.BASE) * C.K) / C.K          # dời chấm: đáy về đường chân
        hd = DOT_H(x1 - x0, y1 - y0) if DOT_H else y1 - y0   # TC13: chấm sau cùng (Rounded: tròn Ø 1.128·√(w·h), giữ đáy)
        db = round((y0 + hd - GS.BASE) * C.K) / C.K      # chân nâng = đáy chấm thật → khe chấm–chân như bản không thụt
    hn = None
    if 'horn' in marks:
        raw = C.CAPS[b](P); dx, dy = C.horn_place(b, P, raw)
        hn = GS.sh(C.MARKS['horn'](P), dx, dy)
    def build(extra):
        body, f, k = compress(gb.path, P, delta + extra, db)
        parts = [body]
        if hn is not None:
            top = gb.path.bounds[1]                      # TC12: râu bám đỉnh thân → dời đúng bằng độ hạ của đỉnh thân
            parts.append(GS.sh(hn, 0, f(top) - top))
        if mk: parts.append(GS.sh(mk, 0, delta))
        if dot: parts.append(GS.sh(dot, 0, -sd))
        return GS.U(*parts[:2]) if hn is not None else body, (GS.U(*parts), k)
    if mk:
        q, k = _keep_gap(build, mk, GS.U(gb.path, hn) if hn is not None else gb.path, delta)
    else:
        q, k = build(0.0)[1]
    gr = G[ch] if ch in G else g0                        # TC16: bề rộng / lề của glyph thật (Ĵ mở lề cho dấu ở latin)
    return GS.Glyph(q, gr.body, gr.sb), k


DOT_H = None           # TC13: hàm (w, h) → chiều cao chấm nặng sau cùng; rounded.install() đặt


MARK_CLEAR = 1.5        # TC10: contour dấu = nằm trọn trên đường chữ hoa, đáy cao hơn ít nhất 1.5 px


def _cpath(cs):
    out = pathops.Path(); pen = out.getPen()
    for st, segs in cs:
        pen.moveTo(st)
        for sg in segs:
            if sg[0] == 'L': pen.lineTo(sg[1])
            else: pen.curveTo(*sg[1:])
        pen.closePath()
    return out


def compose_ss01_any(ch, P, G):
    """TC10: chữ hoa mang dấu trên ngoài bộ dấu Việt (Ä Å Č Ā Ő Ż …, Cyrillic Ё Й Ї …): tách contour dấu (nằm trọn trên
    đường chữ hoa) khỏi thân ngay trên glyph đã dựng, thân co theo TC1–TC5, dấu hạ Δ. Dấu cạnh thân (Ď Ľ Ť nêm nháy)
    không nằm trọn trên đường chữ hoa → không có bản ss01."""
    import unicodedata
    if not ch.isupper() or not any(unicodedata.combining(m) == 230 for m in unicodedata.normalize('NFD', ch)[1:]):
        return None
    g = G[ch]; cs = CP.contours(g.path)
    ymax = lambda c: max([c[0][1]] + [q[1] for sg in c[1] for q in sg[1:]])
    mk = [c for c in cs if ymax(c) < GS.CAPY - MARK_CLEAR]; bd = [c for c in cs if c not in mk]
    if not mk or not bd: return None
    mp = _cpath(mk)
    delta = round((GS.CAPY - mp.bounds[1]) * C.K) / C.K   # TC9
    bp = _cpath(bd)
    def build(extra):
        body, f, k = compress(bp, P, delta + extra)
        return body, (GS.U(body, GS.sh(mp, 0, delta)), k)
    q, k = _keep_gap(build, mp, bp, delta)                 # TC14
    return GS.Glyph(q, g.body, g.sb), k


def add_ss01(G, P):
    """TC: thêm 'X.ss01' cho mọi chữ hoa có dấu trên → danh sách ký tự gốc"""
    out = []
    for c in list(G):
        if len(c) != 1: continue
        r = compose_ss01(c, P, G) or compose_ss01_any(c, P, G)
        if r: G[c + '.ss01'] = r[0]; out.append(c)
    if 'I' in G and 'I.ss01' not in G:
        G['I.ss01'] = dotted_I(P, G); out.append('I')
    return out


I_GAP = 20              # TC15: khe chấm–thân như i thường (chấm đáy −17, thân từ 3)


def dotted_I(P, G):
    """TC15 (designer 18/12: "bật ss01 thì chữ I có dấu chấm giống i thường, nhưng giữ độ cao chứ không lùn như i"):
    chấm của i (rộng V, cao E) đặt đỉnh ở đường chữ hoa, khe chấm–thân 20 như i; thân I co theo TC1–TC5 cho vừa →
    cả chữ cao đúng chữ hoa. Rounded: chấm tròn RD6 giữ đáy → đặt đáy ở Ø (DOT_H) để đỉnh chấm tròn vẫn ở đường chữ hoa."""
    gI = G['I']; bp = gI.path; x0, _, x1, _ = bp.bounds; xc = (x0 + x1) / 2; V = P.V; E = P.E
    hd = DOT_H(V, E) if DOT_H else E
    delta = round((hd + I_GAP) * C.K) / C.K
    body, f, k = compress(bp, P, delta)
    dot = C.path(C.rect(xc - V / 2, hd - E, xc + V / 2, hd))
    return GS.Glyph(GS.U(body, dot), gI.body, gI.sb)
