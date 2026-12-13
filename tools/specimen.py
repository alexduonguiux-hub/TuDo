#!/usr/bin/env python3
"""Specimen HTML + ảnh PNG (Chromium) từ fonts/woff2/TUDO-Regular.woff2 → proof/"""
import os, subprocess, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
f = TTFont(os.path.join(ROOT, 'fonts', 'ttf', 'TUDO-Regular.ttf')); cmap = f.getBestCmap()
chars = ''.join(chr(u) for u in sorted(cmap) if u > 32)
up = ''.join(c for c in chars if c.isupper()); lo = ''.join(c for c in chars if c.islower()); other = ''.join(c for c in chars if not c.isalpha())
html = f'''<!doctype html><meta charset="utf-8"><title>TUDO specimen</title>
<style>@font-face{{font-family:TUDO;src:url(../fonts/woff2/TUDO-Regular.woff2) format("woff2")}}
body{{margin:40px;background:#fff;color:#000;font-family:system-ui,sans-serif}}
.t{{font-family:TUDO;line-height:1.15;word-break:break-all}} h2{{font:600 13px system-ui;color:#888;margin:28px 0 8px;letter-spacing:.06em;text-transform:uppercase}}
.big{{font-size:160px}} .m{{font-size:72px}} .s{{font-size:40px}}</style>
<h2>TUDO v0.100 · Regular</h2><div class="t big">TUDO Sài Gòn</div>
<h2>Chữ hoa</h2><div class="t m">{up}</div>
<h2>Chữ thường</h2><div class="t m">{lo}</div>
<h2>Số · dấu câu</h2><div class="t m">{other}</div>
<h2>Văn bản</h2><div class="t s">TIẾNG VIỆT CÓ ĐỦ DẤU: HUYỀN, SẮC, HỎI, NGÃ, NẶNG.<br>Trăm năm trong cõi người ta, chữ tài chữ mệnh khéo là ghét nhau.<br>Phở bò Nam Định · Hẻm 42 · Đường Nguyễn Huệ · Ưu đãi 50%<br>after · Matt · Butterfly · softly · đỗ đạt · ĐÀ ĐẠT</div>
<h2>Dấu câu theo chữ thường / chữ hoa (calt tự đổi)</h2><div class="t s">(ghi chú): x; [a] «b» a-b · (GHI CHÚ): X; [A] «B» A-B · 10:30 · A@B</div>
<h2>Nhịp chữ</h2><div class="t s">HHOHHOOHOO nnonnoonoo HAHBHCHDHEHFHGHH nanbncndnenfngnh</div>'''
open(os.path.join(ROOT, 'proof', 'specimen.html'), 'w').write(html)
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1600,height:900}},deviceScaleFactor:{sys.argv[1] if len(sys.argv)>1 else 1}}});
await p.goto('file://{ROOT}/proof/specimen.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{ROOT}/proof/specimen.png',fullPage:true}});await b.close();}})();'''
subprocess.run(['node', '-e', js], check=True, cwd='/tmp')
print('→ proof/specimen.html, proof/specimen.png')
