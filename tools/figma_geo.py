"""Đọc geometry xuất từ Figma (source/figma_*.json) → contour theo toạ độ frame Figma (px, y hướng xuống)."""
import json, re

def parse(d):
    toks = re.findall(r'[MLCQZ]|-?\d+(?:\.\d+)?(?:e-?\d+)?', d)
    cs, cur, i = [], None, 0
    while i < len(toks):
        t = toks[i]
        if t == 'M':
            if cur: cs.append(cur)
            cur = [('M', (float(toks[i+1]), float(toks[i+2])))]; i += 3
        elif t == 'L': cur.append(('L', (float(toks[i+1]), float(toks[i+2])))); i += 3
        elif t == 'Q': cur.append(('Q', (float(toks[i+1]), float(toks[i+2])), (float(toks[i+3]), float(toks[i+4])))); i += 5
        elif t == 'C': cur.append(('C',) + tuple((float(toks[i+1+2*k]), float(toks[i+2+2*k])) for k in range(3))); i += 7
        elif t == 'Z': cs.append(cur); cur = None; i += 1
        else: raise ValueError(t)
    if cur: cs.append(cur)
    return cs

def xf(t, p):
    a, c, e, b, d, f = t
    return (a*p[0] + c*p[1] + e, b*p[0] + d*p[1] + f)

class Shape:
    """một hình có fill: winding + contour (toạ độ frame)"""
    def __init__(self, wind, contours): self.wind, self.contours = wind, contours
    def moved(self, dx, dy):
        return Shape(self.wind, [[(s[0],) + tuple((p[0]+dx, p[1]+dy) for p in s[1:]) for s in c] for c in self.contours])
    def bbox(self): return bbox([self])

def load(path):
    """→ (by_top, by_id): dict id → [Shape]; by_top gom mọi hình con của một nhóm cấp 1 trong frame"""
    by_top, by_id = {}, {}
    for s in json.load(open(path)):
        for wind, d in s['g']:
            sh = Shape(wind, [[(seg[0],) + tuple(xf(s['t'], p) for p in seg[1:]) for seg in c] for c in parse(d)])
            by_top.setdefault(s['top'], []).append(sh); by_id.setdefault(s['id'], []).append(sh)
    return by_top, by_id

def bbox(shapes):
    xs, ys = [], []
    for sh in shapes:
        for c in sh.contours:
            for seg in c:
                for p in seg[1:]: xs.append(p[0]); ys.append(p[1])
    return min(xs), min(ys), max(xs), max(ys)
