#!/usr/bin/env python3
"""Đồng bộ source/figma_2496-1892.json với một frame Figma mới (bản sao, ID mới).

    python3 tools/figma_sync.py <export.json|tool-result.txt> [--apply] [--only g,Đ]

Export = danh sách {top, id, t, g} (lá, toạ độ frame) như use_figma xuất. Mỗi nhóm cấp 1 trong frame mới được
ghép với nhóm cũ theo vị trí (IoU hộp bao). Nhóm có hình khác → thay hình, GIỮ khoá nhóm cũ (top) và ID lá cũ
(ghép lá theo IoU) để mọi tham chiếu trong build.py / symbols.py (dấu mẫu, râu, chữ ghép, ký hiệu) vẫn đúng.
Nhóm mới không ghép được → chỉ báo, không thêm.
"""
import json, os, re, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import figma_geo as G

SRC = os.path.join(ROOT, 'source', 'figma_2496-1892.json')

def load_export(path):
    raw = open(path).read()
    m = re.search(r'BEGIN(\[.*\])\S*_END', raw, re.S)
    return json.loads(m.group(1) if m else raw)

def shapes(r):
    return [[[(seg[0],) + tuple(G.xf(r['t'], p) for p in seg[1:]) for seg in c] for c in G.parse(d)] for w, d in r['g']]

def bb(recs):
    xs, ys = [], []
    for r in recs:
        for cs in shapes(r):
            for c in cs:
                for seg in c:
                    for p in seg[1:]: xs.append(p[0]); ys.append(p[1])
    return min(xs), min(ys), max(xs), max(ys)

def key(recs):
    return repr(sorted(tuple(round(v, 1) for seg in c for p in seg[1:] for v in p) for r in recs for cs in shapes(r) for c in cs))

def iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1])); I = ix * iy
    return I / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - I + 1e-9)

def sync(new, old, only=None):
    O, N = defaultdict(list), defaultdict(list)
    for r in old: O[r['top']].append(r)
    for r in new: N[r['top']].append(r)
    ob = {k: bb(v) for k, v in O.items()}; okeys = {key(v) for v in O.values()}
    changed, unmatched = {}, []
    for nk, nv in N.items():
        if key(nv) in okeys: continue
        b = bb(nv); best = max(O, key=lambda k: iou(ob[k], b))
        if iou(ob[best], b) > 0.3:
            if only is None or best in only: changed[best] = nk
        else: unmatched.append((nk, [round(v) for v in b]))
    out, done = [], set()
    for r in old:
        t = r['top']
        if t not in changed: out.append(r); continue
        if t in done: continue
        done.add(t)
        for nr in N[changed[t]]:
            b = bb([nr]); m = max(O[t], key=lambda x: iou(bb([x]), b))
            out.append(dict(top=t, id=m['id'] if iou(bb([m]), b) > 0.3 else nr['id'], t=nr['t'], g=nr['g']))
    return out, changed, unmatched, ob

if __name__ == '__main__':
    new = load_export(sys.argv[1]); old = json.load(open(SRC)); only = None
    if '--only' in sys.argv:                      # chỉ đồng bộ các chữ hàng 1 được nêu (theo ký tự)
        import build as B
        idx = {**B.CAPS, **B.DIGITS, **B.LOWER}
        only = {idx[c] for c in sys.argv[sys.argv.index('--only') + 1].split(',')}
    out, changed, unmatched, ob = sync(new, old, only)
    for o, n in changed.items(): print('đổi ', o, '←', n, [round(v) for v in ob[o]])
    for n, b in unmatched: print('mới (bỏ qua)', n, b)
    if '--apply' in sys.argv:
        json.dump(out, open(SRC, 'w'), ensure_ascii=False, indent=0); print('→', os.path.relpath(SRC, ROOT))
