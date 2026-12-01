import math, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FD = 'fonts/%s/package/files/%s'
SERIF = FD % ('fontsource-cormorant-garamond', 'cormorant-garamond-latin-600-normal.woff2')
SANS = FD % ('fontsource-montserrat', 'montserrat-latin-400-normal.woff2')

NAVY = '#1d3557'
TEAL = '#2a9d8f'
BG = '#ffffff'


def text_glyphs(fontpath, text, size, x, baseline, tracking=0):
    f = TTFont(fontpath)
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
    sc = size / upm
    out = []
    for ch in text:
        gn = cmap[ord(ch)]
        g = gs[gn]
        sp = SVGPathPen(gs)
        tp = TransformPen(sp, (sc, 0, 0, -sc, x, baseline))
        g.draw(tp)
        bp = BoundsPen(gs); g.draw(TransformPen(bp, (sc, 0, 0, -sc, x, baseline)))
        out.append(dict(ch=ch, d=sp.getCommands(), bounds=bp.bounds, x=x))
        x += g.width * sc + tracking
    return out, x


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*d for a, b, c, d in zip(p0, p1, p2, p3))


def sample_chain(segs, n=1200):
    pts = []
    for (p0, p1, p2, p3) in segs:
        for i in range(n):
            pts.append(bez(p0, p1, p2, p3, i / n))
    pts.append(segs[-1][3])
    # arclength
    L = [0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    return pts, L


def at(pts, L, s):
    tgt = s * L[-1]
    lo, hi = 0, len(L) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if L[m] < tgt: lo = m + 1
        else: hi = m
    i = max(1, min(lo, len(pts) - 2))
    p = pts[i]
    tx, ty = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
    n = math.hypot(tx, ty); tx, ty = tx / n, ty / n
    return p, (tx, ty)


def feather(base, d, L, w, lean=0.0):
    """Teardrop feather from base along unit dir d, length L, half-width w."""
    bx, by = base; dx, dy = d
    nx, ny = -dy, dx
    tip = (bx + dx * L, by + dy * L)
    def P(a, b):  # a along, b across
        return (bx + dx * a + nx * b, by + dy * a + ny * b)
    c1 = P(L * 0.25, w * 1.15); c2 = P(L * 0.85, w * 1.05)
    c3 = P(L * 0.9, -w * 0.75); c4 = P(L * 0.3, -w * 0.9)
    f = lambda p: f'{p[0]:.1f},{p[1]:.1f}'
    return (f'M{f(base)} C{f(c1)} {f(c2)} {f(tip)} '
            f'C{f(c3)} {f(c4)} {f(base)}Z')


def rot(v, ang):
    c, s = math.cos(ang), math.sin(ang)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)



def lerp_hex(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(a, b))

def smooth(a, b, x):
    x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)

def build(cfg):
    size = 200; base = 330; x0 = 60
    serif, xe = text_glyphs(SERIF, 'Angels', size, x0, base, tracking=2)
    sans, xm = text_glyphs(SANS, 'med', size * 0.80, xe + 12, base)
    A = serif[0]['bounds']; capTop = A[1]
    med_l = sans[0]['bounds'][0]; med_r = sans[-1]['bounds'][2]
    med_c = (med_l + med_r) / 2
    ax = (A[0] + A[2]) / 2
    # spine = leading edge of the wing (outer contour)
    k = cfg
    R = k['rise']; sd = k['side']; un = k['under']
    P0 = (ax + 4, base - 60)
    P3 = (xe - 70, capTop - R * 0.62)
    P6 = (med_r + sd, base - 75)
    P9 = (med_c + 10, base + un)
    P12 = (med_l + k['endx'], base + k['endy'])
    segs = [(P0, (ax + 40, capTop - 30), (ax + 220, capTop - R * 0.6), P3),
            (P3, (med_l + 40, capTop - R * 0.7), (med_r + sd + 5, capTop - R * 0.6), P6),
            (P6, (med_r + sd - 3, base + 5), (med_r + 40, base + un), P9),
            (P9, (med_c - 70, base + un), (med_l + k['endx'] + 30, base + un - 4), P12)]
    pts, L = sample_chain(segs)

    # Wing built from a few bold, nested feather bands. All bands are born
    # behind the A, swell over the word and end in staggered pointed tips -
    # the outermost one wraps all the way under "med" (the hug).
    bands = k['bands']  # list of (max_width, s_end, colour, period_px)
    N = 500
    S = [i / N for i in range(N + 1)]
    samp = [at(pts, L, min(s, 0.99999)) for s in S]
    prev = [k['edge']] * (N + 1)  # offset (inward) where next band starts
    shapes = []
    allpts = []
    for bi, (Wm, s_end, col, per) in enumerate(bands):
        cuts = []
        outer, inner = [], []
        newprev = list(prev)
        for j, s in enumerate(S):
            if s > s_end: break
            grow = smooth(0.0, k['grow'], s) ** 0.8
            r = (s_end - s) / s_end
            taper = smooth(0.0, k['taper'], r) ** 0.9
            w = Wm * grow * taper
            p, t = samp[j]
            inn = (-t[1], t[0])
            o0 = prev[j] + (k['gap'] if bi else 0) * min(1, grow * 3)
            # serrated trailing edge -> individual feather tips leaning to the tip
            arc = s * L[-1]
            fr = (arc / per) % 1.0 if per else 1.0
            fq = fr ** k['skew']
            o1 = o0 + w * ((1 - k['dip']) + k['dip'] * math.sqrt(max(0, 1 - (2 * fq - 1) ** 2)))
            if per and j and int(arc / per) != int((S[j-1] * L[-1]) / per) and w > 4:
                cuts.append(j)
            outer.append((p[0] + inn[0] * o0, p[1] + inn[1] * o0))
            inner.append((p[0] + inn[0] * o1, p[1] + inn[1] * o1))
            newprev[j] = o1
        prev = newprev
        poly = outer + inner[::-1]
        allpts.extend(poly)
        shapes.append(('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in poly) + 'Z', col))
        # white separation strokes between feathers (from tip notch back to the band's outer edge)
        back = int(k['lean'] * N / L[-1])
        for j in cuts:
            jb = max(0, j - back)
            if jb >= len(outer) or j >= len(inner): continue
            x1, y1 = inner[j]; x2, y2 = outer[jb]
            x1, y1 = x1 + (x2 - x1) * 0.06, y1 + (y2 - y1) * 0.06
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            p, t = samp[(j + jb) // 2]
            cx, cy = mx + t[0] * 6, my + t[1] * 6
            shapes.append((f'M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {x2:.1f},{y2:.1f}', 'CUT'))
    for gl in serif + sans:
        x1, y1, x2, y2 = gl['bounds']; allpts += [(x1, y1), (x2, y2)]
    pad = k['pad']
    minx = min(p[0] for p in allpts) - pad; maxx = max(p[0] for p in allpts) + pad
    miny = min(p[1] for p in allpts) - pad; maxy = max(p[1] for p in allpts) + pad
    VW, VH = maxx - minx, maxy - miny
    sc = k['width'] / VW
    f1 = lambda v: f'{v:.1f}'
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f1(minx)} {f1(miny)} {f1(VW)} {f1(VH)}" width="{round(VW*sc)}" height="{round(VH*sc)}">',
           '<title>AngelsMed</title>',
           '<defs><mask id="knock" maskUnits="userSpaceOnUse" '
           f'x="{f1(minx)}" y="{f1(miny)}" width="{f1(VW)}" height="{f1(VH)}">',
           f'<rect x="{f1(minx)}" y="{f1(miny)}" width="{f1(VW)}" height="{f1(VH)}" fill="#fff"/>']
    for d, col in shapes:
        if col == 'CUT':
            out.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{k["cutw"]}" stroke-linecap="round"/>')
    for gl in serif + sans:  # wing passes *behind* the letters
        out.append(f'<path d="{gl["d"]}" fill="#000" stroke="#000" stroke-width="{k["halo"]}" stroke-linejoin="round"/>')
    out.append('</mask></defs>')
    if k['bg']:
        out.append(f'<rect x="{f1(minx)}" y="{f1(miny)}" width="{f1(VW)}" height="{f1(VH)}" fill="{k["bg"]}"/>')
    out.append('<g id="wing" mask="url(#knock)">')
    for i, (d, col) in enumerate(s for s in shapes if s[1] != 'CUT'):
        c = k['wing'][i] if k.get('wing') else col
        out.append(f'<path d="{d}" fill="{c}"/>')
    out.append('</g><g id="wordmark">')
    for gl in serif:
        out.append(f'<path d="{gl["d"]}" fill="{k["t1"]}"/>')
    for gl in sans:
        out.append(f'<path d="{gl["d"]}" fill="{k["t2"]}"/>')
    out.append('</g></svg>')
    return '\n'.join(out)

CFG = dict(edge=0, taper=0.45, bands=[(22,1.0,'#2a9d8f',0),(34,0.95,'#63b9b1',64),(46,0.80,'#a9d9d7',78)],
           skew=0.6, dip=0.4, lean=40, cutw=3, gap=5, grow=0.55, rise=150, side=105, under=78, endx=-20, endy=40,
           halo=12, pad=30, width=1200, wing=None,
           t1='#1d3557', t2='#2a9d8f', bg=None)
if __name__ == '__main__':
    import json
    cfg = dict(CFG); cfg.update(json.loads(sys.argv[2]) if len(sys.argv) > 2 else {})
    open(sys.argv[1], 'w').write(build(cfg))
