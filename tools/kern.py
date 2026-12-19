"""R16 kerning — đo khoảng trắng quang học giữa hai profile, so với cặp chuẩn.

Đơn vị u (UPM 1000). Mỗi glyph được cắt thành lát ngang dày STEP u; mỗi lát ghi mép mực trái / phải.
- Vùng đo: chữ thường + chữ thường → đường chân … x-height (0–520); các cặp khác → đường chân … chữ hoa (0–690).
- Khe của cặp theo lát = trắng phải chữ trước + trắng trái chữ sau. Khe bị chặn ở (khe nhỏ nhất + DEPTH),
  chỉ tính lát cả hai bên đều có mực (dấu chấm, phẩy không bị coi là "thưa" chỉ vì thấp). Vì chặn theo CẶP (không theo từng bên) nên kern chỉ bắt phần
  tương tác (AV, To, LT, P.), còn chênh lệch lề thẳng / tròn đã nằm trong R10.
- Khoảng trắng của cặp = trung bình khe theo lát. Cặp chuẩn: HH (vùng chữ hoa) / nn (vùng x).
- kern = −β × (đo − chuẩn): chỉ xoá MỘT PHẦN khoảng trắng thừa, β = 0.6 (cặp có nháy: 0.5). Con số đo từ 12 font
  display hẹp trên Google Fonts (Anton, Bebas Neue, Oswald, League Gothic, Fjalla One, Barlow / Saira / Sofia Sans
  Condensed …): trung vị β ở cặp chữ hoa 0.55–0.66, ở "A 0.31, ‘A 0.70.
- Chỉ giữ phần KÉO VÀO (âm), |kern| ≥ 10; làm tròn về phía rộng (bội số 5).
- R16e: kern cả chữ thường + chữ thường và số + số (trước đây bỏ); dấu câu .case (calt) có profile riêng.
- Bỏ cặp chữ thường đứng trước chữ hoa / số (aT, nY…): gần như không gặp trong văn bản.
- Chặn va chạm: khoảng cách mực nhỏ nhất (đo 2D, gồm cả dấu, râu, đuôi) sau kern ≥ 26 u (R16e) giữa thân chữ, ≥ 60 u nếu một bên là dấu.
- Kern tính trên chữ gốc (bỏ dấu), rồi áp cho mọi chữ có dấu cùng gốc; chặn va chạm tính lại trên từng chữ thật.
  Ơ Ư ơ ư là gốc riêng (râu đổi viền phải).
"""
import unicodedata
import pathops

STEP, DEPTH, MIN_K, GAP_MIN, GAP_MARK, MAX_K = 10, 60, 10, 26, 60, 120   # R16e: khe mực tối thiểu 36 → 26 u
BETA, BETA_Q = 0.6, 0.5
HORN_GAP = 20
FS_GAP = 20             # R16g
TT_OPEN = 15             # TT: kern dương, hai thanh cách 30 u            # ươ: râu ư chỉ cần không chạm ơ     # phần trắng thừa được xoá: chữ / dấu chấm phẩy · nháy (đo từ 12 font display hẹp)
PUNCT = set('.,:;…!?\'"‘’“”‚„-–—()[]{}/\\«»‹›')
X_ZONE, C_ZONE = (0, 520), (0, 690)
# R16h (designer 18/12: "UYỀN kerning chỗ này hơi kì", đồng ý khe 16 u): đầu tay chéo (Y V W T) cạnh chữ nét thẳng chỉ
# gần nhau ở MỘT góc trên đường chữ hoa, bên dưới là khoảng trống tam giác → sàn 26 u chặn kern (YE đo −15, khe góc
# 31 u → 0). Riêng các cặp này: thân chữ ↔ thân chữ cách tối thiểu TIP_GAP 16 u; mọi dấu (thường / thụt ss01) 26 u — để
# YỀ = YE và bật ss01 không nhảy (dấu 60 u làm YỀ Regular 0 trong khi YE −15).
TIP_GAP = 16
TIP = set('YVWT')
STRAIGHT_L = set('BDEFHIKLMNPRU')        # viền trái là nét đứng
STRAIGHT_R = set('HIJMNU')               # viền phải là nét đứng


def tip_pair(L, R):
    return (L in TIP and R in STRAIGHT_L) or (L in STRAIGHT_R and R in TIP)
Y0, Y1 = -320, 1000


def profile(path):
    """{y: (xmin, xmax)} theo lát STEP u."""
    out = {}
    for y in range(Y0, Y1, STEP):
        r = pathops.Path(); pen = r.getPen()
        pen.moveTo((-2000, y)); pen.lineTo((3000, y)); pen.lineTo((3000, y + STEP)); pen.lineTo((-2000, y + STEP)); pen.closePath()
        try:
            s = pathops.op(path, r, pathops.PathOp.INTERSECTION)
        except Exception:
            continue
        b = s.bounds
        if b and b[2] - b[0] > 0.5:
            out[y] = (b[0], b[2])
    return out


def base_of(ch):
    if ch.endswith('.ss01'): return base_of(ch[:-5])           # TC: bản thụt theo chữ gốc
    if len(ch) != 1: return ch
    d = unicodedata.normalize('NFD', ch)
    b = d[0]
    if '̛' in d: b = unicodedata.normalize('NFC', b + '̛')   # giữ râu
    if ch in 'ĐđďľťĽĿŀ': return ch                       # R17d: nêm nháy / chấm giữa đổi viền phải
    return b


def area(a, b, zone):
    ys = range(zone[0], zone[1], STEP)
    g = [(a['adv'] - a['pr'][y][1]) + b['pr'][y][0] for y in ys if y in a['pr'] and y in b['pr']]
    if len(g) < 4: return None
    cap = min(g) + DEPTH
    return sum(min(v, cap) for v in g) / len(g)


def need_gap(a, b, gap):
    """như need() nhưng một ngưỡng khoảng cách chung."""
    lim = None
    for y, (x0, x1) in a['pr'].items():
        for dy in range(-gap // STEP * STEP, gap // STEP * STEP + 1, STEP):
            q = b['pr'].get(y + dy)
            if q is None or abs(dy) >= gap: continue
            kmin = (gap * gap - dy * dy) ** 0.5 - ((a['adv'] - x1) + q[0])
            lim = kmin if lim is None else max(lim, kmin)
    return lim


def need(a, b, k, body=None):
    """kern nhỏ nhất (âm nhất) được phép để mọi chỗ mực cách nhau đủ: GAP_MIN giữa thân chữ, GAP_MARK nếu một bên
    là dấu (lát nằm trên x-height + 20 với chữ thường có dấu, trên đường chữ hoa với chữ hoa có dấu).
    Khoảng cách đo 2D gần đúng: so lát y của chữ trước với lát y ± dy của chữ sau."""
    lim = None
    for y, (x0, x1) in a['pr'].items():
        for dy in range(-GAP_MARK // STEP * STEP, GAP_MARK // STEP * STEP + 1, STEP):
            q = b['pr'].get(y + dy)
            if q is None: continue
            gap = GAP_MARK if (y >= a['mark'] or y + dy >= b['mark']) else GAP_MIN
            if body is not None:                            # R16h: thân ↔ thân 16 u; mọi dấu (thường / thụt) 26 u
                inmark = y >= min(a['mark'], a.get('tuck', 10 ** 6)) or y + dy >= min(b['mark'], b.get('tuck', 10 ** 6))
                gap = GAP_MIN if inmark else body
            if abs(dy) >= gap: continue
            h = (a['adv'] - x1) + q[0]                      # khe ngang khi chưa kern
            req = (gap * gap - dy * dy) ** 0.5
            kmin = req - h                                  # kern phải ≥ kmin
            lim = kmin if lim is None else max(lim, kmin)
    return lim


def is_lc(ch):
    return len(ch) == 1 and ch.islower()



def ss01_mark(path):
    """TC17 (designer 18/12: "kerning khi thụt chữ bị nhảy"): bản thụt — vùng dấu = từ đáy contour dấu thấp nhất (contour
    nằm trọn trên 300 u và không chạm chân) trở lên. Trước: cố định 440 → nửa trên thân (vai O, râu Ư) bị coi là dấu, ép
    khe 60 u → cặp ƯỢ giãn +35, ỢC mất kern."""
    # R16i (QA v0.301, S3 TŘ / TŔ / 6Ỷ +10): lòng chữ (contour nằm trong hộp một contour khác, vd lòng bụng R
    # đáy 340 u) không phải dấu — trước đây bị tính, cả nửa trên thân R thành "vùng dấu" khe 26 u thay vì 16 u.
    bbs = []
    for c in path.contours:
        b = pathops.Path(); pen = b.getPen()
        for op, pts in c.segments: getattr(pen, op)(*pts)
        if b.bounds: bbs.append(b.bounds)
    inside = lambda a, o: a is not o and o[0] <= a[0] and o[1] <= a[1] and a[2] <= o[2] and a[3] <= o[3]
    ys = [bb[1] for bb in bbs if bb[1] > 300 and not any(inside(bb, o) for o in bbs)]
    return (min(ys) - 1) if ys else 10 ** 6


def compute(glyphs):
    """glyphs: {char: (gname, path, adv)} — trả về (kern dict {(gL, gR): v}, thống kê)."""
    info = {c: dict(g=g, pr=profile(p), adv=a) for c, (g, p, a) in glyphs.items()}
    for c, d in info.items():
        accented = len(c) == 1 and len(unicodedata.normalize('NFD', c)) > 1 and c not in 'Đđ'
        d['mark'] = (540 if c.islower() else 700) if accented else 10 ** 6
        if c.endswith('.ss01'):
            d['mark'] = 10 ** 6                                     # TC17: dấu thụt nằm trong vùng chữ hoa → khe như nét chữ (GAP_MIN)
            d['tuck'] = ss01_mark(glyphs[c][1])                     # R16h: dấu thụt giữ 26 u, không xuống 16 u
    ref = {X_ZONE: area(info['n'], info['n'], X_ZONE) if 'n' in info else None,   # DS21: bản chỉ hoa không có n
           C_ZONE: area(info['H'], info['H'], C_ZONE)}
    pun = lambda c: c in PUNCT or (c.endswith('.case') and c[:-5] in PUNCT)     # R16e: dấu câu bản hoa (calt cạnh hoa / số)
    bases = sorted({base_of(c) for c in info if base_of(c) in info and (base_of(c).isalnum() or pun(base_of(c)))})
    base_k = {}
    for L in bases:
        for Rr in bases:
            zone = X_ZONE if (is_lc(L) and is_lc(Rr) and ref[X_ZONE] is not None) else C_ZONE
            if not (L.isalnum() or Rr.isalnum()): continue          # dấu câu + dấu câu: bỏ
            if is_lc(L) and len(Rr) == 1 and (Rr.isupper() or Rr.isdigit()): continue   # thường → hoa / số: hiếm gặp, bỏ
            if (L.endswith('.case') and is_lc(Rr)) or (Rr.endswith('.case') and is_lc(L)): continue  # .case chỉ cạnh hoa / số
            if L in ('E', 'Е') and Rr.isalnum(): continue                  # R16f (designer 13/12: "chữ sau E hơi sát"): E + chữ không kern
            # R16e (designer 13/12: "ko ke ka hơi xa", "QA lại kerning số"): thường + thường và số + số được kern như
            # mọi cặp (β 0.6) — 5 font tham chiếu (Inter Display, Bricolage, Instrument Sans, Work Sans, Outfit) đều kern
            # ko −10…−38, xo −13…−43, 74 −32…−95, 47 −18…−50, 41 −18…−52, 70 −9…−26.
            m = area(info[L], info[Rr], zone)
            if m is None: continue
            quote = L in '\'"‘’“”‚„' or Rr in '\'"‘’“”‚„'
            k = -(BETA_Q if quote else BETA) * (m - ref[zone])
            k = max(-MAX_K, k)
            if k > -MIN_K: continue
            base_k[(L, Rr)] = k
    # áp cho mọi chữ cùng gốc + chặn va chạm trên từng chữ thật
    groups = {}
    for c in info:
        b = base_of(c)
        if b in bases: groups.setdefault(b, []).append(c)
    rnd = lambda k: -(int(-k) // 5 * 5)                    # bội số 5, làm tròn về phía rộng
    cls, exc = {}, {}
    for (L, Rr), k in base_k.items():
        k0 = rnd(k)
        bg = TIP_GAP if tip_pair(L, Rr) else None
        lim = need(info[L], info[Rr], 0, bg)
        if lim is not None and k0 < lim: k0 = rnd(min(0, lim))
        if k0 > -MIN_K: continue
        cls[(L, Rr)] = k0
        for cl in groups[L]:
            for cr in groups[Rr]:
                if (cl, cr) == (L, Rr): continue
                lim = need(info[cl], info[cr], 0, bg)
                if lim is not None and k0 < lim:
                    exc[(info[cl]['g'], info[cr]['g'])] = rnd(min(0, lim))
    # R16b ươ / ƯƠ: râu không được đẩy chữ sau ra xa — khoảng thân ư → ơ bằng u → o (designer 13/12).
    # kern = advance u − advance ư (phần râu thò ra); chỉ nới lại nếu mực thật sự chạm (< HORN_GAP).
    for hu, u, ho in (('ư', 'u', 'ơ'), ('Ư', 'U', 'Ơ')):
        if hu not in groups or ho not in groups: continue
        k0 = rnd(info[u]['adv'] - info[hu]['adv'])
        cls[(hu, ho)] = k0
        for cl in groups[hu]:
            for cr in groups[ho]:
                a, b = dict(info[cl], mark=10 ** 6), dict(info[cr], mark=10 ** 6)
                lim = need_gap(a, b, HORN_GAP)
                if lim is not None and k0 < lim: exc[(a['g'], b['g'])] = rnd(min(0, lim))
    # R16d (designer 13/12: "kerning ư ơ với chữ sau hơi xa — giữ như u và o"): chữ có râu + mọi chữ sau
    # = kern của chữ gốc (u / o / U / O) + (advance gốc − advance chữ râu), tức khoảng thân → chữ sau bằng u / o.
    # Chỉ nới lại khi mực (râu, dấu) cách nhau < HORN_GAP (như R16b ươ).
    for hu, u in (('ư', 'u'), ('ơ', 'o'), ('Ư', 'U'), ('Ơ', 'O')):
        if hu not in groups or u not in info: continue
        dadv = info[u]['adv'] - info[hu]['adv']
        for Rr in bases:
            if (hu, Rr) in (('ư', 'ơ'), ('Ư', 'Ơ')): continue          # R16b giữ riêng
            if not (Rr.isalnum() or pun(Rr)): continue
            k0 = rnd(cls.get((u, Rr), 0) + dadv)
            lim = need_gap(dict(info[hu], mark=10 ** 6), dict(info[Rr], mark=10 ** 6), HORN_GAP)
            if lim is not None and k0 < lim: k0 = rnd(min(0, lim))
            if k0 == 0: cls.pop((hu, Rr), None); continue
            cls[(hu, Rr)] = k0
            for cl in groups[hu]:
                for cr in groups[Rr]:
                    if (cl, cr) == (hu, Rr): continue
                    lim = need_gap(dict(info[cl], mark=10 ** 6), dict(info[cr], mark=10 ** 6), HORN_GAP)
                    if lim is not None and k0 < lim: exc[(info[cl]['g'], info[cr]['g'])] = rnd(min(0, lim))
    # R16g (designer 14/12: "kerning fs phải giống fa"): f + s = f + a (cùng giá trị). Ở 600/700 khe mực fs khi đó
    # ~23 < GAP_MIN → riêng cặp này dùng sàn FS_GAP 20 (vẫn không chạm)
    for L, Rr, ref_r in (('f', 's', 'a'), ('f', 'd', 'a')):        # R16g: fs, fd = fa
        if L not in groups or Rr not in groups: continue
        k0 = cls.get((L, ref_r), 0)
        lim = need_gap(info[L], info[Rr], FS_GAP)
        if lim is not None and k0 < lim: k0 = rnd(min(0, lim))
        cls.pop((L, Rr), None)
        if k0: cls[(L, Rr)] = k0
        for cl in groups[L]:
            for cr in groups[Rr]:
                exc.pop((info[cl]['g'], info[cr]['g']), None)
                if (cl, cr) == (L, Rr): continue
                lim = need(info[cl], info[cr], 0) if (info[cl]['mark'] < 10 ** 6 or info[cr]['mark'] < 10 ** 6) \
                    else need_gap(info[cl], info[cr], FS_GAP)
                if lim is not None and k0 < lim: exc[(info[cl]['g'], info[cr]['g'])] = rnd(min(0, lim))
    # R16c TT (designer 13/12): hai thanh T chỉ cách 15 u (lề T 3 px) → nới thêm TT_OPEN để hai thanh không dính
    if 'T' in groups: cls[('T', 'T')] = TT_OPEN
    gl = {b: [info[c]['g'] for c in cs] for b, cs in groups.items()}
    st = dict(base={f'{L}{R}': v for (L, R), v in sorted(cls.items(), key=lambda x: x[1])},
              base_pairs=len(cls), exceptions=len(exc), ref=ref)
    return (cls, exc, gl), st


def fea(kern, ligs=()):
    """kern theo lớp chữ gốc; cặp ngoại lệ (bị chặn va chạm vì dấu / râu) viết trước, dạng glyph–glyph.
    R16h (designer 14/12: "affsfafd" — ff + s chưa kern): chữ ghép x_y kern bên phải như y, bên trái như x
    (cặp glyph–lớp, viết trước cặp lớp–lớp)."""
    cls, exc, gl = kern
    used = sorted({L for L, _ in cls} | {R for _, R in cls})
    name = {b: 'k%d' % i for i, b in enumerate(used)}
    out = [f'@{name[b]} = [{" ".join(gl[b])}];' for b in used]
    out.append('feature kern {')
    out += [f'  pos {a} {b} {v};' for (a, b), v in sorted(exc.items())]
    for lg in ligs:
        x, y = lg.split('_')
        out += [f'  pos {lg} @{name[R]} {v};' for (L, R), v in sorted(cls.items()) if L == y and v]
        out += [f'  pos @{name[L]} {lg} {v};' for (L, R), v in sorted(cls.items()) if R == x and v]
    out += [f'  pos @{name[L]} @{name[R]} {v};' for (L, R), v in sorted(cls.items())]
    out.append('} kern;')
    return '\n'.join(out) + '\n'
