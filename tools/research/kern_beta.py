import sys, os, statistics, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys_path_here = None
sys.path.insert(0, sys.argv[1]); sys.argv = sys.argv[1:]
import kref2 as K2, kern as KR
rows = {}
for f in sys.argv[1:]:
    cmap, info, kern = K2.load(f)
    ref = {'nn': KR.area(info('n'), info('n'), KR.X_ZONE), 'HH': KR.area(info('H'), info('H'), KR.C_ZONE)}
    for p in K2.PAIRS:
        if any(ord(c) not in cmap for c in p): continue
        lc = p[0].islower() and p[1].islower(); R = ref['nn' if lc else 'HH']
        a = KR.area(info(p[0]), info(p[1]), KR.X_ZONE if lc else KR.C_ZONE)
        if a is None: continue
        ex = a - R; k = kern(p)
        if ex > 0.15 * R: rows.setdefault(p, []).append((-k / ex, ex / R))
allb = []
for p, v in rows.items():
    b = statistics.median(x[0] for x in v); allb += [x[0] for x in v]
    print(f'{p:4} beta={b:5.2f}  raw_excess/HH={statistics.median(x[1] for x in v):5.2f}  n={len(v)}')
q = sorted(allb); print('ALL median', statistics.median(allb), 'quartiles', q[len(q)//4], q[3*len(q)//4])
