#!/usr/bin/env python3
"""Trang review HTML: gõ thử (variable, kéo weight / cỡ chữ), đủ mọi ký tự theo từng weight, chữ ghép, .case.

    python3 tools/review.py            → proof/review.html (mở trực tiếp trong trình duyệt)
"""
import html, os, unicodedata
from fontTools.ttLib import TTFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', 'TUDO-Bold.ttf')); cmap = f.getBestCmap()
chars = [chr(u) for u in sorted(cmap) if u > 32 and u not in (0xA0, 0xAD)]
groups = [
    ('Chữ hoa', [c for c in chars if c.isupper() and len(unicodedata.normalize('NFD', c)) == 1]),
    ('Chữ thường', [c for c in chars if c.islower() and len(unicodedata.normalize('NFD', c)) == 1]),
    ('Số', [c for c in chars if c.isdigit()]),
    ('Tiếng Việt — hoa', [c for c in chars if c.isupper() and len(unicodedata.normalize('NFD', c)) > 1 and any(m in unicodedata.normalize('NFD', c) for m in '̛̣̀́̉̃̂̆') or c == 'Đ']),
    ('Tiếng Việt — thường', [c for c in chars if c.islower() and len(unicodedata.normalize('NFD', c)) > 1 and any(m in unicodedata.normalize('NFD', c) for m in '̛̣̀́̉̃̂̆') or c == 'đ']),
]
used = {c for _, g in groups for c in g}
groups.append(('Latin mở rộng', [c for c in chars if c.isalpha() and c not in used]))
used |= set(groups[-1][1])
groups.append(('Dấu câu · ký hiệu', [c for c in chars if c not in used and unicodedata.category(c) != 'Mn' and c not in '']))
groups.append(('Dấu tổ hợp (trên ◌)', ['◌' + c if False else c for c in chars if unicodedata.category(c) == 'Mn']))
WEIGHTS = [(400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'), (700, 'Bold')]

import base64, hashlib
def _b64(p): return 'data:font/woff2;base64,' + base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()
# nhúng font vào trang (mở file đơn lẻ / app / tải về vẫn đúng font, không bị cache bản cũ)
faces = ''.join(f'@font-face{{font-family:"TUDO {s}";src:url({_b64(f"fonts/woff2/TUDO-{s}.woff2")}) format("woff2")}}\n' for _, s in WEIGHTS)
faces += f'@font-face{{font-family:"TUDO VF";src:url({_b64("fonts/variable/TUDO[wght].woff2")}) format("woff2");font-weight:400 700}}\n'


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

SAMPLE = ('TUDO — Đìzai Studio\nTrăm năm trong cõi người ta, chữ tài chữ mệnh khéo là ghét nhau.\n'
          'TIẾNG VIỆT CÓ ĐỦ DẤU: HUYỀN, SẮC, HỎI, NGÃ, NẶNG. Ở ỞỢỖ Ư ỨỰỮ Ấ Ặ Ẳ Ỵ ỳ\n'
          'Phở bò Nam Định · Hẻm 42 · Đường Nguyễn Huệ · Ưu đãi 50% · 2026\n'
          'after Matt Butterfly softly · ATTENTION · HAMBURGEFONSTIV hamburgefonstiv')

page = f'''<!doctype html><html lang="vi"><meta charset="utf-8"><title>TUDO — review</title>
<style>{faces}
:root{{--w:700;--s:72px}}
*{{box-sizing:border-box}} body{{margin:0;font:14px/1.4 system-ui,sans-serif;color:#111;background:#fff}}
header{{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #ddd;padding:12px 24px;display:flex;gap:20px;align-items:center;flex-wrap:wrap}}
header b{{font-size:16px}} label{{display:flex;gap:8px;align-items:center;color:#555}} input[type=range]{{width:180px}}
.out{{font-variant-numeric:tabular-nums;min-width:3ch;color:#111}}
main{{padding:16px 24px 80px}}
textarea{{width:100%;min-height:260px;border:1px solid #ddd;border-radius:6px;padding:16px;font-family:"TUDO VF";
 font-weight:var(--w);font-variation-settings:"wght" var(--w);font-size:var(--s);line-height:1.15;resize:vertical;color:#000}}
.ws{{display:grid;grid-template-columns:110px 1fr;gap:4px 16px;align-items:baseline;margin:20px 0}}
.ws .l{{color:#888;font-size:12px}} .ws .t{{font-size:44px;line-height:1.15;white-space:nowrap;overflow:hidden}}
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
<header><b>TUDO v0.200</b>
<label>Weight <input id="w" type="range" min="400" max="700" step="1" value="700"><span class="out" id="wo">700</span></label>
<label>Cỡ <input id="s" type="range" min="16" max="240" value="72"><span class="out" id="so">72</span></label>
<span class="tabs" id="tabs">Bảng ký tự: {''.join(f'<button data-f="TUDO {s}"{" class=on" if w == 700 else ""}>{w}</button>' for w, s in WEIGHTS)}</span>
</header>
<main>
<h2>Gõ thử (font variable 400–700)</h2>
<textarea id="t" spellcheck="false">{html.escape(SAMPLE)}</textarea>
<h2>So weight (font tĩnh)</h2>
<div class="ws">{''.join(f'<div class="l">{w} {s}</div><div class="t" style="font-family:\'TUDO {s}\'" data-k>Hamburgefonstiv ĐÌZAI Sài Gòn ỨỚẶ ft &amp; 2026 @€</div>' for w, s in WEIGHTS)}</div>
<h2>locl Romania (cùng chuỗi Ş ş Ţ ţ gõ kiểu cũ)</h2>
<div class="ws"><div class="l">mặc định / tr</div><div class="t" lang="tr" style="font-family:'TUDO Bold'">ŞTIINŢĂ · ştiinţă · Türkçe şeker</div><div class="l">lang="ro"</div><div class="t" lang="ro" style="font-family:'TUDO Bold'">ŞTIINŢĂ · ştiinţă · Bucureşti, Timişoara</div></div>
<h2>Bảng ký tự <span id="fam">· 700 Bold</span></h2>
<div id="grid" style="--fam:'TUDO Bold'">
<div class="big">Rứa Ổn Đậm</div>
{extra}{grid}
</div>
</main>
<script>
const r=document.documentElement,w=document.getElementById('w'),s=document.getElementById('s');
w.oninput=()=>{{r.style.setProperty('--w',w.value);document.getElementById('wo').textContent=w.value}};
s.oninput=()=>{{r.style.setProperty('--s',s.value+'px');document.getElementById('so').textContent=s.value}};
document.querySelectorAll('[data-k]').forEach(e=>e.contentEditable=true);
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>{{
 document.querySelectorAll('#tabs button').forEach(x=>x.classList.remove('on'));b.classList.add('on');
 document.getElementById('grid').style.setProperty('--fam',"'"+b.dataset.f+"'");
 document.getElementById('fam').textContent='· '+b.textContent+' '+b.dataset.f.split(' ')[1]}});
</script></html>'''
open(os.path.join(ROOT, 'proof', 'review.html'), 'w').write(page)
print('→ proof/review.html', len(chars), 'ký tự')
