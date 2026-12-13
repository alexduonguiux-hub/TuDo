"""R17 Latin mở rộng — Latin-1 Supplement + Latin Extended-A + Ș ș Ț ț + Ẁ ẁ Ẃ ẃ Ẅ ẅ (13/12).

Toạ độ: px Figma, y LÊN, gốc = đường chân, x = 0 ở mép trái thân chữ gốc (như symbols.py). 1 px = 2.5 u.
Mọi dấu mới dựng cùng hệ nét với dấu tiếng Việt designer vẽ (R9): nét dấu 17, chấm i 56 × 36, rộng dấu mũ 83.
  R17a  đường đáy dấu: lấy từ Á / á (hoa 285, thường 215) — dấu mới đáy trùng đường này, canh giữa thân như R9.
  R17b  ¨ hai chấm 36 × 36 cách 16 (rộng 88 ≈ dấu mũ) · ˙ = chấm i 56 × 36 (chữ thường đặt đúng độ cao chấm i)
        ˚ vòng 56 × 52 nét 18 / 17 · ˇ = dấu mũ lật dọc · ¯ thanh 83 × 17 · ˝ hai nét sắc 28 × 41 nét 17 cách 12
  R17c  dấu dưới: ¸ (cedilla) và ˛ (ogonek) nét 18 / 17, móc vuông bo theo vòng (lòng ≥ 20);
        dấu phẩy dưới = nêm dấu nháy (R12b) thu 0.56: 36 / 27 cao 52, đỉnh cách đường chân 16 (như dấu nặng)
  R17d  ď ľ ť Ľ: nêm nháy 40 / 30 cao 58, cách thân 14, đỉnh ở đường chữ hoa — tính vào bề rộng chữ
  R17e  chữ có dấu giữ lề của chữ gốc (dấu được phép thò ra ngoài thân, như ĩ); chữ dựng mới tính lề theo hình
"""
import unicodedata
import pathops
from pathops import Path

MT, DOTW, DOTH = 17, 56, 36


def make(B, S, drafts):
    """→ dict ký tự → Draft (chữ Latin mới), dict tên dấu tổ hợp → Draft"""
    ROW = B.ROW1_BASE
    rect, union, inter, diff, move, poly, xf = S.rect, S.union, S.inter, S.diff, S.move, S.poly, S.xf

    def P(ch):                                   # Path y-lên của chữ gốc, mép trái thân = 0
        return S.from_draft(drafts[ch] if ch in drafts else B.base_draft(ch))

    def body(ch):
        d = drafts[ch] if ch in drafts else B.base_draft(ch)
        return d.body[2] - d.body[0], d.xc - d.body[0], d.sb

    def mk(path, sb, keep=None):
        """Path → Draft. keep = bề rộng thân chữ gốc (dấu thò ra không đổi lề)."""
        d = B.Draft([S.to_shape(path, ROW)], ROW, sb)
        if keep is not None:
            d.body = (0, d.body[1], keep, d.body[3]); d.xc = keep / 2
        return d

    # ---------- dấu designer (R9) rút từ chữ A / a đã dựng ----------
    def grab(ch, base):
        d = B.compose(ch); b = B.base_draft(base); n = len(b.shapes)
        m = B.Draft(d.shapes[n:], d.base_y, (0, 0))
        p = S.from_draft(m); x0 = m.body[0] - b.body[0]                  # vị trí so với mép trái thân A / a
        return move(p, x0 - (b.xc - b.body[0]))                          # tâm chữ gốc → x = 0
    M = {}
    for nm, (uc, lc) in dict(grave='Àà', acute='Áá', hook='Ảả', tilde='Ãã', circ='Ââ', breve='Ăă').items():
        M[nm, True], M[nm, False] = grab(uc, 'A'), grab(lc, 'a')
    MB = {True: M['acute', True].bounds[1], False: M['acute', False].bounds[1]}      # R17a: 285 / 215
    W = M['circ', True].bounds[2] - M['circ', True].bounds[0]                        # 83

    def at(p, cap):                               # đặt đáy dấu lên đường đáy dấu
        return move(p, 0, MB[cap] - p.bounds[1])
    for cap in (True, False):
        c = M['circ', cap]; x0, y0, x1, y1 = c.bounds
        M['caron', cap] = xf(c, d=-1, f=y0 + y1)                                      # ˇ = mũ lật dọc
        M['macron', cap] = at(rect(-W / 2, 0, W / 2, MT), cap)
        M['dier', cap] = at(union(rect(-44, 0, -8, DOTH), rect(8, 0, 44, DOTH)), cap)
        M['ring', cap] = at(S.ring(-28, 0, 28, 52, 18, MT), cap)
        par = lambda x: poly((x, 0), (x, MT), (x + 28, MT + 24), (x + 28, 24))
        M['dblac', cap] = at(union(par(-34), par(6)), cap)
        M['dot', cap] = at(rect(-DOTW / 2, 0, DOTW / 2, DOTH), cap)
    ib = S.from_draft(B.base_draft('i')).bounds
    M['dot', False] = move(rect(-DOTW / 2, 0, DOTW / 2, DOTH), 0, ib[3] - DOTH)   # ˙ chữ thường = đúng chấm i

    # dấu dưới (R17c) — gốc toạ độ: điểm gắn ở đường chân
    # R17c (sửa 13/12: bản boolean vòng để lại khấc + mảnh rác) — mỗi dấu là MỘT đường viền Bézier liền, không boolean.
    def path(*ops):
        p = Path(); pen = p.getPen()
        for o in ops:
            if o[0] == 'M': pen.moveTo(o[1])
            elif o[0] == 'L': pen.lineTo(o[1])
            else: pen.curveTo(*o[1:])
        pen.closePath(); return pathops.simplify(p, fix_winding=True)
    k = 0.5523
    # R17c (13/12, lần 3 — đồng bộ hệ dấu): ngôn ngữ ĐUÔI j của designer — góc ngoài bo, góc trong VUÔNG, đầu cắt đứng;
    # nét 18 đứng / 17 ngang như mọi dấu. Thân móc cắm 20 vào nét chữ.
    def CED_at(C):      # ¸ móc ↄ vuông: thân 18, tay trên + vách phải + tay dưới 17, góc ngoài r 17, lòng 39 × 16 mở trái
        return path(('M', (C - 9, 20)), ('L', (C + 9, 20)), ('L', (C + 9, -24)), ('L', (C + 13, -24)),
                    ('C', (C + 13 + k * 17, -24), (C + 30, -41 + k * 17), (C + 30, -41)), ('L', (C + 30, -57)),
                    ('C', (C + 30, -57 - k * 17), (C + 13 + k * 17, -74), (C + 13, -74)),
                    ('L', (C - 26, -74)), ('L', (C - 26, -57)), ('L', (C + 13, -57)), ('L', (C + 13, -41)), ('L', (C - 9, -41)))
    def OGO_at(R):      # ˛ mép phải thân móc = mép mực phải của chữ ở đường chân → nét đứng chạy liền xuống;
        return path(('M', (R - 18, 20)), ('L', (R, 20)), ('L', (R, -52)),      #   góc ngoài r 18, đuôi quẹo TRÁI như j, cắt đứng
                    ('C', (R, -52 - k * 18), (R - 18 + k * 18, -70), (R - 18, -70)), ('L', (R - 48, -70)), ('L', (R - 48, -53)),
                    ('L', (R - 18, -53)))
    CED, OGO = CED_at(0), OGO_at(24)
    def ink_x(base, y0, y1):
        return inter(P(base), rect(-200, y0, 1000, y1)).bounds
    wedge = lambda qt, qb, qh, y1: poly((0, y1), (qt, y1), (qt, y1 - qh), (qt - qb, y1 - qh))
    COM = move(wedge(36, 27, 52, -16), -18)
    TCOM = lambda cap: at(S.rot180(move(wedge(36, 27, 52, 52), -18)), cap)          # ģ: phẩy ngược trên đầu
    APOS = wedge(40, 30, 58, 276)

    out = {}

    def accent(ch, base, mark, cap=None, x=None, below=None):
        w, xc, sb = body(base)
        p = P(base)
        if x is None: x = xc
        if cap is None: cap = base.isupper() or base in 'hkldbſ'
        parts = [p]
        if mark: parts.append(move(M[mark, cap], x))
        if below is not None: parts.append(move(below, x))
        out[ch] = mk(union(*parts), sb, keep=w)

    # ---------- chữ gốc không dấu cần thêm ----------
    out['ı'] = B.dotless_i()
    jd = drafts['j']; js = [s for s in jd.shapes]
    jj = S.from_draft(jd); jb = jj.bounds
    jless = inter(jj, rect(-200, -200, 400, 215))                                     # ȷ: bỏ chấm (đỉnh thân ở x-height)
    out['ȷ'] = B.Draft([S.to_shape(jless, ROW)], ROW, jd.sb)
    drafts = dict(drafts); drafts['ı'] = out['ı']; drafts['ȷ'] = out['ȷ']

    # ---------- chữ có dấu ----------
    T = []
    for b in 'AEIOUaeiouyYWw':
        T.append((unicodedata.normalize('NFC', b + '̈'), b, 'dier'))
    for b, m in (('AÅ', 'ring'), ('aå', 'ring'), ('UŮ', 'ring'), ('uů', 'ring')):
        T.append((b[1], b[0], m))
    for b in 'EIOUeiou':
        T.append((unicodedata.normalize('NFC', b + '̂'), b, 'circ'))
    for b in 'NnAaOo':
        T.append((unicodedata.normalize('NFC', b + '̃'), b, 'tilde'))
    for b in 'AaEeIiOoUu':
        T.append((unicodedata.normalize('NFC', b + '̄'), b, 'macron'))
    for b in 'EeGgIiOoUu':
        T.append((unicodedata.normalize('NFC', b + '̆'), b, 'breve'))
    for b in 'CcEeGgZz':
        T.append((unicodedata.normalize('NFC', b + '̇'), b, 'dot'))
    T.append(('İ', 'I', 'dot'))
    for b in 'CcDEeNnRrSsTZz':
        T.append((unicodedata.normalize('NFC', b + '̌'), b, 'caron'))
    for b in 'CcGgHhJSsWwYy':
        T.append((unicodedata.normalize('NFC', b + '̂'), b, 'circ'))
    for b in 'CcLlNnRrSsZzEIOUeiouYyWw':
        T.append((unicodedata.normalize('NFC', b + '́'), b, 'acute'))
    for b in 'Ww':
        T.append((unicodedata.normalize('NFC', b + '̀'), b, 'grave'))
    for b in 'OoUu':
        T.append((unicodedata.normalize('NFC', b + '̋'), b, 'dblac'))
    seen = set()
    for ch, b, m in T:
        if ch in drafts or ch in seen or len(ch) != 1: continue
        seen.add(ch)
        base = b
        if b == 'i': base = 'ı'
        if b == 'j': base = 'ȷ'
        if b == 'J':                                                                     # Ĵ: dấu trên thân phải
            w, xc, sb = body('J'); accent(ch, 'J', m, x=w - 28); continue
        if b == 'j':
            w, xc, sb = body('ȷ'); accent(ch, 'ȷ', m, cap=False, x=w - 28); continue
        accent(ch, base, m, cap=b.isupper() or b in 'hl')
    accent('ĵ', 'ȷ', 'circ', cap=False, x=body('ȷ')[0] - 28)

    # dấu dưới
    def stem_c(b):                                     # tâm thân t T (đo ở y 90–110), chữ khác: tâm thân chữ
        if b in 'tT': x0, _, x1, _ = ink_x(b, 90, 110); return (x0 + x1) / 2
        return body(b)[1]
    for b in 'CcSsTt':
        ch = unicodedata.normalize('NFC', b + '̧'); w, xc, sb = body(b)
        out[ch] = mk(union(P(b), CED_at(stem_c(b))), sb, keep=w)
    for b in 'AaEeIiUu':
        ch = unicodedata.normalize('NFC', b + '̨'); w, xc, sb = body(b)
        R = ink_x(b, 0, 6)[2]                                                           # mép mực phải ở đường chân
        if b in 'Aa' and b == 'A':                                                      # chân A xiên 6°: móc vào GIỮA đáy chân
            fx = inter(P('A'), rect(w / 2, 0, 1000, 2)).bounds; R = (fx[0] + fx[2]) / 2 + 9
        out[ch] = mk(union(P(b), OGO_at(R)), sb, keep=w)
    for b in 'GKLNRSTklnrst':
        ch = unicodedata.normalize('NFC', b + '̦' if b in 'SsTt' else b + '̧')
        if b in 'SsTt': ch = unicodedata.normalize('NFC', b + '̦')
        w, xc, sb = body(b)
        x = 28 if b in 'r' else stem_c(b)
        accent(ch, b, None, below=COM, x=x)
    out['ģ'] = mk(union(P('g'), move(TCOM(False), body('g')[1])), body('g')[2], keep=body('g')[0])

    # R17d: ď ľ ť Ľ — nêm nháy bên phải thân, tính vào bề rộng
    for ch, b in (('ď', 'd'), ('ľ', 'l'), ('ť', 't'), ('Ľ', 'L')):
        p = P(b); w, xc, sb = body(b)
        sx = {'d': w, 'l': w, 't': xc + 28, 'L': 56}[b]
        a = move(APOS, sx + 14)
        out[ch] = mk(union(p, a), (sb[0], 6))

    # ---------- chữ dựng mới (R17f) ----------
    def put(ch, p, sb): out[ch] = mk(p, sb)
    A, E, O, o, e, a = P('A'), P('E'), P('O'), P('o'), P('e'), P('a')
    S_, R_, D_ = 10, 7, 2.5
    # Æ: chân trái A (dày 54 ngang, nghiêng 30/276) + tay trên nối đỉnh vào E + thanh giữa ngang tay giữa E; thân E ở x 110
    #    → lòng tam giác 31–38 rộng, khe chân dưới 56 (không lấy nguyên A: lòng A chỉ 23 rộng, thân E chèn vào sẽ bít).
    #    Thanh ngang phần A lấy đúng độ cao thanh A (không theo tay giữa E) để khe chân và lòng giống A.
    #    (bản designer vẽ): chân trái dày 134 u, nghiêng 149 / 690 (dốc hơn A); thân E ở 239 u; lòng tam giác
    #    giữa mép trong chân và thân E, đỉnh lòng ở chỗ hai mép gặp nhau (~486 u, như đỉnh lòng A); thanh = thanh A.
    Aw, Axc, _ = body('A'); Ab = inter(P('A'), rect(Axc - 4, 0, Axc + 4, 150)).bounds
    LW, LT, sE = 134 / 2.5, 149 / 2.5, 239 / 2.5          # P() đặt mép trái thân E ở 0
    put('Æ', union(poly((0, 0), (LW, 0), (LW + LT, 276), (LT, 276)),
                   rect(20, Ab[1], sE + 11, Ab[3]), move(E, sE)), (D_, 5))
    put('Œ', union(inter(O, rect(-10, -10, 94.5, 300)), move(E, 94)), (R_, 5))      # O mở phải + E: thân E thay vách phải O
    # æ (theo Paytone One): ɑ giữ nguyên thân phải thẳng; e dời phải để mép trái e (cực trái) nằm giữa thân ɑ
    #    → vòng cong của e lộ ra từ mép phải thân, có khấc ở đỉnh và chân như Paytone.
    sa = body('a')[0]; AE_E = sa - 16 - 7.2                    # cực trái e (7.2 px) đặt ở giữa thân a (thân 32 px)
    put('æ', union(a, move(e, AE_E)), (R_, 5))
    put('œ', union(o, move(e, 94)), (R_, 5))      # o nguyên + e: vách phải o và vách trái e chồng nhau → khấc chữ V đối xứng ở đỉnh / chân
    import math
    def slash(x0, y0, x1, y1, t):                                                     # nét chéo dày t (đo vuông góc)
        L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L * t / 2, (x1 - x0) / L * t / 2
        return poly((x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny))
    put('Ø', union(O, slash(-6, -14, 156, 290, 34)), (R_, R_)); out['Ø'].body = (0, 0, 150, 0); out['Ø'].xc = 75
    put('ø', union(o, slash(-6, -14, 156, 222, 34)), (R_, R_)); out['ø'].body = (0, 0, 150, 0); out['ø'].xc = 75
    # Ł ł: thanh 36 xiên 25° qua thân, dài 100 (nhô 22 trái)
    put('Ł', union(P('L'), xf(rect(-50, -18, 50, 18), a=math.cos(.44), b=math.sin(.44), c=-math.sin(.44), d=math.cos(.44), e=28, f=130)), (D_, 4))
    put('ł', union(P('l'), xf(rect(-50, -18, 50, 18), a=math.cos(.44), b=math.sin(.44), c=-math.sin(.44), d=math.cos(.44), e=28, f=150)), (D_, D_))
    # Ħ: thanh 36 trên thanh giữa H, nhô 14 hai bên · ħ: thanh như đ (36, đỉnh cách nóc thân 16) nhô sang phải (về phía vòm)
    H = P('H'); Hw = body('H')[0]
    put('Ħ', union(H, rect(-14, 196, Hw + 14, 232)), (D_, D_))
    hb = S.from_draft(B.d_stroke('đ')); dd = S.from_draft(B.base_draft('d'))
    put('ħ', union(P('h'), rect(-16, 224, 100, 260)), (D_, S_))
    T_ = P('T'); Tw, Txc, _ = body('T')
    put('Ŧ', union(T_, rect(Txc - 50, 110, Txc + 50, 146)), (3, 3))
    put('ŧ', union(P('t'), rect(0, 86, body('t')[0], 122)), (3, 3))
    # Ŋ ŋ: thân phải kéo xuống thành đuôi j
    jt = inter(jj, rect(-200, -200, 400, 2)); jx = jb[2]
    nw = body('n')[0]; put('ŋ', union(P('n'), move(jt, nw - jx)), (S_, S_))
    Nw = body('N')[0]; put('Ŋ', union(P('N'), rect(Nw - 56, -40, Nw, 10), move(jt, Nw - jx)), (S_, S_))
    put('ĸ', inter(P('k'), rect(-10, -10, 400, 211)), (S_, D_))
    put('Þ', union(rect(0, 0, 56, 276), move(inter(P('P'), rect(30, 100, 400, 300)), 0, -52)), (S_, R_))
    put('þ', union(P('p'), rect(0, 100, 56, 276)), (S_, R_))
    # ð: bụng o + nét xiên từ vai phải lên trái (dày 56 ngang) + thanh 36
    put('ð', union(o, poly((94, 160), (150, 160), (88, 276), (32, 276)), xf(rect(-44, -18, 44, 18), a=math.cos(.35), b=math.sin(.35), c=-math.sin(.35), d=math.cos(.35), e=96, f=232)), (R_, R_))
    out['Ð'] = drafts['Đ']
    # Ŀ ŀ: chấm giữa 56 × 56 · Ĳ ĳ · ſ · µ · ß
    put('Ŀ', union(P('L'), rect(76, 110, 132, 166)), (S_, 4))
    put('ŀ', union(P('l'), rect(76, 76, 132, 132)), (S_, S_))
    gapIJ = (body('I')[2][1] + body('J')[2][0])
    put('Ĳ', union(P('I'), move(P('J'), 56 + gapIJ)), (S_, S_))
    gapij = (body('i')[2][1] + body('j')[2][0])
    put('ĳ', union(P('i'), move(jj, 56 + gapij)), (S_, S_))
    f = P('f')
    put('ſ', diff(f, rect(-50, 150, 28, 215), rect(84, 150, 200, 215)), (3, 3))
    put('µ', union(P('u'), rect(0, -72, 56, 20)), (S_, S_))
    Bp = P('B'); Bw = body('B')[0]
    rx, ry = 70, 76
    top_round = union(rect(-10, -10, 400, 276 - ry), rect(rx, -10, 400, 400), S.se(0, 276 - 2 * ry, 2 * rx, 276))
    put('ß', diff(inter(Bp, top_round), rect(56, -10, 80, 60)), (S_, R_))
    put('¤', union(S.diff(S.circle(70, 120, 50), S.circle(70, 120, 24)),
                   *(slash(70 + 44 * math.cos(t), 120 + 44 * math.sin(t), 70 + 70 * math.cos(t), 120 + 70 * math.sin(t), 26)
                     for t in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4))), (8, 8))

    # ---------- dấu đứng riêng (cap) + dấu tổ hợp (rộng 0, theo chữ thường) ----------
    SPACING = {'¨': 'dier', '¯': 'macron', 'ˆ': 'circ', 'ˇ': 'caron', '˘': 'breve', '˙': 'dot', '˚': 'ring', '˜': 'tilde', '˝': 'dblac'}
    for ch, m in SPACING.items():
        put(ch, M[m, True], (8, 8))
    put('¸', inter(CED, rect(-50, -100, 60, 0)), (8, 8)); put('˛', inter(OGO, rect(-50, -100, 60, 0)), (8, 8))
    COMBI = {'̀': M['grave', False], '́': M['acute', False], '̂': M['circ', False], '̃': M['tilde', False],
             '̄': M['macron', False], '̆': M['breve', False], '̇': M['dot', False], '̈': M['dier', False],
             '̉': M['hook', False], '̊': M['ring', False], '̋': M['dblac', False], '̌': M['caron', False],
             '̣': move(rect(-28, 0, 28, MT), 0, -33), '̦': COM, '̧': inter(CED, rect(-50, -100, 60, 0)), '̨': inter(OGO, rect(-50, -100, 60, 0))}
    for ch, p in COMBI.items():
        x0, _, x1, _ = p.bounds; w = x1 - x0
        d = mk(move(p, -x0), (0, 0)); d.body = (0, d.body[1], w, d.body[3]); d.sb = (-34 - w / 2, 34 - w / 2)   # tâm dấu ở x = −34 px (−85 u), rộng 0
        out[ch] = d
    return out
