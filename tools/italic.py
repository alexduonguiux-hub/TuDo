"""IT — ZenDS Italic / ZenDS Rounded Italic: oblique có hiệu chỉnh, docs/06-italic.md.

IT1 nghiêng 10°: x' = x + tan10°·(Y0 − y) (px, y xuống). Nét ngang giữ ngang, nét đứng nghiêng 10°.
IT2 tâm nghiêng Y0 = giữa vùng x-height (LCY … BASE): thân chữ thường giữ chỗ trong ô chữ → lề, advance như bản đứng.
IT3 chấm tròn và đầu dấu phẩy tròn (Rounded RD6, RD7) vẫn tròn sau khi nghiêng: vòng được dựng sẵn ở dạng
    nghiêng ngược quanh tâm của nó, phép nghiêng chung đưa về đúng vòng tròn.
IT4 logo (U+E000, U+E001) giữ đứng."""
import math
import construct as C
import glyphset as GS

ANGLE = 10.0
T = math.tan(math.radians(ANGLE))
Y0 = (GS.LCY + GS.BASE) / 2
LOGO = ('\ue000', '\ue001')


def shear(p):
    return C._xf(p, a=1, c=-T, e=T * Y0)


def unshear_about(p, cx, cy):
    """nghiêng ngược quanh (cx, cy): sau shear() hình quay về như cũ, tâm dời theo phép nghiêng"""
    return C._xf(p, a=1, c=T, e=-T * cy)


def apply(G):
    done = set()
    for c, g in G.items():
        if c in LOGO or id(g) in done: continue
        g.path = shear(g.path); done.add(id(g))
