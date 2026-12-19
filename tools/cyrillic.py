"""R24 — Cyrillic (bản dựng thử theo luật của ZenDS, chưa có khung Figma).

Mọi chữ dựng từ cùng bộ nét: thân V, thanh / nóc-đáy vòng B, thanh mảnh E, chéo slant_w, bụng = elip tâm ở mép trong
thân (như bụng P / R), lòng viên thuốc. Chữ thường Cyrillic phần lớn là chữ hoa thu nhỏ: dựng lại cùng phép dựng với
nóc ở x-height (y 68, toạ độ chữ hoa) — KHÔNG thu nhỏ hình (nét giữ nguyên độ dày).
Chữ trùng hình Latin (А В Е К М Н О Р С Т Х Ѕ І Ј, а е о р с у х ѕ і ј) dùng chính chữ Latin.
Toạ độ: chữ hoa, y 0 = đường chữ hoa, 276 = chân; x-height 68 (overshoot 65 / 279); descender 347.
"""
import construct as C

CAP_T, LC_T = 0, 68
SB_S, SB_R, SB_D = 10, 7, 2.5

# chữ trùng Latin: Cyrillic → Latin
SAME = {'А': 'A', 'В': 'B', 'Е': 'E', 'К': 'K', 'М': 'M', 'Н': 'H', 'О': 'O', 'Р': 'P', 'С': 'C', 'Т': 'T', 'Х': 'X',
        'Ѕ': 'S', 'І': 'I', 'Ј': 'J', 'З': '3',   # R24a: З = số 3
        'а': 'a', 'е': 'e', 'о': 'o', 'р': 'p', 'с': 'c', 'у': 'y', 'х': 'x', 'ѕ': 's', 'і': 'i', 'ј': 'j', 'ћ': 'ħ'}
# chữ có dấu: (chữ, gốc, dấu)
ACC = [('Ё', 'Е', 'dier'), ('ё', 'е', 'dier'), ('Й', 'И', 'breve'), ('й', 'и', 'breve'), ('Ѓ', 'Г', 'acute'),
       ('ѓ', 'г', 'acute'), ('Ќ', 'К', 'acute'), ('ќ', 'к', 'acute'), ('Ў', 'У', 'breve'), ('ў', 'у', 'breve'),
       ('Ї', 'І', 'dier'), ('ї', 'ı', 'dier'), ('Ѐ', 'Е', 'grave'), ('ѐ', 'е', 'grave'), ('Ѝ', 'И', 'grave'),
       ('ѝ', 'и', 'grave')]


LOCL = {'BGR': 'вгзийѝптшщцлжкьъюдЛД'}


def alt(ch, lang): return 'uni%04X.locl%s' % (ord(ch), lang)


def build(P, G, Glyph):
    path, rect, poly, U, D = C.path, C.rect, C.poly, C.U, C.D
    I = lambda a, b: C.T.combine([a, b], 'INTERSECT')
    R = lambda x0, y0, x1, y1: path(rect(x0, y0, x1, y1))
    sh = C._shift
    V, B, E, d, k = P.V, P.B, P.E, P.d, P.k()
    out = {}

    def put(ch, p, sb, body=None): out[ch] = Glyph(p, body, sb)

    def three(top):
        """số 3 dựng ở vùng top..279 (top 0 = đúng g_3)"""
        y0 = top - 3; kk = (279 - y0) / 282
        f = lambda y: y0 + (y + 3) * kk
        hB = C._hB(P)
        ku = C._KFIT.get(('8u', P.w), C.K2(0.6853, 0.5412)); kl = C._KFIT.get(('8l', P.w), C.K2(0.6853, 0.540))
        def rings(s):
            b0, b1 = f(150) - hB / 2 + s, f(118) + hB / 2 - s
            up = C.X(path(C.ell4(0, y0, 94 + V, b0, (ku[0], ku[1], 0.6853, 0.5412))), path(rect(V, y0 + B, 94, f(134), 60)))
            lo = C.X(path(C.ell4(0, b1, 94 + V, 279, (0.6853, 0.5404, kl[2], kl[3]))), path(rect(V, f(134), 94, 279 - B, 60)))
            return up, lo, b0, b1
        def waist(up, lo):
            u = U(up, lo); best = 1e9
            for y in range(int(f(120)), int(f(155)) + 1):
                xs = [x / 2 for x in range(188, 400) if u.contains((x / 2, y))]
                best = min(best, (max(xs) - 94) if xs else 0)
            return best
        need = P.F(33.0); lo_, hi_ = 0.0, 40.0
        if waist(*rings(0)[:2]) >= need: hi_ = 0.0
        else:
            for _ in range(12):
                m = (lo_ + hi_) / 2
                if waist(*rings(m)[:2]) >= need: hi_ = m
                else: lo_ = m
        up, lo, b0, b1 = rings(round(hi_, 2))
        # nhát cắt đầu nét neo theo lòng (như 3: trên = tâm lòng − 0,35 r, dưới = tâm lòng + 0,34 r)
        cu, ru = (y0 + B + f(134)) / 2, (f(134) - y0 - B) / 2
        cl, rl = (f(134) + 279 - B) / 2, (279 - B - f(134)) / 2
        tu, tl = cu - 0.35 * ru, cl + 0.34 * rl
        up = D(up, R(-12, tu, 94, b0 + 1)); lo = D(lo, R(-24, b1 - 1, 94, tl))
        bar = R(56, f(137) - B / 2, 94 + 0.85 * need, f(137) + B / 2)
        return U(up, lo, bar, R(0, tu, V, cu), R(0, cl, V, tl))


    def lcb(key, y0, y1, dx):
        """bụng mở trái theo b (_bowl_l): elip 20k..W+dx, y0..y1 (toạ độ chữ thường), lòng viên thuốc"""
        return C.oring(key, P, lambda Q: (20 * Q.k(), y0, 94 + Q.V + dx, y1, C.K2(0.8446, 0.5402),
                                          path(rect(Q.V, y0 + Q.B, 94 + dx, y1 - Q.B, 60))))

    def rbox(x0, y0, x1, y1, rx, ry):
        """hộp: cạnh trái thẳng, hai góc phải ¼ elip (κ 0.5523) bán trục rx, ry"""
        cx, cy = 0.5523 * rx, 0.5523 * ry
        return path([('M', (x0, y0)), ('L', (x1 - rx, y0)), ('C', (x1 - rx + cx, y0), (x1, y0 + ry - cy), (x1, y0 + ry)),
                     ('L', (x1, y1 - ry)), ('C', (x1, y1 - ry + cy), (x1 - rx + cx, y1), (x1 - rx, y1)),
                     ('L', (x0, y1)), ('L', (x0, y0))])

    def blobe(xo, y0, y1):
        """R24f: bụng kiểu B / R cho chữ thường (в я). Lòng V..xo−V, y0+B..y1−B, cạnh sát thân thẳng, góc ngoài
        ¼ tròn r = min(bề rộng, ½ chiều cao lòng). Vòng ngoài đồng tâm với lòng: góc rx = r + V, ry = r + B,
        nên nét quanh bụng chuyển đều V → B. Trả về (ngoài, lòng)."""
        cw, ch = xo - 2 * V, y1 - y0 - 2 * B
        r = max(0, min(cw, ch / 2))
        return (rbox(0, y0, xo, y1, r + V, min(r + B, (y1 - y0) / 2)),
                rbox(V - 3, y0 + B, xo - V, y1 - B, r, r))

    def lc_soft_top(P):
        """R24g: nóc bụng ь ъ ы љ њ. Lòng cao cố định theo Regular (nóc 0.384 x-height ở 400 → lòng 69.3);
        weight đậm nâng nóc đúng phần hai nét ngang dày thêm, lòng không bít."""
        ch = 214 - (3 + 0.384 * 208) - 2 * C.P(400).B
        return 214 - ch - 2 * P.B

    def lcsoft(key, y0, dx):
        """ь: thân từ x-height tới 183 + khấc chân (như b) + bụng b thấp (nóc ở y0)"""
        return sh(U(R(0, 3, V, 183), C.notch(P, 0, 211, +1, -1), lcb(key, y0, 214, dx)), 0, 65)

    def mirror(p):
        b = p.bounds; return C._xf(p, a=-1, e=b[0] + b[2])

    def bowl(key, xs, y0, y1, xr, cut=True):
        """bụng phải: elip tâm ở xs (mép trong thân), mép phải xr, nóc y0, đáy y1; lòng viên thuốc; bỏ nửa trái"""
        r = C.X(path(C.ell4(2 * xs - xr, y0, xr, y1, C.K2(0.6851, 0.552))),
                path(rect(2 * xs - (xr - V), y0 + B, xr - V, y1 - B, 60)))
        return D(r, R(2 * xs - xr - 50, y0 - 50, xs, y1 + 50)) if cut else r

    def soft_sign(key, yt, xr):
        """Ь: thân + bụng dưới (nóc bụng ở 0.384 chiều cao, như eo B)"""
        y0 = yt + 0.384 * (276 - yt)
        return U(R(0, yt, V, 276), bowl(key, V, y0, 276, xr)), y0

    def stems2(yt, W): return U(R(0, yt, V, 276), R(W - V, yt, W, 276))

    def tail(x1, depth=50):                           # đuôi xuống (Ц Щ Д Џ): dày V, sâu 50
        return R(x1 - V, 276 - 1, x1, 276 + depth)

    for cap, yt in ((True, CAP_T), (False, LC_T)):
        h = 276 - yt
        Wh = 88 + V if cap else 94 + V               # bề rộng chữ hai thân (H / n)
        Wo = 94 + V
        L = (lambda s: s.upper()) if cap else (lambda s: s.lower())
        tag = 'C' if cap else 'l'
        # Г Ґ
        arm = (V + 66) if cap else (V + 50)
        g = U(R(0, yt, V, 276), R(0, yt, arm, yt + B))
        put(L('Г'), g, (SB_S, 5))
        put(L('Ґ'), U(g, R(arm - P.F(44), yt - 50, arm, yt + B)), (SB_S, 5))
        # П
        put(L('П'), U(stems2(yt, Wh), R(0, yt, Wh, yt + B)), (SB_S, SB_S))
        # Ц Џ Ш Щ
        put(L('Ц'), U(stems2(yt, Wh), R(0, 276 - B, Wh + 20, 276), tail(Wh + 20)), (SB_S, 3))
        put(L('Џ'), U(stems2(yt, Wh), R(0, 276 - B, Wh, 276), R(Wh / 2 - V / 2, 276 - 1, Wh / 2 + V / 2, 326)),
            (SB_S, SB_S))
        s2, s3 = (88, 176) if cap else (90, 180)
        sha = U(R(0, yt, V, 276), R(s2, yt, s2 + V, 276), R(s3, yt, s3 + V, 276), R(0, 276 - B, s3 + V, 276))
        put(L('Ш'), sha, (SB_S, SB_S))
        put(L('Щ'), U(sha, R(s3, 276 - B, s3 + V + 20, 276), tail(s3 + V + 20)), (SB_S, 3))
        # Д: thân trái lùi 22, đáy thò hai bên, hai chân xuống
        xl = 22
        put(L('Д'), U(R(xl, yt, xl + V, 276), R(Wo + xl - V, yt, Wo + xl, 276), R(xl, yt, Wo + xl, yt + B),
                      R(0, 276 - B, Wo + 2 * xl, 276), tail(V), tail(Wo + 2 * xl)), (3, 3))
        # Л: chân trái chéo, thanh trên, thân phải
        xl = 26; w = C.slant_w(P, 54, xl, h)
        lam = U(C.para(yt, xl + w / 2, 276, w / 2, w), R(xl, yt, Wo, yt + B), R(Wo - V, yt, Wo, 276))
        put(L('Л'), lam, (SB_D, SB_S))
        if not cap:                                   # R24c: л д kiểu thường Nga — chân trái = móc j hạ lên baseline
            jj = G['j'].path; jb = jj.bounds[3]
            leg = I(sh(jj, 0, 279 - jb), R(-50, yt, 999, 300))
            xr2 = 188                                 # lòng như n (94 − V)
            lam2 = U(leg, R(94 - V, yt, xr2, yt + B), R(xr2 - V, yt, xr2, 276))
            put('л', lam2, (SB_D, SB_S))
            # д: chân trái chéo (Л thường) đứng trên đáy thò 20 hai bên + hai đuôi xuống
            Wd = Wo + 20 + 20
            put('д', U(sh(lam, 20, 0), R(0, 276 - B, Wd, 276), tail(V), tail(Wd)), (3, 3))
        # И (N lật) — chữ hoa lấy đúng N
        if cap: ii = mirror(G['N'].path)
        else:
            Wn = 153 - 2 * d; w = C.slant_w(P, 36, 64, h)
            ii = U(stems2(yt, Wn), C.para(yt, Wn - (V + 4 - w / 2), 276, Wn - (Wn - V - 9 + w / 2), w))
        put(L('И'), ii, (SB_S, SB_S))
        # Н Т К М chữ thường (chữ hoa = Latin)
        if not cap:
            yc = yt + 0.47 * h
            put('н', U(stems2(yt, Wo), R(V / 2, yc - B / 2, Wo - V / 2, yc + B / 2)), (SB_S, SB_S))
            c = 68 - d
            put('т', U(R(c - V / 2, yt, c + V / 2, 276), R(c - V / 2 - 34, yt, c + V / 2 + 34, yt + B)), (3, 3))
            put('к', I(G['k'].path, R(-20, yt, 400, 400)), (SB_S, SB_D))
            Wm = 173 - 2 * d; cm = Wm / 2; wm = C.slant_w(P, 32, 46.5, 0.93 * h); lt = V - wm / 2
            put('м', U(stems2(yt, Wm), C.para(yt, lt, yt + 0.93 * h, cm, wm), C.para(yt, Wm - lt, yt + 0.93 * h, cm, wm)),
                (SB_S, SB_S))
        # Ь Ъ Ы Б Љ Њ
        xr = Wo + 4
        soft, y0 = soft_sign(tag + 'b', yt, xr)
        if not cap:                                   # R24b: ь ы theo module b (vòng b, thân tới 183 + khấc chân)
            yb0 = lc_soft_top(P)
            soft = lcsoft('cyb', yb0, 0); softn = lcsoft('cybn', yb0, -12); y0 = 65 + yb0
        put(L('Ь'), soft, (SB_S, SB_R))
        put(L('Ъ'), U(sh(soft, 34, 0), R(0, yt, 34 + V, yt + B)), (3, SB_R))
        if cap: softn, _ = soft_sign(tag + 'bn', yt, xr - 24)
        xy = softn.bounds[2] + 26                     # thân ы cách bụng 26
        put(L('Ы'), U(softn, R(xy, yt, xy + V, 276)), (SB_S, SB_S))
        if cap: put('Б', U(soft, R(0, yt, V + 70, yt + B)), (SB_S, SB_R))
        wl_ = C.slant_w(P, 54, 26, h)
        put(L('Љ'), U(C.para(yt, 26 + wl_ / 2, 276, wl_ / 2, wl_), R(26, yt, Wo - V / 2, yt + B), sh(soft, Wo - V, 0)),
            (SB_D, SB_R))
        put(L('Њ'), U(R(0, yt, V, 276), R(V / 2, y0, Wh - V / 2, y0 + B), sh(soft, Wh - V, 0)), (SB_S, SB_R))
        # В chữ thường: thân + hai bụng (bụng trên hẹp hơn 12)
        if not cap:
            ym = yt + 0.46 * h
            ym = 3 + 0.46 * 208                       # R24b: в = b hai tầng (khấc nóc + khấc chân như b / p)
            # R24f (designer 14/12): в liền mạch như B — thân thẳng 3..211 không khấc, hai bụng kiểu B (blobe),
            # tầng trên hẹp hơn 12; eo dày B ở tâm ym
            (ou, cu), (ol, cl) = blobe(94 + V - 12, 3, ym + B / 2), blobe(94 + V, ym - B / 2, 211)
            vv = D(U(R(0, 3, V, 211), ou, ol), cu, cl)
            put('в', sh(vv, 0, 65), (SB_S, SB_R))
        # З (R24a): hoa = số 3 (SAME); thường = công thức số 3 (g_3) hạ xuống x-height:
        # vị trí (vòng, nhát cắt ngang 74/90 · 186/199, thanh 137) co theo chiều cao; nét V, B giữ bảng nét
        if not cap: put('з', three(65), (6, 7))
        # Э Є: vòng C / c, miệng cao 2·(B/2 + 22), thanh giữa dày B
        ring = (C.oring('C', P, lambda Q: (0, -3, 94 + Q.V, 279, C.K2(C.KO),
                                           path(rect(Q.V, -3 + Q.B, 94, 279 - Q.B, 60)))) if cap else
                C.oring('c', P, lambda Q: (0, 0, 94 + Q.V, 214, C.K2(0.8187), path(rect(Q.V, Q.B, 94, 214 - Q.B, 60)))))
        if not cap: ring = sh(ring, 0, 65)
        yc = 138 if cap else 172; m = B / 2 + 22
        cc = D(ring, R(75 - d, yc - m, Wo + 40, yc + m))
        put(L('Є'), U(cc, R(V - 1, yc - B / 2, 0.66 * Wo, yc + B / 2)), (SB_R, 5))
        put(L('Э'), U(mirror(cc), R(0.34 * Wo, yc - B / 2, Wo - V + 1, yc + B / 2)), (5, SB_R))
        # Ю: thân + thanh + O
        oo = G['O' if cap else 'o'].path
        put(L('Ю'), U(R(0, yt, V, 276), R(V - 1, yc - B / 2, V + 28, yc + B / 2), sh(oo, V + 26, 0)), (SB_S, SB_R))
        # Ч: u dời lên (đáy vòm ở 0.62 chiều cao) + thân phải suốt
        yb = yt + 0.62 * h
        put(L('Ч'), U(I(sh(G['u'].path, 0, yb - 279), R(-20, yt, 400, 276)), R(Wo - V, yt, Wo, 276)), (9, SB_S))
        # Я: R lật (chữ thường dựng lại: thân + bụng + chân chéo)
        if cap: put('Я', mirror(G['R'].path), (SB_D, SB_S))
        else:
            y1 = 3 + 0.58 * 208                       # R24b: я = p lật (thân từ 31 + khấc nóc) + bụng b + chân chéo
            wl = C.slant_w(P, 56, 40, 211 - y1)
            ob, cb = blobe(94 + V - 6, 3, y1)                # R24f: я = R lật, liền mạch, không khấc
            body = D(U(R(0, 3, V, 211), ob, C.para(y1 - B, V + 30, 211, Wo + 2 - wl / 2, wl)), cb)
            put('я', mirror(sh(body, 0, 65)), (SB_D, SB_S))
        # Ж: K + K lật quanh tâm thân
        kk = G['K'].path if cap else out['к'].path
        mk = C._xf(kk, a=-1, e=V); off = -mk.bounds[0]
        put(L('Ж'), U(sh(kk, off, 0), sh(mk, off, 0)), (SB_D, SB_D))
        # Ф (R24c): thân suốt + vòng hai lòng. Mỗi lòng là lòng D: cạnh sát thân thẳng, góc vuông;
        # phía ngoài hai góc ¼ tròn compa r = bề rộng lòng (như D Bold); bề rộng lòng = lòng D (38 + 2d)
        cw = 38 + 2 * P.d; Wf = 3 * V + 2 * cw
        fy0, fy1 = (26, 250) if cap else (65, 279)
        st0, st1 = (0, 276) if cap else (0, 347)
        def dcounter(xs, xo, y0, y1):                    # xs: mép sát thân, xo: mép ngoài
            r = min(abs(xo - xs), (y1 - y0) / 2); c = 0.5523 * r; sg = 1 if xo > xs else -1
            return path([('M', (xs, y0)), ('L', (xo - sg * r, y0)), ('C', (xo - sg * (r - c), y0), (xo, y0 + r - c), (xo, y0 + r)),
                         ('L', (xo, y1 - r)), ('C', (xo, y1 - r + c), (xo - sg * (r - c), y1), (xo - sg * r, y1)),
                         ('L', (xs, y1)), ('L', (xs, y0))])
        ff = D(path(C.ellipse(0, fy0, Wf, fy1)), dcounter(V + cw, V, fy0 + B, fy1 - B),
               dcounter(Wf - V - cw, Wf - V, fy0 + B, fy1 - B))
        put(L('Ф'), U(ff, R(Wf / 2 - V / 2, st0, Wf / 2 + V / 2, st1)), (SB_R, SB_R))
    # Б chữ thường: o + nét lên ascender + cờ
    o = G['o'].path
    put('б', U(o, R(0, 4, V, 170), R(0, 4, Wo - 4, 4 + B)), (SB_R, SB_R))
    # Ћ Ђ ђ: h + thanh / móc
    hh = G['h'].path
    tsh = U(sh(hh, 30, 0), R(0, 0, 30 + V + 46, B))
    put('Ћ', tsh, (3, SB_S))
    j = G['j'].path; jl = I(j, R(-200, 230, 400, 400))
    put('Ђ', U(D(tsh, R(30 + 94 - 1, 230, 30 + 94 + V + 1, 300)), sh(jl, 30 + 94 - 38, 0)), (3, SB_S))
    hb = G['ħ'].path
    put('ђ', U(D(hb, R(94 - 1, 230, 94 + V + 1, 300)), sh(jl, 94 - 38, 0)), (SB_D, SB_S))
    # У: chéo phải suốt tới chân, chéo trái gặp ở 0.64 chiều cao
    w = C.slant_w(P, 54, 89, 276); yj = 176
    xr = lambda y: 129 + (40 - 129) * y / 276
    ex = lambda y: xr(y) + w / 2                       # mép phải chéo phải: tay trái không lòi qua
    cutr = path(poly((ex(-20), -20), (999, -20), (999, 300), (ex(300), 300)))
    put('У', U(C.para(0, 129, 276, 40, w), D(C.para(0, 27, yj + 10, xr(yj + 10) + 4, w), cutr)), (SB_D, SB_D))

    # ---------- R24d locl BGR: dạng Bulgaria (chữ thường theo nét viết tay → mượn module Latin) ----------
    LC = lambda ch, p, sb: out.__setitem__(alt(ch, 'BGR'), Glyph(p, None, sb))
    cp = lambda ch, src: out.__setitem__(alt(ch, 'BGR'), Glyph(G[src].path, G[src].body, G[src].sb))
    cp('и', 'u'); cp('й', 'ŭ'); cp('ѝ', 'ù'); cp('п', 'n'); cp('т', 'm'); cp('к', 'k'); cp('д', 'g')
    Wu = G['u'].path.bounds[2]
    um = G['m'].path; bm = um.bounds
    sha_b = C._xf(um, a=-1, d=-1, e=bm[0] + bm[2], f=bm[1] + bm[3] + 3)       # ш = m xoay 180° (ɯ)
    LC('ш', sha_b, (SB_S, SB_S))
    LC('щ', U(sha_b, R(bm[2] - V, 200, bm[2], 326)), (SB_S, SB_S))        # thân phải xuống descender 50
    LC('ц', U(G['u'].path, R(Wu - V, 200, Wu, 326)), (SB_S, SB_S))
    vv = G['v'].path; bv = vv.bounds
    LC('л', C._xf(vv, d=-1, f=bv[1] + bv[3]), (SB_D, SB_D))              # л = v lật dọc (ʌ)
    kk = G['k'].path; mk = C._xf(kk, a=-1, e=V); off = -mk.bounds[0]
    LC('ж', U(sh(kk, off, 0), sh(mk, off, 0)), (SB_D, SB_D))                # ж = k + k lật, thân lên ascender
    # R24e: в = b + tầng trên lên ascender (ϐ) · г = s lật ngang (ƨ) · ю = thân lên ascender + thanh + o
    # R24i: в Bulgaria theo dạng chuẩn (Montserrat, Manrope, Commissioner, Unbounded, Sofia Sans): không thân góc
    # vuông, không khấc chân — hai vòng kín (tầng trên + bụng dưới) chồng nhau, cạnh trái là một đường liền: cung ¼
    # elip ở góc trên / dưới (như o), đoạn thẳng nối hai điểm cực trái. R24h giữ: lòng tầng trên cố định theo Regular.
    P4 = C.P(400)
    def _vgeo(Q, lower):
        yj_ = Q.B - P4.B; dx_ = 0 if lower else min(0, -16 + (Q.V - P4.V))
        y0_, y1_ = (yj_, 214) if lower else (-68, Q.B + yj_)
        return (0, y0_, 94 + Q.V + dx_, y1_, C.K2(0.8446, 0.5402),
                path(rect(Q.V, y0_ + Q.B, 94 + dx_, y1_ - Q.B, 60)))
    vl = C.oring('cyvbl2', P, lambda Q: _vgeo(Q, True)); vu = C.oring('cyvbu2', P, lambda Q: _vgeo(Q, False))
    gl, gu = _vgeo(P, True), _vgeo(P, False)
    vb = U(vl, vu, R(0, (gu[1] + gu[3]) / 2, V, (gl[1] + gl[3]) / 2))
    LC('в', sh(vb, 0, 65), (G['o'].sb[0], SB_R))
    LC('г', mirror(G['s'].path), G['s'].sb)
    yc_ = 172
    LC('ю', U(R(0, 0, V, 276), R(V - 1, yc_ - B / 2, V + 28, yc_ + B / 2), sh(G['o'].path, V + 26, 0)), (SB_S, SB_R))
    # R24f: з = số 3 hạ xuống (nóc ở x-height, đáy ở descender — ʒ) · ь ъ = thân lên ascender
    LC('з', sh(G['3'].path, 0, 65), G['3'].sb)
    yb0_ = lc_soft_top(P)
    sfb = sh(U(R(0, -65, V, 183), C.notch(P, 0, 211, +1, -1), lcb('cyb', yb0_, 214, 0)), 0, 65)
    LC('ь', sfb, (SB_S, SB_R))
    LC('ъ', U(sh(sfb, 34, 0), R(0, 0, 34 + V, B)), (3, SB_R))
    # chữ hoa: Л = Λ (A bỏ thanh), Д = Λ trên đáy thò 20 + hai đuôi
    w = C.slant_w(P, 54, 30, 276); ov = 18 * P.k()
    lam_ = U(C.para(0, 75 + ov / 2 - w / 2, 276, 27, w), C.para(0, 75 - ov / 2 + w / 2, 276, 123, w))
    LC('Л', lam_, G['A'].sb)
    Wd = lam_.bounds[2] + 40
    LC('Д', U(sh(lam_, 20, 0), R(0, 276 - B, Wd, 276), tail(V), tail(Wd)), (3, 3))
    return out


SBMAP = {}
