import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import construct as C
from fontTools.pens.svgPathPen import SVGPathPen
order='noHOaes2k'
TOP={'H':0,'O':-3,'k':0,'2':-3}            # đỉnh hộp so với cap (y 0 = cap)
def svg(p):
    s=SVGPathPen(None); p.draw(s); return s.getCommands()
out=[]; y=40
for w in (300,400,500,600,700):
    P=C.P(w); x=150
    out.append(f'<text x="20" y="{y+180}" font-family="sans-serif" font-size="28">{w}</text>')
    out.append(f'<line x1="140" x2="3000" y1="{y+276}" y2="{y+276}" stroke="#e33" stroke-width="1"/>')
    out.append(f'<line x1="140" x2="3000" y1="{y+68}" y2="{y+68}" stroke="#39f" stroke-width="1"/>')
    for ch in order:
        p=C.GLYPHS[ch](P); b=p.bounds
        top = y + (TOP[ch] if ch in TOP else 68-3)
        out.append(f'<path d="{svg(p)}" transform="translate({x-b[0]},{top})"/>')
        x+= (b[2]-b[0]) + 40
    y+=330
open('cp.html','w').write(f'<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{int(sys.argv[3])}" height="{int(sys.argv[4])}" viewBox="{sys.argv[1]}">{"".join(out)}</svg></body></html>')
