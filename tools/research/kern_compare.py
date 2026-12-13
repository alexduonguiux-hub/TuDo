"""So kerning các font display hẹp (Google Fonts) với TUDO — giá trị chuẩn hoá theo chiều cao chữ hoa = 690 u."""
import sys, glob, os, json
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen

PAIRS = ['AV', 'VA', 'AT', 'TA', 'To', 'Ta', 'Ty', 'Tr', 'Tô', 'Tố', 'Tờ', 'Tư', 'Yo', 'Yế', 'Vo', 'Wo', 'WA', 'LT', 'LV', 'LY',
         'L"', 'PA', 'FA', 'P.', 'F.', 'T.', 'V.', 'Y.', 'r.', 'y.', 'v.', 'f.', 'OA', 'AO', 'OV', 'KO', 'rv', 'ky', 'ov', 'vo',
         'nv', 'oo', 'OO', 'nT', 'aT', '"A', '‘A', 'A’', '“T', '(J', '11', '17', '74']


def run(path):
    blob = hb.Blob.from_file_path(path); face = hb.Face(blob); font = hb.Font(face)
    tt = TTFont(path); upm = tt['head'].unitsPerEm; cmap = tt.getBestCmap(); gs = tt.getGlyphSet()
    def bounds(ch):
        b = BoundsPen(gs); gs[cmap[ord(ch)]].draw(b); return b.bounds
    cap = bounds('H')[3]
    k = 690 / cap
    def adv(s, kern=True):
        buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
        hb.shape(font, buf, {'kern': kern, 'liga': False})
        return sum(p.x_advance for p in buf.glyph_positions)
    def kern(p):
        if any(ord(c) not in cmap for c in p): return None
        return round((adv(p) - adv(p, False)) * k)
    def gap(a, b):   # khe mực giữa 2 chữ không kern, chuẩn hoá
        hm = tt['hmtx']; ba, bb = bounds(a), bounds(b)
        return round(((hm[cmap[ord(a)]][0] - ba[2]) + bb[0]) * k)
    name = os.path.basename(path).split('.')[0]
    xh = bounds('x')[3] if ord('x') in cmap else 0
    return dict(name=name, upm=upm, cap=cap, xh_ratio=round(xh / cap, 2), HH=gap('H', 'H'), OO=gap('O', 'O'),
                nn=gap('n', 'n') if ord('n') in cmap else None, Hwidth=round(tt['hmtx'][cmap[ord('H')]][0] * k),
                kern={p: kern(p) for p in PAIRS})


if __name__ == '__main__':
    out = [run(p) for p in sys.argv[1:]]
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kref.json'), 'w'), ensure_ascii=False, indent=0)
    cols = ['name', 'xh_ratio', 'Hwidth', 'HH', 'OO', 'nn']
    print(' '.join(f'{c:>8}' for c in cols))
    for r in out: print(' '.join(f'{str(r[c])[:8]:>8}' for c in cols))
    print('\npair  ' + ' '.join(f'{r["name"][:7]:>7}' for r in out))
    for p in PAIRS:
        print(f'{p:5} ' + ' '.join(f'{str(r["kern"][p]):>7}' for r in out))
