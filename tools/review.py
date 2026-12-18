#!/usr/bin/env python3
"""Trang review HTML chung cho ZenDS + ZenDS Rounded (Display bỏ 18/12): gõ thử (variable, kéo weight / cỡ chữ), đủ mọi ký tự theo từng weight, chữ ghép, .case.

    python3 tools/review.py            → proof/review.html (mở trực tiếp trong trình duyệt)
"""
import html, os, unicodedata
from fontTools.ttLib import TTFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAMS = [('ZenDS', 'ZenDS'), ('ZenDSRounded', 'ZenDS Rounded')]   # 18/12: bỏ Display (designer)   # RD: thêm Rounded
f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', 'ZenDS-Bold.ttf')); cmap = f.getBestCmap()
chars = [chr(u) for u in sorted(cmap) if u > 32 and u not in (0xA0, 0xAD)]
cyr = [c for c in chars if 0x400 <= ord(c) < 0x530]
chars = [c for c in chars if c not in cyr]
groups = [
    ('Chữ hoa', [c for c in chars if c.isupper() and len(unicodedata.normalize('NFD', c)) == 1]),
    ('Chữ thường', [c for c in chars if c.islower() and len(unicodedata.normalize('NFD', c)) == 1]),
    ('Số', [c for c in chars if c.isdigit()]),
    ('Tiếng Việt — hoa', [c for c in chars if c.isupper() and len(unicodedata.normalize('NFD', c)) > 1 and any(m in unicodedata.normalize('NFD', c) for m in '̛̣̀́̉̃̂̆') or c == 'Đ']),
    ('Tiếng Việt — thường', [c for c in chars if c.islower() and len(unicodedata.normalize('NFD', c)) > 1 and any(m in unicodedata.normalize('NFD', c) for m in '̛̣̀́̉̃̂̆') or c == 'đ']),
]
used = {c for _, g in groups for c in g}
groups.append(('Cyrillic (R24, dựng thử)', cyr))
used |= set(cyr)
groups.append(('Latin mở rộng', [c for c in chars if c.isalpha() and c not in used]))
used |= set(groups[-1][1])
groups.append(('Dấu câu · ký hiệu', [c for c in chars if c not in used and unicodedata.category(c) != 'Mn' and c not in '']))
groups.append(('Dấu tổ hợp (trên ◌)', ['◌' + c if False else c for c in chars if unicodedata.category(c) == 'Mn']))
WEIGHTS = [(400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'), (700, 'Bold')]

import base64, hashlib
def _b64(p): return 'data:font/woff2;base64,' + base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()
# nhúng font vào trang (mở file đơn lẻ / app / tải về vẫn đúng font, không bị cache bản cũ)
faces = ''.join(f'@font-face{{font-family:"{fn} {s}";src:url({_b64(f"fonts/woff2/{ps}-{s}.woff2")}) format("woff2")}}\n'
                for ps, fn in FAMS for _, s in WEIGHTS)
# IT8: ô gõ thử dùng file variable gộp {PS}[slnt,wght] — thanh Weight + thanh Nghiêng điều khiển thẳng hai trục
faces += ''.join(f'@font-face{{font-family:"{fn} VF";src:url({_b64(f"fonts/variable/{ps}[slnt,wght].woff2")}) format("woff2");font-weight:400 700}}\n'
                 for ps, fn in FAMS)
# IT: bản nghiêng (ZenDS, ZenDS Rounded) cùng tên family, font-style italic — nút "Italic" ở thanh trên
ITF = [(ps, fn) for ps, fn in FAMS if ps in ('ZenDS', 'ZenDSRounded')]
_its = lambda s: 'Italic' if s == 'Regular' else s + 'Italic'
faces += ''.join(f'@font-face{{font-family:"{fn} {s}";font-style:italic;src:url({_b64(f"fonts/woff2/{ps}-{_its(s)}.woff2")}) format("woff2")}}\n'
                 for ps, fn in ITF for _, s in WEIGHTS)


def cells(cs):
    out = []
    for c in cs:
        show = (' ' + c) if unicodedata.category(c) == 'Mn' else c
        out.append(f'<div class="c" title="U+{ord(c):04X} {html.escape(unicodedata.name(c, ""))}"><span>{html.escape(show)}</span><i>{ord(c):04X}</i></div>')
    return ''.join(out)


grid = ''
for name, cs in groups:
    grid += f'<h3>{name} <small>{len(cs)}</small></h3><div class="g">{cells(cs)}</div>'

extra = ('<h3>Chữ ghép · bản chữ hoa · logo</h3><div class="row">'
         '<span>ft tt tf</span><span style="font-feature-settings:\'dlig\'">TT</span>'
         '<span>(a) [b] {c} -x- «d» ¡e! ¿f?</span><span>(A) [B] {C} -X- «D» ¡E! ¿F?</span>'
         '<span> <span style="font-feature-settings:\'case\'"></span> </span></div>')

SAMPLE = ('ZenDS — Đìzai Studio\nTrăm năm trong cõi người ta, chữ tài chữ mệnh khéo là ghét nhau.\n'
          'TIẾNG VIỆT CÓ ĐỦ DẤU: HUYỀN, SẮC, HỎI, NGÃ, NẶNG. Ở ỞỢỖ Ư ỨỰỮ Ấ Ặ Ẳ Ỵ ỳ\n'
          'Phở bò Nam Định · Hẻm 47 · Đường Nguyễn Huệ · Ưu đãi 70% · 1974–2026\n'
          'BAKERY koke kaka · after Matt Butterfly · HAMBURGEFONSTIV hamburgefonstiv\n'
          'Съешь же ещё этих мягких французских булок · СЪЕШЬ ЖЕ ЕЩЁ ЭТИХ МЯГКИХ ФРАНЦУЗСКИХ БУЛОК')
CMP = 'ẤẦẨẪẬ ẮẰẲẴẶ ỂỄ Ở Ừ ấầẩẫậ ắằẳẵặ ểễ ở ừ ỹ ţşç ąęųį'
KERN = ['BA BAKERY BÁ', 'ko ke ka kc kq ks · xo vo yo', '1974 · 47 · 41 · 70 · 07 · 76 · 17 · 11', '7. 7, 1. .1 · -7 -1 (1) (4) 7/4 · 77,4%']
F0 = FAMS[0][1]


def fam_rows(txt, size=44):
    return ''.join(f'<div class="l">{fn}<br>{w} {st}</div><div class="t" style="font-family:\'{fn} {st}\';font-size:{size}px" data-k>{html.escape(txt)}</div>'
                   for w, st in WEIGHTS for _, fn in FAMS)


page = f"""<!doctype html><html lang="vi"><meta charset="utf-8"><title>ZenDS · ZenDS Rounded — review</title><meta name="claude:search" content="Trang thử chữ cho hai family ZenDS và ZenDS Rounded. Gõ thử với font variable, kéo weight 400–700 và cỡ chữ, so bộ dấu tiếng Việt, kerning, các weight và bảng đủ ký tự. Kiểu type specimen, nền trắng chữ đen."><meta name="viewport" content="width=device-width,initial-scale=1">
<style>{faces}
:root{{--w:700;--s:72px;--sl:0;--F:'{F0}'}}
*{{box-sizing:border-box;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;text-rendering:geometricPrecision;font-kerning:normal}} body{{margin:0;font:14px/1.4 system-ui,sans-serif;color:#111;background:#fff;font-synthesis:none}} header,h2,h3,.l{{font-style:normal}}
header{{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #ddd;padding:12px 24px;display:flex;gap:20px;align-items:center;flex-wrap:wrap}}
header b{{font-size:16px}} label{{display:flex;gap:8px;align-items:center;color:#555}} input[type=range]{{width:180px}}
.out{{font-variant-numeric:tabular-nums;min-width:3ch;color:#111}}
main{{padding:16px 24px 80px}}
textarea{{font-style:normal;font-feature-settings:inherit;width:100%;min-height:260px;border:1px solid #ddd;border-radius:6px;padding:16px;
 font-weight:var(--w);font-variation-settings:"wght" var(--w),"slnt" calc(var(--sl) * -1);font-size:var(--s);line-height:1.15;resize:vertical;color:#000}}
.ws{{display:grid;grid-template-columns:130px 1fr;gap:4px 16px;align-items:baseline;margin:20px 0}}
.ws .l{{color:#888;font-size:12px;line-height:1.2}} .ws .t{{font-size:44px;line-height:1.2;white-space:nowrap;overflow:hidden}}
h2{{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#888;margin:36px 0 8px}}
h3{{font-size:13px;color:#555;margin:22px 0 6px}} h3 small{{color:#aaa;font-weight:400}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));border-left:1px solid #eee;border-top:1px solid #eee}}
.c{{border-right:1px solid #eee;border-bottom:1px solid #eee;height:84px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}}
.c span{{font-family:var(--fam);font-size:44px;line-height:1}} .c i{{position:absolute;bottom:2px;right:4px;font:9px monospace;color:#bbb;font-style:normal}}
.c:hover{{background:#f4f4f4}}
.row{{display:flex;gap:40px;flex-wrap:wrap;font-family:var(--fam);font-size:44px}}
.tabs button{{border:1px solid #ccc;background:#fff;padding:4px 10px;border-radius:4px;cursor:pointer}} .tabs button.on{{background:#111;color:#fff;border-color:#111}}
.big{{font-family:var(--fam);font-size:220px;line-height:1.1;margin:10px 0}}
</style>
<header><b>ZenDS v0.300</b>
<span class="tabs" id="fams">Family: {''.join(f'<button data-v="{fn}"{" class=on" if fn == F0 else ""}>{fn}</button>' for _, fn in FAMS)}</span>
<label>Weight <input id="w" type="range" min="400" max="700" step="1" value="700"><span class="out" id="wo">700</span></label>
<label title="IT8: trục slnt của file variable gộp (0 = thẳng, 10 = Italic)">Nghiêng <input id="sl" type="range" min="0" max="10" step="0.1" value="0" style="width:120px"><span class="out" id="slo">0°</span></label>
<label>Cỡ <input id="s" type="range" min="16" max="240" value="72"><span class="out" id="so">72</span></label>
<label title="TC: thụt chữ hoa có dấu (ZenDS, ZenDS Rounded)"><input id="ss" type="checkbox"> ss01 thụt hoa có dấu</label>
<label title="IT: oblique 10° (ZenDS, ZenDS Rounded)"><input id="it" type="checkbox"> Italic</label>
<span class="tabs" id="tabs">Bảng ký tự: {''.join(f'<button data-v="{s}"{" class=on" if w == 700 else ""}>{w}</button>' for w, s in WEIGHTS)}</span>
</header>
<main>
<h2>Gõ thử (file variable gộp [slnt,wght]: weight 400–700 × nghiêng 0–10°, family đang chọn)</h2>
<textarea id="t" spellcheck="false">{html.escape(SAMPLE)}</textarea>
<h2>So bộ dấu — ZenDS · ZenDS Rounded</h2>
<div class="ws">{fam_rows(CMP)}</div>
<h2>Kerning (R16e) — BA · k + tròn · số</h2>
<div class="ws">{''.join(f'<div class="l">{fn} Bold</div><div class="t" style="font-family:\'{fn} Bold\'" data-k>{html.escape(k)}</div>' for k in KERN for _, fn in FAMS)}</div>
<h2>So weight (font tĩnh)</h2>
<div class="ws">{fam_rows('Hamburgefonstiv ĐÌZAI Sài Gòn ỨỚẶ ft & 2026 @€')}</div>
<h2>locl Romania (cùng chuỗi Ş ş Ţ ţ gõ kiểu cũ)</h2>
<div class="ws">{''.join(f'<div class="l">{fn}<br>mặc định / tr</div><div class="t" lang="tr" style="font-family:\'{fn} Bold\'">ŞTIINŢĂ · ştiinţă · Türkçe şeker</div><div class="l">{fn}<br>lang="ro"</div><div class="t" lang="ro" style="font-family:\'{fn} Bold\'">ŞTIINŢĂ · ştiinţă · Bucureşti</div>' for _, fn in FAMS)}</div>
<h2>locl Bulgaria (cùng chuỗi, lang="ru" / lang="bg")</h2>
<div class="ws">{''.join(f'<div class="l">{fn}<br>{lg}</div><div class="t" lang="{lg}" style="font-family:\'{fn} Bold\'">и й ѝ п т ш щ ц л ж к д · ЛД · Жълтата дюля беше щастлива, че пухът</div>' for _, fn in FAMS for lg in ('ru', 'bg'))}</div>
<h2>Bảng ký tự <span id="fam"></span></h2>
<div id="grid">
<div class="big">Rứa Ổn Đậm 1974</div>
{extra}{grid}
</div>
</main>
<script>
const sl=document.getElementById('sl');
function slant(v){{sl.value=v;document.documentElement.style.setProperty('--sl',v);document.getElementById('slo').textContent=(+v).toFixed(1).replace('.0','')+'°'}}
sl.oninput=()=>slant(sl.value);
document.getElementById("it").onchange=e=>{{document.body.style.fontStyle=e.target.checked?"italic":"";slant(e.target.checked?10:0)}};
document.getElementById("ss").onchange=e=>{{document.body.style.fontFeatureSettings=e.target.checked?"'ss01'":""}};
const r=document.documentElement,w=document.getElementById('w'),s=document.getElementById('s');
let F='{F0}',ST='Bold';
function apply(){{document.getElementById('t').style.fontFamily="'"+F+" VF'";
 document.getElementById('grid').style.setProperty('--fam',"'"+F+" "+ST+"'");
 document.getElementById('fam').textContent='· '+F+' '+ST}}
w.oninput=()=>{{r.style.setProperty('--w',w.value);document.getElementById('wo').textContent=w.value}};
s.oninput=()=>{{r.style.setProperty('--s',s.value+'px');document.getElementById('so').textContent=s.value}};
document.querySelectorAll('[data-k]').forEach(e=>e.contentEditable=true);
function tabs(id,set){{document.querySelectorAll('#'+id+' button').forEach(b=>b.onclick=()=>{{
 document.querySelectorAll('#'+id+' button').forEach(x=>x.classList.remove('on'));b.classList.add('on');set(b.dataset.v);apply()}})}}
tabs('fams',v=>F=v);tabs('tabs',v=>ST=v);apply();
</script></html>"""
open(os.path.join(ROOT, 'proof', 'review.html'), 'w').write(page)
print('→ proof/review.html', len(chars), 'ký tự')
