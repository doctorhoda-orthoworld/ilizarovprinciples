# Small SVG drawing kit for the Genij Ortopedii figures (original schematics).
import math
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
INK = "#1d2b3a"; TEAL = "#0f7a73"; RED = "#c0392b"; GOLD = "#a07c1c"

class SVG:
    def __init__(s, w, h, uid):
        s.w, s.h, s.u = w, h, uid; s.el = []; s.defs = []
        s.defs.append(f'''<linearGradient id="{uid}bone" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#d9c9a3"/><stop offset=".35" stop-color="#fbf5e6"/><stop offset=".65" stop-color="#f3e8cc"/><stop offset="1" stop-color="#c9b68c"/></linearGradient>
<linearGradient id="{uid}boneh" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#d9c9a3"/><stop offset=".4" stop-color="#fbf5e6"/><stop offset="1" stop-color="#c9b68c"/></linearGradient>
<linearGradient id="{uid}steel" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#e9edf1"/><stop offset=".5" stop-color="#9aa6b2"/><stop offset="1" stop-color="#5d6b78"/></linearGradient>
<linearGradient id="{uid}reg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#cfe3d0"/><stop offset=".5" stop-color="#e9f2e4"/><stop offset="1" stop-color="#cfe3d0"/></linearGradient>
<radialGradient id="{uid}skin" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#f7d9c4"/><stop offset="1" stop-color="#e2b496"/></radialGradient>
<marker id="{uid}ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{INK}"/></marker>
<marker id="{uid}arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{RED}"/></marker>
<marker id="{uid}art" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{TEAL}"/></marker>
<pattern id="{uid}hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" stroke="#b9a77d" stroke-width="1.2"/></pattern>''')
    def add(s, x): s.el.append(x)
    def text(s, x, y, t, size=13, w=400, c=INK, anchor="start", italic=False):
        st = ' font-style="italic"' if italic else ''
        s.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{anchor}"{st}>{t}</text>')
    def lines(s, x, y, rows, size=12, lh=15, **k):
        for i, r in enumerate(rows): s.text(x, y + i * lh, r, size, **k)
    def label(s, x, y, tx, ty, t, anchor="start", size=12, c=INK):
        s.add(f'<path d="M{x:.1f},{y:.1f} L{tx:.1f},{ty:.1f}" stroke="#55606b" stroke-width=".8" fill="none"/><circle cx="{x:.1f}" cy="{y:.1f}" r="1.8" fill="#55606b"/>')
        dx = 4 if anchor == "start" else -4
        s.text(tx + dx, ty + 4, t, size, anchor=anchor, c=c)
    def arrow(s, x1, y1, x2, y2, c="ar", w=2, dash=None, both=False):
        col = {"ar": INK, "arr": RED, "art": TEAL}[c]
        d = f' stroke-dasharray="{dash}"' if dash else ''
        ms = f' marker-start="url(#{s.u}{c})"' if both else ''
        s.add(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{col}" stroke-width="{w}" fill="none" marker-end="url(#{s.u}{c})"{ms}{d}/>')
    def curved(s, x1, y1, cx, cy, x2, y2, c="ar", w=2):
        col = {"ar": INK, "arr": RED, "art": TEAL}[c]
        s.add(f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" stroke="{col}" stroke-width="{w}" fill="none" marker-end="url(#{s.u}{c})"/>')
    # ---- anatomy ----
    def long_bone(s, cx, y0, y1, w=34, flare=1.7, top=True, bot=True, canal=True, fill=None):
        """Vertical long bone from y0 to y1; flared ends where top/bot True; cut ends otherwise."""
        L = y1 - y0; h = w / 2; f = h * flare; m = L * .16
        tl = f if top else h; bl = f if bot else h
        p = (f'M{cx-tl},{y0} ' + (f'Q{cx-tl-2},{y0+m*.5} {cx-h},{y0+m} ' if top else f'L{cx-h},{y0+m} ') +
             f'L{cx-h},{y1-m} ' + (f'Q{cx-bl-2},{y1-m*.5} {cx-bl},{y1} ' if bot else f'L{cx-h},{y1} ') +
             (f'Q{cx},{y1+8} {cx+bl},{y1} ' if bot else f'L{cx+bl},{y1} ') +
             (f'Q{cx+bl+2},{y1-m*.5} {cx+h},{y1-m} ' if bot else f'L{cx+h},{y1-m} ') +
             f'L{cx+h},{y0+m} ' + (f'Q{cx+tl+2},{y0+m*.5} {cx+tl},{y0} ' if top else f'L{cx+tl},{y0} ') +
             (f'Q{cx},{y0-8} {cx-tl},{y0} Z' if top else 'Z'))
        s.add(f'<path d="{p}" fill="{fill or f"url(#{s.u}bone)"}" stroke="#8a7650" stroke-width="1.4"/>')
        if canal:
            s.add(f'<path d="M{cx-h*.38},{y0+m*1.05} L{cx-h*.38},{y1-m*1.05} M{cx+h*.38},{y0+m*1.05} L{cx+h*.38},{y1-m*1.05}" stroke="#d8c79e" stroke-width="1" fill="none"/>')
    def seg(s, cx, y0, y1, w=34, fill=None):
        s.long_bone(cx, y0, y1, w, 1, False, False, True, fill)
    def regenerate(s, cx, y0, y1, w=34):
        s.add(f'<rect x="{cx-w/2}" y="{y0}" width="{w}" height="{y1-y0}" fill="url(#{s.u}reg)" stroke="#7aa37d" stroke-width="1" stroke-dasharray="3 2"/>')
        for i in range(int((y1 - y0) / 6)):
            yy = y0 + 3 + i * 6
            s.add(f'<path d="M{cx-w/2+3},{yy} L{cx+w/2-3},{yy}" stroke="#9cc29e" stroke-width=".8"/>')
    def ring_back(s, cx, cy, R, ry=None):
        ry = ry or R * .26
        s.add(f'<path d="M{cx-R},{cy} A{R},{ry} 0 0 1 {cx+R},{cy}" stroke="#7d8a96" stroke-width="7" fill="none"/>')
    def ring_front(s, cx, cy, R, ry=None, half=False):
        ry = ry or R * .26
        s.add(f'<path d="M{cx-R},{cy} A{R},{ry} 0 0 0 {cx+R},{cy}" stroke="url(#{s.u}steel)" stroke-width="8" fill="none"/>')
        s.add(f'<path d="M{cx-R},{cy} A{R},{ry} 0 0 0 {cx+R},{cy}" stroke="#3f4a55" stroke-width="1" fill="none" stroke-dasharray="1 9"/>')
    def wire(s, x1, y1, x2, y2, olive=None):
        s.add(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="#39444f" stroke-width="1.6"/>')
        if olive: s.add(f'<circle cx="{olive[0]:.1f}" cy="{olive[1]:.1f}" r="3.2" fill="#39444f"/>')
    def pin(s, x1, y1, x2, y2):
        s.add(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="#56626e" stroke-width="4" stroke-linecap="round"/>')
        s.add(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="#c7ced6" stroke-width="1.2"/>')
    def rod(s, x, y0, y1):
        s.add(f'<path d="M{x},{y0} L{x},{y1}" stroke="#6b7783" stroke-width="3.2"/><path d="M{x},{y0} L{x},{y1}" stroke="#c9d0d7" stroke-width="1" stroke-dasharray="2 2"/>')
        for y in (y0, y1):
            s.add(f'<rect x="{x-4}" y="{y-3}" width="8" height="6" rx="1" fill="#55606b"/>')
    def frame_ring(s, cx, cy, R, bone_w=34, wires=2, back=True):
        """Ring with crossed wires through a bone at cx."""
        pass
    def hinge(s, x, y, r=7):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8ecef" stroke="#3f4a55" stroke-width="2"/><circle cx="{x}" cy="{y}" r="2" fill="#3f4a55"/>')
    def panel(s, x, y, w, h, title=None):
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#f6f8fa" stroke="#dde3e8"/>')
        if title: s.text(x + 12, y + 22, title, 13.5, 600)
    def svg(s, title, desc):
        return (f'<svg class="fig" viewBox="0 0 {s.w} {s.h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title}">'
                f'<title>{title}</title><desc>{desc}</desc><defs>{"".join(s.defs)}</defs>'
                f'<rect width="{s.w}" height="{s.h}" fill="#ffffff"/>' + "".join(s.el) + '</svg>')

def framed_bone(S, cx, rings, y0, y1, w=34, top=True, bot=True, R=70, pins=()):
    """Bone with rings at given y; back arcs, bone, wires, front arcs, rods."""
    for y in rings: S.ring_back(cx, y, R)
    S.long_bone(cx, y0, y1, w, 1.7, top, bot)
    for y in rings:
        S.wire(cx - R + 4, y - 7, cx + R - 4, y + 7, olive=(cx - w / 2 - 3, y - 7 + (R - 4 - w / 2 - 3) * 14 / (2 * R - 8) * 0))
        S.wire(cx - R + 4, y + 7, cx + R - 4, y - 7)
    for y in rings: S.ring_front(cx, y, R)
    for a, b in zip(rings, rings[1:]):
        S.rod(cx - R + 3, a + 4, b - 1); S.rod(cx + R - 3, a + 4, b - 1)
