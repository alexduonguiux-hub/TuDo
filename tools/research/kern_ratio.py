"""Khoảng trắng quang học SAU kern / khoảng trắng HH, đo bằng chính thước của tools/kern.py, trên các font tham chiếu.
Chạy: python3 -I kref2.py <kern.py dir> fonts..."""
import sys, os, json, statistics
sys.path.insert(0, sys.argv[1])
import kern as KR
import pathops
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
def DP(gs, p, k):
    r = DecomposingRecordingPen(gs); return r, r.replay(TransformPen(p.getPen(), (k, 0, 0, k, 0, 0)))

PAIRS = ['AV', 'AT', 'TA', 'To', 'Ta', 'Ty', 'Tr', 'Yo', 'Ya', 'Vo', 'Va', 'Wo', 'WA', 'LT', 'LV', 'LY', 'PA', 'FA',
         'P.', 'F.', 'T.', 'V.', 'Y.', 'r.', 'y.', 'v.', 'f.', 'KO', 'ov', 'vo', 'nv', 'yo', 'ry', 'ty', '"A', '‘A',
         'A’', 'L’', '74', 'TJ', 'AY', 'Av', 'Ay', 'Fo', 'Po', 'Te', 'Tu', 'ky', 'ko', 'XO', 'xo', 'kv', 'oy', 'yy']


def load(path):
    tt = TTFont(path); cmap = tt.getBestCmap(); gs = tt.getGlyphSet()
    b = BoundsPen(gs); gs[cmap[ord('H')]].draw(b); k = 690 / b.bounds[3]
    hbf = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
    cache = {}
    def info(ch):
        if ch not in cache:
            g = cmap[ord(ch)]; p = pathops.Path(); r = DecomposingRecordingPen(gs); gs[g].draw(r); r.replay(TransformPen(p.getPen(), (k, 0, 0, k, 0, 0)))
            cache[ch] = dict(pr=KR.profile(p), adv=tt['hmtx'][g][0] * k)
        return cache[ch]
    def kern(pr):
        def adv(on):
            buf = hb.Buffer(); buf.add_str(pr); buf.guess_segment_properties()
            hb.shape(hbf, buf, {'kern': on, 'liga': False}); return sum(p.x_advance for p in buf.glyph_positions)
        return (adv(True) - adv(False)) * k
    return cmap, info, kern


def ratios(path, tudo=False):
    cmap, info, kern = load(path)
    ref = {}
    for z, pr in ((KR.X_ZONE, 'nn'), (KR.C_ZONE, 'HH')):
        ref[pr] = KR.area(info(pr[0]), info(pr[1]), z)
    out = {}
    for p in PAIRS:
        if any(ord(c) not in cmap for c in p): continue
        lc = p[0].islower() and p[1].islower()
        a = KR.area(info(p[0]), info(p[1]), KR.X_ZONE if lc else KR.C_ZONE)
        if a is None: continue
        out[p] = round((a + kern(p)) / ref['nn' if lc else 'HH'], 2)
    return out, ref


if __name__ == '__main__':
    res = {}
    for f in sys.argv[2:]:
        res[os.path.basename(f).split('.')[0][:10]] = ratios(f)[0]
    names = list(res)
    print('pair  ' + ' '.join(f'{n[:7]:>7}' for n in names) + '  median(ref)')
    med = {}
    for p in PAIRS:
        vals = [res[n].get(p) for n in names]
        refv = [v for n, v in zip(names, vals) if v is not None and not n.startswith('TUDO')]
        med[p] = statistics.median(refv) if refv else None
        print(f'{p:5} ' + ' '.join(f'{str(v):>7}' for v in vals) + f'  {med[p]}')
    json.dump(med, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kref_med.json'), 'w'), ensure_ascii=False)
