"""R26e: đóng ba gói phát hành từ fonts/ (chạy sau build + QA).

  proof/dist/ZenDS-v{VER}-Studio.zip  — bản đầy đủ nội bộ Đìzai Studio: hai họ × otf / ttf / woff2 / mọi file variable,
                                        review.html, LICENSE.txt (all rights reserved)
  proof/dist/ZenDS-v{VER}.zip         — bản bán: hai họ × otf / ttf / woff2 + variable [slnt,wght]; name ID 13 đổi sang
                                        "licensed under the Đìzai Studio EULA"; EULA.txt
  proof/dist/ZenDS-v{VER}-Trial.zip   — bản dùng thử: chỉ Regular (không nghiêng), otf + ttf, đổi tên họ "… Trial"
                                        (PS …Trial-Regular) để không trùng bản mua; TRIAL-LICENSE.txt
"""
import io, os, sys, zipfile
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, 'fonts')
VER = '1.000'
FAMS = [('ZenDS', 'ZenDS'), ('ZenDSRounded', 'ZenDS Rounded')]
STYLES = ['Regular', 'Italic', 'Medium', 'MediumItalic', 'SemiBold', 'SemiBoldItalic', 'Bold', 'BoldItalic']
SALE_LIC = ('© 2026 Đìzai Studio. All rights reserved. This font software is licensed under the Đìzai Studio EULA '
            '(EULA.txt): one-time purchase, all uses, unlimited users, free updates. Licensing: hello@dizai.studio')
TRIAL_LIC = ('© 2026 Đìzai Studio. All rights reserved. Trial font: free for personal, non-commercial use only '
             '(TRIAL-LICENSE.txt). Commercial licence: hello@dizai.studio')

INSTALL = {
 'full': """Cài đặt / Installation
- Máy tính: cài MỘT file variable/{ps}[slnt,wght].ttf cho mỗi họ — kéo được weight 400–700 và nghiêng (Italic).
  Hoặc cài cả bộ otf/ (hoặc ttf/) nếu cần font tĩnh. Không cài cả hai cùng lúc (app sẽ thấy trùng tên).
- Web: dùng .woff2 — file variable: font-weight: 400 700; font-style: oblique 0deg 10deg.
- Desktop: install ONE variable file variable/{ps}[slnt,wght].ttf per family (weight 400–700 + italic slant),
  or the static otf/ (or ttf/) set instead. Do not install both at once.
- Web: use the .woff2 files.
""",
 'trial': """Cài đặt / Installation
- Cài file otf/ (hoặc ttf/). Font hiện tên "ZenDS Trial" / "ZenDS Rounded Trial", không trùng bản mua.
- Install the otf/ (or ttf/) files. Fonts appear as "ZenDS Trial" / "ZenDS Rounded Trial".
"""}


def relabel(path, lic, trial=False):
    """đọc font, đổi name ID 13 (và tên họ nếu là bản thử), trả về bytes"""
    t = TTFont(path); nm = t['name']
    for r in nm.names:
        if r.nameID == 13: r.string = lic
    if trial:
        for ps, fn in sorted(FAMS, key=lambda x: -len(x[0])):
            if os.path.basename(path).startswith(ps + '-'):
                break
        for r in nm.names:
            s = r.toUnicode()
            if r.nameID in (1, 4, 16, 18, 21) and s.startswith(fn) and not s.startswith(fn + ' Trial'):
                r.string = fn + ' Trial' + s[len(fn):]
            elif r.nameID in (3, 6, 20) and (ps + '-') in s:
                r.string = s.replace(ps + '-', ps + 'Trial-')
        if 'CFF ' in t:
            cff = t['CFF '].cff; td = cff.topDictIndex[0]
            cff.fontNames = [n.replace(ps + '-', ps + 'Trial-') for n in cff.fontNames]
            for k in ('FullName', 'FamilyName'):
                v = getattr(td, k, None)
                if v and v.startswith(fn) and not v.startswith(fn + ' Trial'): setattr(td, k, fn + ' Trial' + v[len(fn):])
    b = io.BytesIO(); t.save(b); return b.getvalue()


def zf_write(z, arc, data):
    zi = zipfile.ZipInfo(arc, date_time=(2026, 12, 19, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED
    zi.external_attr = 0o644 << 16; z.writestr(zi, data)


def rd(p):
    with open(p, 'rb') as f: return f.read()


def main():
    out = os.path.join(ROOT, 'proof', 'dist'); os.makedirs(out, exist_ok=True)
    made = []
    # 1. Studio
    top = f'ZenDS-v{VER}-Studio'
    with zipfile.ZipFile(os.path.join(out, top + '.zip'), 'w') as z:
        for ps, _ in FAMS:
            for ext in ('otf', 'ttf', 'woff2'):
                for st in STYLES: zf_write(z, f'{top}/{ps}/{ext}/{ps}-{st}.{ext}', rd(f'{F}/{ext}/{ps}-{st}.{ext}'))
            for v in (f'{ps}[slnt,wght]', f'{ps}[wght]', f'{ps}-Italic[wght]'):
                for ext in ('ttf', 'woff2'): zf_write(z, f'{top}/{ps}/variable/{v}.{ext}', rd(f'{F}/variable/{v}.{ext}'))
        zf_write(z, f'{top}/LICENSE.txt', rd(f'{ROOT}/LICENSE.txt'))
        zf_write(z, f'{top}/EULA.txt', rd(f'{ROOT}/EULA.txt'))
        zf_write(z, f'{top}/TRIAL-LICENSE.txt', rd(f'{ROOT}/TRIAL-LICENSE.txt'))
        zf_write(z, f'{top}/review.html', rd(f'{ROOT}/proof/review.html'))
        zf_write(z, f'{top}/CAI-DAT.txt', INSTALL['full'].format(ps='ZenDS · ZenDSRounded'))
    made.append(top)
    # 2. Bán
    top = f'ZenDS-v{VER}'
    with zipfile.ZipFile(os.path.join(out, top + '.zip'), 'w') as z:
        for ps, _ in FAMS:
            for ext in ('otf', 'ttf', 'woff2'):
                for st in STYLES: zf_write(z, f'{top}/{ps}/{ext}/{ps}-{st}.{ext}', relabel(f'{F}/{ext}/{ps}-{st}.{ext}', SALE_LIC))
            for ext in ('ttf', 'woff2'):
                v = f'{ps}[slnt,wght]'; zf_write(z, f'{top}/{ps}/variable/{v}.{ext}', relabel(f'{F}/variable/{v}.{ext}', SALE_LIC))
        zf_write(z, f'{top}/EULA.txt', rd(f'{ROOT}/EULA.txt'))
        zf_write(z, f'{top}/CAI-DAT.txt', INSTALL['full'].format(ps='ZenDS · ZenDSRounded'))
    made.append(top)
    # 3. Dùng thử
    top = f'ZenDS-v{VER}-Trial'
    with zipfile.ZipFile(os.path.join(out, top + '.zip'), 'w') as z:
        for ps, _ in FAMS:
            for ext in ('otf', 'ttf'):
                zf_write(z, f'{top}/{ext}/{ps}Trial-Regular.{ext}', relabel(f'{F}/{ext}/{ps}-Regular.{ext}', TRIAL_LIC, True))
        zf_write(z, f'{top}/TRIAL-LICENSE.txt', rd(f'{ROOT}/TRIAL-LICENSE.txt'))
        zf_write(z, f'{top}/CAI-DAT.txt', INSTALL['trial'])
    made.append(top)
    for m in made:
        p = os.path.join(out, m + '.zip'); print(m + '.zip', len(zipfile.ZipFile(p).namelist()), 'mục', os.path.getsize(p) // 1024, 'KB')


if __name__ == '__main__':
    main()
