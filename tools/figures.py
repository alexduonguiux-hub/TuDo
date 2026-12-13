"""R25 — chữ nhỏ + Enclosed Alphanumerics + Number Forms + Superscripts and Subscripts.

Không thu nhỏ thẳng chữ thường (nét sẽ mảnh theo tỉ lệ). Mọi chữ nhỏ = chữ dựng lại ở bảng nét DÀY HƠN (thân × HEAVY)
rồi thu theo tỉ lệ → nét chữ nhỏ = HEAVY × SC × thân (0,69 thân ở SC 0,6). Hình dựng không đổi: chỉ bảng nét khác.
Toạ độ px, y xuống: 0 = cap, 276 = chân.
"""
import construct as C

HEAVY = 1.15            # thân của bản nguồn = 1,15 × thân weight
SC = 0.60               # chữ nhỏ (superior / inferior / tử / mẫu): cao 0,6 cap
SC2 = 0.50              # nội dung hai chữ số trong vòng, vòng đôi
SCP = 0.70              # chuỗi trong ngoặc / có chấm: (1) 1. (a)
SUP_BASE = SC * 276     # chân chữ nhỏ superior: đỉnh số nhỏ = cap
INF_BASE = 276 + 55     # chân chữ nhỏ inferior: thấp hơn chân 55 px
MID = 138               # tâm cap

SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789'))
SUP.update({'⁺': '+', '⁻': '-', '⁼': '=', '⁽': '(', '⁾': ')', 'ⁱ': 'i', 'ⁿ': 'n'})
INF = dict(zip('₀₁₂₃₄₅₆₇₈₉', '0123456789'))
INF.update({'₊': '+', '₋': '-', '₌': '=', '₍': '(', '₎': ')', 'ₐ': 'a', 'ₑ': 'e', 'ₒ': 'o', 'ₓ': 'x',
            'ₕ': 'h', 'ₖ': 'k', 'ₗ': 'l', 'ₘ': 'm', 'ₙ': 'n', 'ₚ': 'p', 'ₛ': 's', 'ₜ': 't'})
FRAC = {'¼': ('1', '4'), '½': ('1', '2'), '¾': ('3', '4'), '⅐': ('1', '7'), '⅑': ('1', '9'), '⅒': ('1', '10'),
        '⅓': ('1', '3'), '⅔': ('2', '3'), '⅕': ('1', '5'), '⅖': ('2', '5'), '⅗': ('3', '5'), '⅘': ('4', '5'),
        '⅙': ('1', '6'), '⅚': ('5', '6'), '⅛': ('1', '8'), '⅜': ('3', '8'), '⅝': ('5', '8'), '⅞': ('7', '8'),
        '⅟': ('1', ''), '↉': ('0', '3')}
ROMAN = {'Ⅰ': 'I', 'Ⅱ': 'II', 'Ⅲ': 'III', 'Ⅳ': 'IV', 'Ⅴ': 'V', 'Ⅵ': 'VI', 'Ⅶ': 'VII', 'Ⅷ': 'VIII', 'Ⅸ': 'IX',
         'Ⅹ': 'X', 'Ⅺ': 'XI', 'Ⅻ': 'XII', 'Ⅼ': 'L', 'Ⅽ': 'C', 'Ⅾ': 'D', 'Ⅿ': 'M'}
ROMAN.update({chr(ord(k) + 0x10): v.lower() for k, v in list(ROMAN.items())})
ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def chars():
    """mọi ký tự R25 (cho build / kern / review)"""
    s = set(SUP) | set(INF) | set(FRAC) | set(ROMAN) | set('ªº⁄Ↄↄ')
    s |= {chr(c) for c in range(0x2460, 0x2500)}
    return s


def build(P, G, H, Glyph):
    """P: bảng nét weight; G: glyph weight; H: glyph bản nguồn nét dày. → {ký tự: Glyph}"""
    U, D, X = C.U, C.D, C.X
    sh = C._shift
    R = lambda x0, y0, x1, y1: C.path(C.rect(x0, y0, x1, y1))
    out = {}

    def scale(p, s, yb, cy=None):
        """thu s: theo chân (đưa chân 276 về yb) hoặc quanh tâm cy"""
        if cy is not None: return C._xf(p, a=s, d=s, f=cy - s * cy)
        return C._xf(p, a=s, d=s, f=yb - s * 276)

    def small(ch, s, yb, pad=2):
        g = H[ch]
        return Glyph(scale(g.path, s, yb), (g.body[0] * s, g.body[1] * s), (g.sb[0] * s + pad, g.sb[1] * s + pad))

    def run(text, s, yb=None, cy=None, src=None):
        """chuỗi chữ nguồn ghép theo advance (lề × s), thu s → (path, x1 cuối mực)"""
        src = src or H; x = 0; parts = []
        for i, ch in enumerate(text):
            g = src[ch]; l, r = g.sb
            if i: x += l
            parts.append(sh(g.path, x - g.body[0], 0))
            x += g.body[1] - g.body[0] + r
        p = U(*parts)
        return scale(p, s, yb, cy)

    def centered(p, cx, cy):
        b = p.bounds; return sh(p, cx - (b[0] + b[2]) / 2, cy - (b[1] + b[3]) / 2)

    # --- superior / inferior (U+2070…, ¹²³) ---
    for ch, src in SUP.items(): out[ch] = small(src, SC, SUP_BASE)
    for ch, src in INF.items(): out[ch] = small(src, SC, INF_BASE)
    # ª º: a / o nhỏ + gạch dưới dày B nguồn × SC, cách chân chữ nhỏ 14
    for ch, src in (('ª', 'a'), ('º', 'o')):
        g = small(src, SC, SUP_BASE); b = g.path.bounds; t = SC * HEAVY * P.B
        out[ch] = Glyph(U(g.path, R(b[0], SUP_BASE + 14, b[2], SUP_BASE + 14 + t)), None, g.sb)

    # --- phân số: tử (superior) / gạch phân số / mẫu (số nhỏ trên chân) ---
    sl = G['/']; slw = sl.body[1] - sl.body[0]
    out['⁄'] = Glyph(sl.path, sl.body, (-30, -30))
    for ch, (n, d) in FRAC.items():
        num = run(n, SC, SUP_BASE); nb = num.bounds
        xs = nb[2] - 30                                       # gạch bắt đầu chồng 30 dưới tử
        parts = [num, sh(sl.path, xs - sl.body[0], 0)]
        if d:
            den = run(d, SC, 276); db = den.bounds
            parts.append(sh(den, xs + slw - 30 - db[0], 0))
        out[ch] = Glyph(U(*parts), None, (5, 5))

    # --- số La Mã: ghép chữ hoa / thường theo advance (lề thật của weight) ---
    for ch, txt in ROMAN.items():
        p = run(txt, 1.0, 276, src=G)
        out[ch] = Glyph(p, None, (G[txt[0]].sb[0], G[txt[-1]].sb[1]))
    out['Ↄ'] = Glyph(C._xf(G['C'].path, a=-1, e=0), None, G['C'].sb[::-1])
    out['ↄ'] = Glyph(C._xf(G['c'].path, a=-1, e=0), None, G['c'].sb[::-1])

    # --- Enclosed Alphanumerics ---
    Dm = 306; cx = Dm / 2; ty = MID - Dm / 2
    tr = SC * HEAVY * P.V * 0.85                               # nét vòng ≈ nét chữ trong vòng
    disc = lambda d: C.path(C.ellipse(cx - d / 2, MID - d / 2, cx + d / 2, MID + d / 2, 0.5523, 0.5523))   # R25: vòng tròn thật κ 0.5523
    ring = X(disc(Dm), disc(Dm - 2 * tr))

    def centered_x(p):
        b = p.bounds; return sh(p, cx - (b[0] + b[2]) / 2, 0)

    def content(text, lower=False):
        """chữ / số trong vòng: một ký tự thu SC, hai ký tự SC2; tâm hộp cap (hoa, số) / hộp 0…347 (thường)"""
        s = SC if len(text) == 1 else SC2
        if lower: return centered_x(sh(run(text, s, cy=173.5), 0, MID - 173.5))
        return centered_x(sh(run(text, s, s * 276), 0, MID - s * 276 / 2))

    def put(ch, p): out[ch] = Glyph(p, (0, Dm), (8, 8))

    nums = [str(i) for i in range(1, 21)]
    for i, t in enumerate(nums): put(chr(0x2460 + i), U(ring, content(t)))                   # ①…⑳
    put('⓪', U(ring, content('0')))
    for i, t in enumerate(ABC): put(chr(0x24B6 + i), U(ring, content(t)))                    # Ⓐ…Ⓩ
    for i, t in enumerate(ABC.lower()): put(chr(0x24D0 + i), U(ring, content(t, True)))      # ⓐ…ⓩ
    for i, t in enumerate(nums[10:]): put(chr(0x24EB + i), D(disc(Dm), content(t)))          # ⓫…⓴
    put('⓿', D(disc(Dm), content('0')))
    gap = tr * 0.9; inner = X(disc(Dm - 2 * tr - 2 * gap), disc(Dm - 4 * tr - 2 * gap))
    for i, t in enumerate(nums[:10]):                                                         # ⓵…⓾
        s = 0.46 if len(t) == 1 else 0.40
        c = run(t, s, s * 276); b = c.bounds
        c = sh(c, cx - (b[0] + b[2]) / 2, MID - s * 276 / 2)
        put(chr(0x24F5 + i), U(ring, inner, c))
    # ngoặc / chấm: cả chuỗi nguồn thu SCP quanh tâm cap
    def wide(ch, text):
        p = run(text, SCP, cy=MID); b = p.bounds
        out[ch] = Glyph(sh(p, -b[0], 0), None, (8, 8))
    for i, t in enumerate(nums): wide(chr(0x2474 + i), '(' + t + ')')                         # ⑴…⒇
    for i, t in enumerate(nums): wide(chr(0x2488 + i), t + '.')                               # ⒈…⒛
    for i, t in enumerate(ABC.lower()): wide(chr(0x249C + i), '(' + t + ')')                  # ⒜…⒵
    return out
