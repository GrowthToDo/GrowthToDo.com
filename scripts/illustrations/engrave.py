#!/usr/bin/env python3
"""Engraved hero illustrations for the FounderOS series, drawn in code (SVG), teal ink on the page cream. Built 8 Dec 2026.

  python3 scripts/illustrations/engrave.py [N ...]      write public/images/blog/founderos-NN-hero.svg for the given parts (default all)
Then render.sh turns each SVG into a JPG (headless Chrome) for the posts and social previews.

Style (from Gautham's reference: a lone figure on a dune): hatching that follows the shape of the land, heavier on the shadow side;
stippled ground; small silhouette figures; lots of empty paper; one ink. Light comes from the upper left.
"""
import math, os, random, sys

W, H = 1200, 630
INK, INK2, PAPER = "#0f766e", "#134e4a", "#faf8f4"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")   # sources stay out of public/; render.sh writes the JPGs


class Svg:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.parts = []
        self.n = 0

    def add(self, s):
        self.parts.append(s)

    def uid(self, p="c"):
        self.n += 1
        return f"{p}{self.n}"

    # ---------- primitives ----------
    def poly(self, pts, w=0.8, c=INK, op=1.0, fill="none", close=False, extra=""):
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        self.add(f'<{tag} points="{d}" fill="{fill}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round" opacity="{op:.2f}" {extra}/>')

    def path(self, d, w=1.0, c=INK, fill="none", op=1.0, extra=""):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round" opacity="{op:.2f}" {extra}/>')

    def clip(self, d):
        cid = self.uid("clip")
        self.add(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        return cid

    def hatch(self, d, angle=-35, gap=3.2, w=0.7, c=INK, bbox=(0, 0, W, H), jitter=0.25, breaks=0.04, outline=None):
        """Fill a closed path with parallel engraved lines (slightly irregular, with small breaks)."""
        cid = self.clip(d)
        x0, y0, x1, y1 = bbox
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        R = math.hypot(x1 - x0, y1 - y0) / 2 + 4
        a = math.radians(angle)
        ux, uy = math.cos(a), math.sin(a)          # line direction
        nx, ny = -uy, ux                           # step direction
        lines = []
        k = -R
        while k <= R:
            ox, oy = cx + nx * k, cy + ny * k
            t = -R
            seg = []
            while t <= R:
                if self.r.random() < breaks and seg:
                    lines.append(seg); seg = []
                    t += self.r.uniform(2, 6)
                    continue
                j = self.r.uniform(-jitter, jitter)
                seg.append((ox + ux * t + nx * j, oy + uy * t + ny * j))
                t += 9
            if len(seg) > 1:
                lines.append(seg)
            k += gap * self.r.uniform(0.9, 1.1)
        body = "".join(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in s)}"/>' for s in lines)
        self.add(f'<g clip-path="url(#{cid})" fill="none" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round">{body}</g>')
        if outline:
            self.path(d, w=outline)

    def stipple(self, x0, x1, y0, y1, n, rmin=0.5, rmax=1.4, bias=2.0, c=INK, op=0.9):
        """Dots, denser towards y1 (bias > 1) like the sand in the reference."""
        out = []
        for _ in range(n):
            x = self.r.uniform(x0, x1)
            y = y0 + (y1 - y0) * (self.r.random() ** (1 / bias))
            rx = self.r.uniform(rmin, rmax)
            out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.2f}" ry="{rx * 0.7:.2f}"/>')
        self.add(f'<g fill="{c}" opacity="{op}">{"".join(out)}</g>')

    def land(self, f, x0, x1, base, gap=5.0, grow=0.035, light_w=0.55, shade_w=1.35, shade_extra=False, outline_w=1.3, fade=None):
        """A hill or dune defined by its ridge y=f(x): contour lines follow the ridge downwards, thicker on slopes facing away
        from the light (descending to the right), with extra in-between lines in the shade."""
        xs = [x0 + i * 4 for i in range(int((x1 - x0) / 4) + 1)]
        ridge = [(x, f(x)) for x in xs]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in ridge) + f" L{x1},{base} L{x0},{base} Z"
        cid = self.clip(d)
        self.add(f'<path d="{d}" fill="{PAPER}"/>')
        body = []
        k, off = 1, gap * 0.8
        while True:
            pts = [(x, f(x) + off) for x in xs]
            if min(y for _, y in pts) > base:
                break
            # short runs, width varies smoothly with local slope (thicker on the shade side)
            run, ws = [], []
            for i in range(len(pts)):
                x, y = pts[i]
                slope = (f(min(x + 4, x1)) - f(max(x - 4, x0))) / 8
                t = min(1.0, max(0.0, (slope - 0.0) / 0.2))
                w = light_w + (shade_w - light_w) * t
                if fade and y > fade:
                    w *= max(0.15, 1 - (y - fade) / 120)
                run.append((x, y + self.r.uniform(-0.3, 0.3))); ws.append(w)
                if len(run) >= 4 or i == len(pts) - 1:
                    if self.r.random() > 0.03 and len(run) > 1:
                        body.append((run, sum(ws) / len(ws)))
                    run, ws = run[-1:], ws[-1:]
            if shade_extra:   # an extra line between contours where the slope is in shade
                mid = [(x, f(x) + off + gap * 0.5) for x in xs]
                run = []
                for x, y in mid:
                    slope = (f(min(x + 4, x1)) - f(max(x - 4, x0))) / 8
                    if slope > 0.14 and (not fade or y < fade):
                        run.append((x, y))
                    elif run:
                        if len(run) > 3:
                            body.append((run[1:-1], shade_w * 0.6))
                        run = []
                if len(run) > 3:
                    body.append((run[1:-1], shade_w * 0.6))
            k += 1
            off += gap * (1 + grow * k)
        g = "".join(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in r)}" stroke-width="{w:.2f}"/>' for r, w in body)
        self.add(f'<g clip-path="url(#{cid})" fill="none" stroke="{INK}" stroke-linecap="round">{g}</g>')
        if outline_w:
            self.poly(ridge, w=outline_w)
        return ridge

    def grass(self, x, y, n=9, h=10, spread=12, w=0.9):
        for _ in range(n):
            bx = x + self.r.uniform(-spread, spread)
            hh = h * self.r.uniform(0.5, 1.2)
            lean = self.r.uniform(-4, 4)
            self.path(f"M{bx:.1f},{y:.1f} q{lean / 2:.1f},{-hh / 2:.1f} {lean:.1f},{-hh:.1f}", w=w)

    def figure(self, x, y, s=1.0, pose="stand", c=INK2):
        """Small silhouette, feet at (x, y), about 42*s tall."""
        if pose == "walk":
            d = ("M-3.2,-30 C-5.5,-26 -6,-18 -5.5,-12 L-5,-12 L-7,0 L-4.4,0 L-1.8,-11 L0.8,-11 L4,0 L6.6,0 L3.6,-12 "
                 "L4.6,-12 C5.4,-18 5,-26 3,-30 Z")
        elif pose == "arm":
            d = ("M-3.2,-30 C-5.5,-26 -6,-18 -5.5,-12 L-4.6,-12 L-4.4,0 L-1.6,0 L-0.6,-12 L0.8,-12 L1.6,0 L4.4,0 L4.6,-12 "
                 "L5.4,-12 C6,-18 5.6,-24 4.4,-28 L9,-40 L7,-41 L2.6,-30 Z")
        elif pose == "lantern":
            d = ("M-3.2,-30 C-5.5,-26 -6,-18 -5.5,-12 L-5,-12 L-6.4,0 L-3.8,0 L-1.6,-11 L0.8,-11 L3.4,0 L6,0 L3.6,-12 "
                 "L4.6,-12 C5.2,-17 5.4,-20 7.6,-19 L7.8,-21 C5.6,-24 5,-27 3,-30 Z")
        else:
            d = ("M-3.2,-30 C-5.5,-26 -6,-18 -5.5,-12 L-4.6,-12 L-4.4,0 L-1.6,0 L-0.6,-12 L0.8,-12 L1.6,0 L4.4,0 L4.6,-12 "
                 "L5.5,-12 C6,-18 5.5,-26 3.2,-30 Z")
        self.add(f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.2f})" fill="{c}"><circle cx="0" cy="-34.5" r="4"/><path d="{d}"/></g>')

    def frame_house(self, x, y, w, h, roof=0.55, lit=True, door=True, side=0.0):
        """A cottage: front wall light, side wall hatched (shade), dense roof lines; optional lit window (left as paper with a glow ring)."""
        rh = h * roof
        if side:
            sd = f"M{x + w},{y} L{x + w + side},{y - side * 0.35} L{x + w + side},{y - side * 0.35 - h} L{x + w},{y - h} Z"
            self.hatch(sd, angle=90, gap=2.2, w=0.8, bbox=(x + w, y - h - side, x + w + side, y))
            self.path(sd, w=1.0)
            rs = f"M{x + w / 2},{y - h - rh} L{x + w},{y - h} L{x + w + side},{y - h - side * 0.35} L{x + w / 2 + side},{y - h - rh - side * 0.35} Z"
            self.hatch(rs, angle=-28, gap=2.0, w=0.9, bbox=(x, y - h - rh - side, x + w + side, y - h))
            self.path(rs, w=1.0)
        front = f"M{x},{y} L{x + w},{y} L{x + w},{y - h} L{x + w / 2},{y - h - rh} L{x},{y - h} Z"
        self.add(f'<path d="{front}" fill="{PAPER}"/>')
        self.hatch(front, angle=0, gap=5.5, w=0.45, bbox=(x, y - h - rh, x + w, y))
        self.path(front, w=1.1)
        if door:
            dw, dh = w * 0.2, h * 0.5
            dd = f"M{x + w * 0.62},{y} L{x + w * 0.62},{y - dh} L{x + w * 0.62 + dw},{y - dh} L{x + w * 0.62 + dw},{y} Z"
            self.hatch(dd, angle=90, gap=1.7, w=0.8, bbox=(x, y - h, x + w, y))
            self.path(dd, w=0.9)
        if lit:
            ww, wh = w * 0.24, h * 0.3
            wx, wy = x + w * 0.16, y - h * 0.72
            for i, rr in enumerate((16, 11)):
                self.add(f'<circle cx="{wx + ww / 2:.1f}" cy="{wy + wh / 2:.1f}" r="{rr * w / 60:.1f}" fill="none" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1 2.5" opacity="{0.6 - i * 0.2}"/>')
            self.add(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{ww:.1f}" height="{wh:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
            self.path(f"M{wx + ww / 2:.1f},{wy:.1f} V{wy + wh:.1f} M{wx:.1f},{wy + wh / 2:.1f} H{wx + ww:.1f}", w=0.7)

    # ---------- extra helpers ----------
    def sky(self, y0, y1, gap=3.4, w0=0.9, w1=0.15, x0=0, x1=W, holes=()):
        """Night sky: horizontal engraved lines, heavy at the top, thinning to nothing at y1. holes: (cx, cy, r) left as paper."""
        y = y0
        while y < y1:
            t = (y - y0) / (y1 - y0)
            w = w0 + (w1 - w0) * t
            xs = x0
            while xs < x1:
                xe = min(x1, xs + self.r.uniform(60, 260))
                segs = [(xs, xe)]
                for cx, cy, r in holes:
                    if abs(y - cy) < r:
                        dx = math.sqrt(r * r - (y - cy) ** 2)
                        segs = [(a, b) for a0, b0 in segs for a, b in ((a0, min(b0, cx - dx)), (max(a0, cx + dx), b0)) if b - a > 1]
                for a, b in segs:
                    if self.r.random() > t * 0.5:
                        self.poly([(a, y + self.r.uniform(-.3, .3)), (b, y + self.r.uniform(-.3, .3))], w=w)
                xs = xe + self.r.uniform(1.5, 5)
            y += gap * (1 + t * 0.6)

    def moon(self, cx, cy, r, phase=0.45):
        """Crescent left as paper with a fine rim; the rest of the disc is empty sky."""
        mid = self.uid("m")
        self.add(f'<mask id="{mid}"><rect width="{W}" height="{H}" fill="black"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="white"/>'
                 f'<circle cx="{cx + r * phase * 1.6}" cy="{cy - r * 0.15}" r="{r * 0.92}" fill="black"/></mask>')
        self.add(f'<g mask="url(#{mid})"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
                 f'<circle cx="{cx + r * phase * 1.6}" cy="{cy - r * 0.15}" r="{r * 0.92}" fill="none" stroke="{INK}" stroke-width="2"/></g>')

    def box(self, x, y, w, h, d=0.0, front_gap=0, side_gap=2.0, top_gap=2.8, lw=1.1):
        """Shaded block, front face bottom-left at (x, y); side to the right in shade, top lit lightly."""
        if d:
            sd = f"M{x + w},{y} L{x + w + d},{y - d * 0.5} L{x + w + d},{y - h - d * 0.5} L{x + w},{y - h} Z"
            self.add(f'<path d="{sd}" fill="{PAPER}"/>')
            self.hatch(sd, angle=90, gap=side_gap, w=0.85, bbox=(x + w - 1, y - h - d, x + w + d + 1, y + 1)); self.path(sd, w=lw)
            tp = f"M{x},{y - h} L{x + w},{y - h} L{x + w + d},{y - h - d * 0.5} L{x + d},{y - h - d * 0.5} Z"
            self.add(f'<path d="{tp}" fill="{PAPER}"/>')
            if top_gap:
                self.hatch(tp, angle=0, gap=top_gap, w=0.5, bbox=(x, y - h - d, x + w + d, y - h))
            self.path(tp, w=lw)
        fr = f"M{x},{y} h{w} v{-h} h{-w} Z"
        self.add(f'<path d="{fr}" fill="{PAPER}"/>')
        if front_gap:
            self.hatch(fr, angle=0, gap=front_gap, w=0.45, bbox=(x, y - h, x + w, y))
        self.path(fr, w=lw)

    def tree(self, x, y, s=1.0):
        """Rounded tree: trunk and a crown of short curls, shaded on the right."""
        self.path(f"M{x - 2 * s:.1f},{y} L{x - 1.2 * s:.1f},{y - 22 * s:.1f} M{x + 2 * s:.1f},{y} L{x + 1.2 * s:.1f},{y - 22 * s:.1f}", w=1)
        cx, cy, r = x, y - 40 * s, 22 * s
        crown = f"M{cx - r},{cy} a{r},{r * 0.95} 0 1,1 {2 * r},0 a{r},{r * 0.95} 0 1,1 {-2 * r},0 Z"
        self.add(f'<path d="{crown}" fill="{PAPER}"/>')
        self.hatch(f"M{cx - r * 0.1},{cy - r} a{r},{r} 0 0,1 0,{2 * r} Z", angle=-60, gap=1.8, w=0.7, bbox=(cx - r, cy - r, cx + r, cy + r))
        for _ in range(int(26 * s)):
            a = self.r.uniform(0, 2 * math.pi); rr = r * self.r.uniform(0.85, 1.02)
            px, py = cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.95
            self.path(f"M{px - 3 * s:.1f},{py:.1f} q{3 * s:.1f},{-4 * s:.1f} {6 * s:.1f},0", w=0.8)

    def bird(self, x, y, s=1.0, w=1.2):
        self.path(f"M{x - 10 * s:.1f},{y - 2 * s:.1f} q{5 * s:.1f},{-6 * s:.1f} {10 * s:.1f},{2 * s:.1f} q{5 * s:.1f},{-8 * s:.1f} {11 * s:.1f},{-3 * s:.1f}", w=w)

    def dotted(self, pts, r=1.1, step=9):
        """Footpath of dots along a polyline."""
        out = []
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, by - ay); n = max(1, int(L / step))
            for i in range(n):
                t = i / n
                out.append(f'<circle cx="{ax + (bx - ax) * t:.1f}" cy="{ay + (by - ay) * t:.1f}" r="{r}"/>')
        self.add(f'<g fill="{INK}">{"".join(out)}</g>')

    def glow(self, x, y, r0=6, r1=22, n=3):
        for i in range(n):
            rr = r0 + (r1 - r0) * (i + 1) / n
            self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="none" stroke="{INK}" stroke-width="0.45" stroke-dasharray="1 2.6" opacity="{0.75 - i * 0.2:.2f}"/>')

    def render(self):
        defs = (f'<filter id="ink" filterUnits="userSpaceOnUse" x="-10" y="-10" width="{W + 20}" height="{H + 20}">'
                '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5" result="n"/>'
                '<feDisplacementMap in="SourceGraphic" in2="n" scale="1.1" xChannelSelector="R" yChannelSelector="G"/></filter>'
                f'<filter id="paper" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" seed="8"/>'
                '<feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.38  0 0 0 0 0.28  0.3 0 0 0 -0.12"/></filter>')
        body = "\n".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>'
                f'<rect width="{W}" height="{H}" fill="{PAPER}"/><g filter="url(#ink)">{body}</g>'
                f'<rect width="{W}" height="{H}" filter="url(#paper)"/></svg>')


def gauss(x, c, w, h):
    return h * math.exp(-((x - c) / w) ** 2)


# ======================================================================= scenes


def scene10():
    """My System No Longer Runs on Claude Alone: a great lighthouse far away on the horizon, a small cottage with a lit window close by."""
    s = Svg(10)
    # sea horizon and a few engraved sea lines
    hz = 360
    for i in range(14):
        y = hz + 6 + i * (3 + i * 0.9)
        x0 = s.r.uniform(0, 80); x1 = W - s.r.uniform(0, 80)
        segs = int(s.r.uniform(3, 7))
        xs = sorted([s.r.uniform(x0, x1) for _ in range(segs * 2)])
        for a, b in zip(xs[::2], xs[1::2]):
            s.poly([(a, y), (b, y)], w=0.55 + i * 0.02, op=0.85)
    s.poly([(0, hz), (W, hz)], w=0.8, op=0.9)
    # far headland with the lighthouse
    head = lambda x: hz - gauss(x, 980, 120, 34) - gauss(x, 1080, 90, 18)
    s.land(head, 820, 1200, hz, gap=3.2, light_w=0.45, shade_w=0.9, outline_w=0.9)
    lx, ly = 1000, head(1000) + 2
    tower = f"M{lx - 11},{ly} L{lx - 7},{ly - 92} L{lx + 7},{ly - 92} L{lx + 11},{ly} Z"
    s.add(f'<path d="{tower}" fill="{PAPER}"/>')
    s.hatch(f"M{lx + 1},{ly} L{lx + 1},{ly - 92} L{lx + 7},{ly - 92} L{lx + 11},{ly} Z", angle=90, gap=1.8, w=0.7, bbox=(lx - 12, ly - 100, lx + 12, ly))
    for yy in (ly - 30, ly - 60):
        s.poly([(lx - 10.2 + (ly - yy) * 0.045, yy), (lx + 10.2 - (ly - yy) * 0.045, yy)], w=2.4, c=INK)
    s.path(tower, w=1.0)
    s.path(f"M{lx - 10},{ly - 92} H{lx + 10} M{lx - 6},{ly - 92} V{ly - 106} H{lx + 6} V{ly - 92} M{lx - 8},{ly - 106} L{lx},{ly - 116} L{lx + 8},{ly - 106} Z", w=1.0, fill=PAPER)
    # the beam: two long fans of fine lines sweeping the sky
    by = ly - 99
    for side, a0, a1 in ((-1, 188, 200), (1, -8, 4)):
        for i in range(26):
            a = math.radians(a0 + (a1 - a0) * i / 25)
            L = s.r.uniform(430, 900) if side < 0 else s.r.uniform(150, 230)
            s.poly([(lx + 9 * math.cos(a), by + 9 * math.sin(a)), (lx + L * math.cos(a), by + L * math.sin(a))], w=0.35, op=0.55)
    # near shore: a dune bank with grass
    near = lambda x: 470 - gauss(x, 250, 260, 70) - gauss(x, 520, 180, 30) + max(0, x - 700) ** 2 / 900
    s.land(near, 0, 1000, H + 40, gap=4.6, fade=560)
    for gx in (60, 120, 430, 600, 660, 820):
        s.grass(gx, near(gx) + 2, n=11, h=13)
    s.stipple(0, 760, 545, H, 800, bias=2.5)
    # the cottage close by, lit window
    s.frame_house(210, near(250) + 6, 96, 62, side=34)
    # small figure walking home towards it
    s.figure(470, near(470) + 4, 0.95, "walk")
    return s


def scene12():
    """Every To-Do Has to Feed Something (Part 12): seven garden beds running to the horizon, one gone bare; a figure with a watering can beside it."""
    s = Svg(12)
    hz, vx, vy = 300, 640, 215
    # far hills and a small sun
    s.add(f'<circle cx="930" cy="150" r="30" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    for k in range(28):
        a = k * math.pi / 14
        r1, r2 = 38, 52 if k % 2 else 62
        s.path(f"M{930 + r1 * math.cos(a):.1f},{150 + r1 * math.sin(a):.1f} L{930 + r2 * math.cos(a):.1f},{150 + r2 * math.sin(a):.1f}", w=0.8)
    far = lambda x: 268 + 16 * math.sin(x / 150) + 9 * math.sin(x / 61 + 1)
    s.land(far, 0, W, hz + 2, gap=5.0, light_w=0.35, shade_w=0.8, outline_w=0.9)
    s.add(f'<rect x="0" y="{hz}" width="{W}" height="{H - hz}" fill="{PAPER}"/>')
    s.poly([(0, hz), (W, hz)], w=1.0)
    s.frame_house(214, hz + 3, 44, 27, side=16)
    for tx, ts in ((190, 0.6), (290, 0.5), (1040, 0.65), (1075, 0.5)):
        s.tree(tx, hz + 3, ts)
    # beds: edges run from the front of the picture to one vanishing point
    def at(xf, y):                       # xf = x at y = 600
        return vx + (xf - vx) * (y - vy) / (600 - vy)
    y0, y1, bare = hz + 16, 596, 4
    growth = [1.0, 0.62, 1.15, 0.8, 0, 1.05, 0.5]
    beds = [(vx - 700 + i * 200, vx - 700 + i * 200 + 142) for i in range(7)]
    for i, (a, b) in enumerate(beds):
        d = f"M{at(a, y0):.1f},{y0} L{at(b, y0):.1f},{y0} L{at(b, y1):.1f},{y1} L{at(a, y1):.1f},{y1} Z"
        if i != bare:
            # furrows across the bed, closer together with distance
            y = y0
            while y < y1:
                t = (y - y0) / (y1 - y0)
                s.poly([(at(a, y), y), ((at(a, y) + at(b, y)) / 2, y + 1 + 3 * t), (at(b, y), y)], w=0.4 + 0.5 * t, op=0.8)
                y += 3 + 7 * t
        s.path(d, w=1.1)
        side = f"M{at(b, y0):.1f},{y0} L{at(b, y1):.1f},{y1} L{at(b + 12, y1):.1f},{y1} L{at(b + 12, y0):.1f},{y0} Z"
        s.hatch(side, angle=0, gap=2.2, w=0.7, bbox=(at(b, y1) - 420 if at(b, y1) < vx else vx, y0, at(b + 12, y1) + 420, y1))
        # the crop, back to front
        y = y0 + 4
        while y < y1 - 2:
            t = (y - y0) / (y1 - y0)
            sc = 0.2 + 0.95 * t
            if i == bare:
                if s.r.random() < 0.5:   # cracks in dry soil
                    x = at(s.r.uniform(a + 20, b - 20), y)
                    s.path(f"M{x:.1f},{y:.1f} l{9 * sc:.1f},{4 * sc:.1f} l{7 * sc:.1f},{-3 * sc:.1f} m{-7 * sc:.1f},{3 * sc:.1f} l{3 * sc:.1f},{8 * sc:.1f}", w=0.5 + 0.4 * t, op=0.8)
            else:
                for fx in (0.2, 0.5, 0.8):
                    x = at(a + (b - a) * fx, y) + s.r.uniform(-2, 2) * sc
                    h = 34 * sc * growth[i] * s.r.uniform(0.85, 1.12)
                    s.path(f"M{x:.1f},{y:.1f} q{1.5 * sc:.1f},{-h / 2:.1f} 0,{-h:.1f}", w=0.7 + 0.7 * t)
                    for k in range(1, 4):
                        yy, L = y - h * k / 3.6, 11 * sc * (1.15 - k * 0.2)
                        for sg in (-1, 1):
                            s.path(f"M{x:.1f},{yy:.1f} q{sg * L * 0.5:.1f},{-L * 0.75:.1f} {sg * L:.1f},{-L * 0.35:.1f} q{-sg * L * 0.45:.1f},{L * 0.45:.1f} {-sg * L:.1f},{L * 0.35:.1f} Z", w=0.5 + 0.35 * t, fill=PAPER if sg < 0 else INK)
            y += 5 + 27 * t
    # the figure at the bare bed, watering can tipped over the soil
    fx, fy, fs = at(beds[bare][0] + 22, 500), 500, 2.1
    s.figure(fx, fy, fs, "stand")
    cx, cy = fx + 30, fy - 48
    s.path(f"M{fx + 6},{fy - 58} L{cx - 2},{cy - 10}", w=4.2, c=INK2)
    s.add(f'<g transform="translate({cx:.1f},{cy:.1f}) rotate(24)"><path d="M-9,-9 h18 v18 h-18 Z M9,5 L26,-7 l4,5 L9,9 Z" fill="{INK2}"/>'
          f'<path d="M-7,-9 a8,8 0 0,1 14,0" fill="none" stroke="{INK2}" stroke-width="2"/></g>')
    for k in range(6):
        s.path(f"M{cx + 29 + k * 1.6:.1f},{cy + 9 + k * 0.6:.1f} q{4 + k * 2:.1f},{12} {5 + k * 3.4:.1f},{34 + k * 1.5:.1f}", w=0.8, extra='stroke-dasharray="4 3"')
    s.stipple(0, W, 560, H, 420, bias=2.2)
    return s


def scene11():
    """Skills (Part 11): a workshop tool wall, every tool on its own peg; a figure hangs a new one onto its empty painted outline."""
    s = Svg(11)
    floor, py = 560, 368
    # back wall: faint planks that thin out towards the top
    for x in range(170, 1140, 30):
        top = 250 + s.r.uniform(0, 40)
        s.poly([(x + s.r.uniform(-1, 1), top), (x + s.r.uniform(-1, 1), floor)], w=0.4, op=0.45)
    # floor: engraved boards and stippled dust
    s.poly([(60, floor), (1140, floor)], w=1.2)
    for i in range(9):
        y = floor + 7 + i * (4 + i * 1.5)
        xs = sorted(s.r.uniform(40, 1160) for _ in range(10))
        for a, b in zip(xs[::2], xs[1::2]):
            s.poly([(a, y), (b, y)], w=0.5 + i * 0.03, op=0.8)
    s.stipple(80, 1120, floor + 4, H, 650, bias=2.2)
    # the rack: one long board with pegs
    s.box(200, 356, 880, 18, d=8, front_gap=2.6)
    def peg(px):
        s.path(f"M{px},356 V{py}", w=2.2)
        s.add(f'<circle cx="{px}" cy="{py}" r="2.6" fill="{INK2}"/>')

    def shape(d, bbox, angle=90, gap=2.4, w=0.6, lw=1.1):
        s.add(f'<path d="{d}" fill="{PAPER}"/>')
        s.hatch(d, angle=angle, gap=gap, w=w, bbox=bbox)
        s.path(d, w=lw)

    def saw(px):
        shape(f"M{px - 12},396 L{px + 12},396 L{px + 6},482 L{px - 4},482 Z", (px - 14, 394, px + 14, 484), gap=3.0, w=0.45)
        s.poly([(px - 12 + i * 0.09 * 9.6 + (1.6 if i % 2 else 0), 398 + i * 9.6 * 0.88) for i in range(10)], w=0.8)
        shape(f"M{px - 15},{py - 4} h30 v32 h-30 Z", (px - 16, py - 6, px + 16, 398), gap=2.0, w=0.7)
        s.add(f'<ellipse cx="{px}" cy="{py + 12}" rx="7" ry="9" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')

    def hammer(px, top=py, dx=0, dashed=False):
        x = px + dx
        if dashed:
            s.path(f"M{x - 3},{top + 2} V{top + 72} M{x + 3},{top + 2} V{top + 72} M{x - 20},{top + 72} h40 v15 h-40 Z", w=1.0, extra='stroke-dasharray="3 4"')
            return
        shape(f"M{x - 3},{top - 2} h6 v74 h-6 Z", (x - 4, top - 3, x + 4, top + 73), gap=2.0, w=0.5)
        shape(f"M{x - 20},{top + 72} h40 v15 h-40 Z", (x - 21, top + 71, x + 21, top + 88), gap=1.8, w=0.8)

    def chisel(px, L):
        shape(f"M{px - 5},{py - 3} h10 v34 h-10 Z", (px - 6, py - 4, px + 6, py + 32), gap=1.8, w=0.8)
        s.path(f"M{px - 5},{py + 31} h10", w=2)
        shape(f"M{px - 3},{py + 31} h6 v{L} l-3,5 l-3,-5 Z", (px - 4, py + 30, px + 4, py + 36 + L), gap=3.2, w=0.4)

    def dividers(px):
        s.path(f"M{px},{py + 4} L{px - 16},{py + 104} M{px},{py + 4} L{px + 16},{py + 104}", w=2.4)
        s.path(f"M{px - 10},{py + 62} Q{px},{py + 56} {px + 10},{py + 62}", w=1.1)
        s.add(f'<circle cx="{px}" cy="{py + 2}" r="6" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')

    def square(px):
        shape(f"M{px - 7},{py - 3} h13 v104 h-13 Z", (px - 8, py - 4, px + 7, py + 102), gap=2.0, w=0.75)
        shape(f"M{px + 6},{py + 87} h62 v14 h-62 Z", (px + 5, py + 86, px + 69, py + 102), angle=0, gap=4.5, w=0.4)
        for i in range(1, 8):
            s.path(f"M{px + 6 + i * 8},{py + 87} v4", w=0.7)

    def brush(px):
        shape(f"M{px - 3},{py - 2} h6 v52 h-6 Z", (px - 4, py - 3, px + 4, py + 51), gap=2.2, w=0.5)
        shape(f"M{px - 8},{py + 50} h16 v14 h-16 Z", (px - 9, py + 49, px + 9, py + 65), gap=1.6, w=0.8)
        bd = f"M{px - 8},{py + 64} h16 l2,34 h-20 Z"
        s.add(f'<path d="{bd}" fill="{PAPER}"/>'); s.path(bd, w=1.0)
        for i in range(9):
            s.path(f"M{px - 7 + i * 1.8},{py + 66} L{px - 9 + i * 2.3},{py + 96}", w=0.5)

    def mallet(px):
        shape(f"M{px - 3},{py - 2} h6 v64 h-6 Z", (px - 4, py - 3, px + 4, py + 63), gap=2.2, w=0.5)
        s.box(px - 22, py + 96, 44, 34, d=8, front_gap=3.4, side_gap=1.6)

    def rope(px):
        # a coil hung straight over the peg: many loose loops, each slightly off the last
        for i in range(9):
            rx, ry = 22 + s.r.uniform(-2, 2), 44 + s.r.uniform(-3, 3)
            cx, rot = px + s.r.uniform(-4, 4), s.r.uniform(-7, 7)
            s.add(f'<ellipse cx="{cx:.1f}" cy="{py + ry - 2:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({rot:.1f} {px} {py})" fill="none" stroke="{INK}" stroke-width="{s.r.uniform(0.7, 1.3):.2f}"/>')
        s.path(f"M{px + 4},{py + 80} q6,18 2,34 M{px - 3},{py + 82} q-4,14 -1,26", w=1.2)

    tools = [(270, saw), (360, hammer), (425, lambda p: chisel(p, 46)), (450, lambda p: chisel(p, 58)), (475, lambda p: chisel(p, 38)),
             (550, dividers), (620, square), (735, brush), (810, mallet), (900, rope), (1040, None)]
    for px, fn in tools:
        peg(px)
        if fn:
            fn(px)
    # the empty slot: a painted outline waiting for its tool
    hammer(1040, dashed=True)
    # the workbench under the rack
    s.box(230, 512, 480, 10, d=10, front_gap=0)
    for lx in (246, 682):
        shape(f"M{lx},512 h14 v{floor - 512} h-14 Z", (lx - 1, 511, lx + 15, floor), gap=2.0, w=0.8)
    s.box(392, 502, 70, 26, d=10, front_gap=3.2)
    # the figure, reaching up to hang a new tool on the last peg
    s.figure(1000, floor, 4.6, "arm")
    hammer(1046, top=384, dx=0)
    return s


def scene1():
    """My New Operating System for Work: loose pages blowing across a field, gathered into one cabinet with six drawers."""
    s = Svg(1)
    field = lambda x: 430 - gauss(x, 760, 380, 46) + gauss(x, 200, 200, 8)
    s.land(field, 0, W, H, gap=5.2, fade=580)
    s.stipple(0, W, 520, H, 1100, bias=2.4)
    for gx in (90, 180, 300, 980, 1080, 1150):
        s.grass(gx, field(gx) + 2, n=10, h=12)
    # the cabinet, standing in the grass
    cx, cy, cw, ch, cd = 760, field(760) + 8, 120, 150, 30
    side = f"M{cx + cw},{cy} L{cx + cw + cd},{cy - cd * 0.5} L{cx + cw + cd},{cy - ch - cd * 0.5} L{cx + cw},{cy - ch} Z"
    s.hatch(side, angle=90, gap=2.0, w=0.9, bbox=(cx, cy - ch - cd, cx + cw + cd, cy)); s.path(side, w=1.1)
    top = f"M{cx},{cy - ch} L{cx + cw},{cy - ch} L{cx + cw + cd},{cy - ch - cd * 0.5} L{cx + cd},{cy - ch - cd * 0.5} Z"
    s.hatch(top, angle=0, gap=2.6, w=0.5, bbox=(cx, cy - ch - cd, cx + cw + cd, cy - ch)); s.path(top, w=1.1)
    front = f"M{cx},{cy} L{cx + cw},{cy} L{cx + cw},{cy - ch} L{cx},{cy - ch} Z"
    s.add(f'<path d="{front}" fill="{PAPER}"/>'); s.path(front, w=1.3)
    dh = ch / 3
    for row in range(3):
        for col in range(2):
            x = cx + 6 + col * (cw / 2 - 3); y = cy - ch + 6 + row * dh
            dw, dhh = cw / 2 - 9, dh - 10
            s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{dw:.1f}" height="{dhh:.1f}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
            s.hatch(f"M{x},{y + dhh - 5} h{dw} v5 h{-dw} Z", angle=0, gap=1.4, w=0.6, bbox=(x, y, x + dw, y + dhh))
            s.add(f'<rect x="{x + dw / 2 - 8:.1f}" y="{y + 8:.1f}" width="16" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>')
            s.path(f"M{x + dw / 2 - 5:.1f},{y + dhh / 2 + 6:.1f} h10", w=1.6)
    # shadow on the ground
    s.hatch(f"M{cx + cw},{cy} L{cx + cw + cd},{cy - cd * 0.5} L{cx + cw + 150},{cy + 4} L{cx + cw + 60},{cy + 16} Z", angle=-8, gap=2.2, w=0.8, bbox=(cx, cy - 40, cx + cw + 160, cy + 20))
    # the figure, reaching to put a page in
    s.figure(720, cy + 1, 1.15, "arm")
    # pages blowing in from the left along a wind curve
    for i in range(16):
        t = i / 15
        px = 60 + t * 600 + s.r.uniform(-30, 30)
        py = 190 + math.sin(t * 3.1) * 70 - t * 30 + s.r.uniform(-35, 35)
        sc = 0.6 + t * 0.6
        ang = s.r.uniform(-50, 50)
        pw, ph = 26 * sc, 34 * sc
        lines = "".join(f'<path d="M{-pw / 2 + 4:.1f},{-ph / 2 + 7 + k * 5 * sc:.1f} h{pw - 8:.1f}" stroke="{INK}" stroke-width="0.5"/>' for k in range(int(ph / (5 * sc)) - 1))
        fold = f'<path d="M{pw / 2 - 7 * sc:.1f},{-ph / 2:.1f} v{7 * sc:.1f} h{7 * sc:.1f}" fill="none" stroke="{INK}" stroke-width="0.7"/>'
        s.add(f'<g transform="translate({px:.1f},{py:.1f}) rotate({ang:.0f})"><rect x="{-pw / 2:.1f}" y="{-ph / 2:.1f}" width="{pw:.1f}" height="{ph:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>{lines}{fold}</g>')
    # wind strokes
    for i in range(7):
        y0 = s.r.uniform(120, 330); x0 = s.r.uniform(20, 380)
        s.path(f"M{x0:.0f},{y0:.0f} q60,-14 120,0 t120,0", w=0.5, op=0.6)
    return s


def bez(p0, p1, p2, n=30):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def scene2():
    """One Month Later: people are not tasks. A hillside village at dusk, lit windows joined by footpaths, a figure with a lantern."""
    s = Svg(2)
    s.sky(0, 230, gap=4.4, w0=0.5, w1=0.08, holes=[(980, 90, 40)])
    s.moon(980, 90, 26, 0.4)
    far = lambda x: 330 - gauss(x, 300, 260, 60) - gauss(x, 900, 300, 40)
    s.land(far, 0, W, 420, gap=3.0, light_w=0.4, shade_w=0.8, shade_extra=False, outline_w=0.9)
    mid = lambda x: 420 - gauss(x, 760, 340, 70) + gauss(x, 150, 160, 10)
    s.land(mid, 0, W, 520, gap=4.0, light_w=0.5, shade_w=1.0, outline_w=1.1)
    near = lambda x: 540 - gauss(x, 250, 300, 40) + gauss(x, 1000, 200, 25)
    s.land(near, 0, W, H + 20, gap=5.0, fade=590)
    s.stipple(0, W, 575, H, 700, bias=2.4)
    houses = [(560, far(560) + 6, 30, 20, 9), (1030, far(1030) + 6, 28, 19, 8), (700, mid(700) + 5, 52, 34, 18),
              (930, mid(930) + 5, 46, 30, 15), (330, mid(330) + 6, 44, 28, 14), (140, near(140) + 6, 80, 50, 26)]
    for hx, hy, hw, hh, sd in houses:
        s.frame_house(hx, hy, hw, hh, side=sd, door=hw > 40)
    # footpaths between doors
    s.dotted(bez((200, near(200) + 4), (420, 470), (360, mid(360) + 6)), r=1.2)
    s.dotted(bez((390, mid(390) + 6), (560, 460), (720, mid(720) + 5)), r=1.0)
    s.dotted(bez((760, mid(760) + 5), (860, 420), (950, mid(950) + 5)), r=1.0)
    s.dotted(bez((720, mid(720)), (640, 330), (575, far(575) + 6)), r=0.8, step=8)
    s.dotted(bez((960, mid(960)), (1010, 340), (1040, far(1040) + 6)), r=0.8, step=8)
    for gx in (40, 520, 640, 1100, 1160):
        s.grass(gx, near(gx) + 2, n=10, h=12)
    s.tree(470, mid(470) + 4, 0.9); s.tree(1110, mid(1110) + 4, 1.1)
    # the walker with a lantern, on the near path
    fx = 300; fy = 488
    s.figure(fx, fy, 1.15, "lantern")
    s.glow(fx + 9, fy - 20, 4, 26, 4)
    s.add(f'<rect x="{fx + 6.5}" y="{fy - 24}" width="5" height="7" fill="{PAPER}" stroke="{INK2}" stroke-width="1"/>')
    return s


def dress_form(s, x, y, sc, coat_shape):
    """A tailor's dress form on a stand, wearing a coat. coat_shape: 'long' or 'short'."""
    def P(px, py):
        return x + px * sc, y + py * sc
    # stand
    s.path(f"M{P(0,0)[0]:.1f},{P(0,-160)[1]:.1f} V{P(0,0)[1]:.1f}", w=2.2)
    for dx in (-36, 36, -14, 14):
        s.path(f"M{P(0,-4)[0]:.1f},{P(0,-4)[1]:.1f} L{P(dx,6)[0]:.1f},{P(dx,6 if abs(dx)>20 else 0)[1]:.1f}", w=1.6)
    # torso
    if coat_shape == "long":
        body = [(-8,-330),(-30,-318),(-52,-300),(-50,-250),(-38,-200),(-42,-160),(-56,-110),(-60,-92),(60,-92),(56,-110),(42,-160),(38,-200),(50,-250),(52,-300),(30,-318),(8,-330)]
    else:
        body = [(-8,-330),(-34,-318),(-60,-302),(-58,-250),(-48,-210),(-50,-180),(-54,-150),(54,-150),(50,-180),(48,-210),(58,-250),(60,-302),(34,-318),(8,-330)]
    pts = [P(a, b) for a, b in body]
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"
    s.add(f'<path d="{d}" fill="{PAPER}"/>')
    bb = (x - 70 * sc, y - 340 * sc, x + 70 * sc, y)
    right = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in [P(14, -332)] + [P(a + 6, b) for a, b in body if a > 0][::-1] + [P(14, body[0][1])]) + " Z"
    right = f"M{P(10,-330)[0]:.1f},{P(10,-330)[1]:.1f} " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in [P(a, b) for a, b in body if a > 0]) + f" L{P(10, body[len(body)//2][1])[0]:.1f},{P(10, body[len(body)//2][1])[1]:.1f} Z"
    s.hatch(right, angle=75, gap=2.2, w=0.75, bbox=bb)
    s.hatch(d, angle=-20, gap=6, w=0.35, bbox=bb)
    s.path(d, w=1.4)
    # neck cap
    s.add(f'<ellipse cx="{x:.1f}" cy="{P(0,-336)[1]:.1f}" rx="{12 * sc:.1f}" ry="{6 * sc:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    # lapels, buttons, seams
    lo = body[len(body)//2][1]
    s.path(f"M{P(-8,-330)[0]:.1f},{P(-8,-330)[1]:.1f} L{P(4,-230)[0]:.1f},{P(4,-230)[1]:.1f} L{P(8,-330)[0]:.1f},{P(8,-330)[1]:.1f}", w=1.1)
    s.path(f"M{P(-8,-330)[0]:.1f},{P(-8,-330)[1]:.1f} L{P(-30,-280)[0]:.1f},{P(-30,-280)[1]:.1f} L{P(-14,-270)[0]:.1f},{P(-14,-270)[1]:.1f} L{P(4,-230)[0]:.1f},{P(4,-230)[1]:.1f}", w=1.0)
    s.path(f"M{P(4,-230)[0]:.1f},{P(4,-230)[1]:.1f} V{P(0,lo)[1]:.1f}", w=1.0)
    for by in range(-215, int(lo) + 10, 30):
        s.add(f'<circle cx="{P(-6,by)[0]:.1f}" cy="{P(0,by)[1]:.1f}" r="{2.6 * sc:.1f}" fill="{INK}"/>')
    # pins along the hem
    for k in range(7):
        px = -48 + k * 16
        a, b = P(px, lo - 6)
        s.path(f"M{a:.1f},{b:.1f} l{3 * sc:.1f},{-14 * sc:.1f}", w=0.8)
        s.add(f'<circle cx="{a + 3 * sc:.1f}" cy="{b - 14 * sc:.1f}" r="{2 * sc:.1f}" fill="{INK}"/>')
    # chalk line
    s.path(f"M{P(-50,lo-24)[0]:.1f},{P(0,lo-24)[1]:.1f} H{P(50,0)[0]:.1f}", w=0.7, extra='stroke-dasharray="5 4"')


def scene3():
    """The Real Test of a System Is Handing It to Someone Else: a fitting, not a template. Two coats on two different forms."""
    s = Svg(3)
    floor = 520
    # wall: very light vertical boards
    s.hatch(f"M0,0 H{W} V{floor} H0 Z", angle=90, gap=10, w=0.25, jitter=0.15, breaks=0.03)
    # a paper pattern pinned to the wall, a coat outline traced on it
    px, py, pw, ph = 880, 110, 190, 240
    s.add(f'<rect x="{px + 8}" y="{py + 8}" width="{pw}" height="{ph}" fill="{INK}" opacity="0.18"/>')
    s.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
    for k in range(1, 8):
        s.poly([(px, py + k * 30), (px + pw, py + k * 30)], w=0.25, op=0.6)
    s.path(f"M{px + 70},{py + 30} l-34,20 l8,140 h102 l8,-140 l-34,-20 l-25,60 Z", w=0.9, extra='stroke-dasharray="5 3"')
    for qx, qy in ((px + 8, py + 8), (px + pw - 8, py + 8), (px + 8, py + ph - 8), (px + pw - 8, py + ph - 8)):
        s.add(f'<circle cx="{qx}" cy="{qy}" r="3.2" fill="{INK}"/>')
    # floor boards in perspective
    s.add(f'<rect x="0" y="{floor}" width="{W}" height="{H - floor}" fill="{PAPER}"/>')
    for i in range(16):
        y = floor + (i ** 1.6) * 1.6
        if y > H: break
        s.poly([(0, y), (W, y)], w=0.5 + i * 0.05)
    for i in range(-12, 13):
        s.poly([(600 + i * 60, floor), (600 + i * 150, H)], w=0.45, op=0.7)
    s.poly([(0, floor), (W, floor)], w=1.4)
    # shadows
    s.hatch(f"M300,{floor + 40} q110,-24 240,6 q-80,20 -240,-6 Z", angle=-6, gap=2.2, w=0.8, bbox=(280, floor, 560, floor + 70))
    s.hatch(f"M690,{floor + 40} q90,-20 200,6 q-70,18 -200,-6 Z", angle=-6, gap=2.2, w=0.8, bbox=(670, floor, 900, floor + 70))
    dress_form(s, 380, floor + 36, 1.15, "long")
    dress_form(s, 760, floor + 36, 0.95, "short")
    # measuring tape draped between the two forms
    tape = bez((420, 230), (575, 420), (730, 250), 50)
    s.poly(tape, w=6.5, c=INK)
    s.poly([(x, y - 0.2) for x, y in tape], w=4.2, c=PAPER)
    for i, (x, y) in enumerate(tape[1:-1]):
        if i % 2 == 0:
            s.poly([(x, y - 1.8), (x, y + 1.0)], w=0.6)
    # table with scissors and a pincushion at the right
    s.box(950, floor + 10, 200, 14, 20, side_gap=1.6)
    for lx in (962, 1136):
        s.path(f"M{lx},{floor + 10} v70", w=3)
    sx, sy = 1010, floor - 8
    s.add(f'<g transform="translate({sx},{sy}) rotate(-14)" fill="none" stroke="{INK}" stroke-width="1.3"><circle cx="0" cy="0" r="7"/><circle cx="0" cy="18" r="7"/><path d="M6,3 L58,14 M6,15 L58,10"/></g>')
    s.add(f'<ellipse cx="1110" cy="{floor - 12}" rx="20" ry="13" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    s.hatch(f"M1110,{floor - 25} a20,13 0 0,1 0,26 Z", angle=60, gap=1.8, w=0.7, bbox=(1088, floor - 30, 1132, floor))
    for k in range(5):
        a = math.radians(-150 + k * 28)
        s.path(f"M{1110 + 10 * math.cos(a):.1f},{floor - 14 + 6 * math.sin(a):.1f} l{12 * math.cos(a):.1f},{12 * math.sin(a) - 6:.1f}", w=0.7)
    return s


def scene4():
    """The System Is Not Its Tools: a wooden ship in dry dock, one plank replaced, the shape kept."""
    s = Svg(4)
    ground = 500
    s.add(f'<rect x="0" y="{ground}" width="{W}" height="{H - ground}" fill="{PAPER}"/>')
    for i in range(18):
        y = ground + 4 + i * (2.5 + i * 0.5)
        s.poly([(0, y), (W, y)], w=0.4 + i * 0.04)
    s.stipple(0, W, ground + 50, H, 900, bias=2.2)
    s.poly([(0, ground), (W, ground)], w=1.3)
    # far dock wall
    s.hatch(f"M0,{ground - 40} H{W} V{ground} H0 Z", angle=0, gap=2.6, w=0.6, bbox=(0, ground - 40, W, ground))
    for x in range(0, W, 64):
        s.poly([(x + (ground % 32), ground - 40), (x + (ground % 32), ground)], w=0.6)
    s.poly([(0, ground - 40), (W, ground - 40)], w=1.1)
    # hull: top edge (gunwale) and keel line
    x0, x1 = 230, 900
    top = lambda x: 300 - 28 * ((x - 560) / 340) ** 2 + (14 if x > 860 else 0) * 0
    def keel(x):
        t = min(1, max(0, (x - x0) / (x1 - x0)))
        return 300 + 150 * max(0.0, 1 - abs(2 * t - 1) ** 3.2) ** 0.6
    xs = [x0 + i * 4 for i in range(int((x1 - x0) / 4) + 1)]
    hull = "M" + " L".join(f"{x:.1f},{top(x):.1f}" for x in xs) + " L" + " L".join(f"{x:.1f},{keel(x):.1f}" for x in xs[::-1]) + " Z"
    s.add(f'<path d="{hull}" fill="{PAPER}"/>')
    # planks: lines between top and keel, slightly curving
    planks = 11
    new_k = 6
    cid = s.clip(hull)
    for k in range(1, planks + 1):
        t = k / (planks + 1)
        pts = [(x, top(x) + (keel(x) - top(x)) * t) for x in xs]
        s.poly(pts, w=1.0, extra=f'clip-path="url(#{cid})"')
    # shading: darker toward the keel and the stern (right)
    for k in range(planks + 1):
        if k == new_k:
            continue
        t0, t1 = k / (planks + 1), (k + 1) / (planks + 1)
        band = "M" + " L".join(f"{x:.1f},{top(x) + (keel(x) - top(x)) * t0:.1f}" for x in xs) + " L" + " L".join(f"{x:.1f},{top(x) + (keel(x) - top(x)) * t1:.1f}" for x in xs[::-1]) + " Z"
        g = 4.2 - 2.6 * t1
        s.hatch(band, angle=-4, gap=max(1.5, g), w=0.55 + 0.4 * t1, bbox=(x0, 260, x1, 460))
    # the new plank: paper with a few nails, and a gap still to fill at its end
    t0, t1 = new_k / (planks + 1), (new_k + 1) / (planks + 1)
    for nx in range(330, 800, 46):
        ny = top(nx) + (keel(nx) - top(nx)) * (t0 + t1) / 2
        s.add(f'<circle cx="{nx}" cy="{ny:.1f}" r="1.6" fill="{INK}"/>')
    s.path(hull, w=1.6)
    s.poly([(x, top(x)) for x in xs], w=3)
    # masts and rigging
    for mx, mh in ((430, 210), (640, 250), (800, 170)):
        s.path(f"M{mx},{top(mx)} V{top(mx) - mh}", w=3)
        s.path(f"M{mx - 50},{top(mx) - mh * 0.75} H{mx + 50} M{mx - 38},{top(mx) - mh * 0.45} H{mx + 38}", w=1.6)
        for side in (-1, 1):
            s.path(f"M{mx},{top(mx) - mh} L{mx + side * 70},{top(mx + side * 70) if x0 < mx + side * 70 < x1 else top(mx)}", w=0.5)
    s.path(f"M{x0},{top(x0)} L{x0 - 110},{top(x0) - 46}", w=2.4)
    s.path(f"M{x0 - 110},{top(x0) - 46} L430,{top(430) - 210} L640,{top(640) - 250} L800,{top(800) - 170} L{x1},{top(x1) - 10}", w=0.5)
    # props holding the hull upright
    for px, side in ((300, -1), (420, -1), (560, -1), (700, 1), (820, 1)):
        hy = keel(px) - 30
        s.path(f"M{px},{hy:.1f} L{px + side * 60},{ground + 8}", w=4, c=INK)
        s.path(f"M{px},{hy:.1f} L{px + side * 60},{ground + 8}", w=1.6, c=PAPER)
    for bx in range(340, 820, 70):
        hgt = ground + 6 - keel(bx)
        if hgt < 70:
            s.box(bx - 16, ground + 6, 32, hgt, 8, side_gap=1.5)
    # hull shadow on the ground
    s.hatch(f"M260,{ground + 10} q300,40 700,4 q-320,30 -700,-4 Z", angle=-3, gap=2, w=0.8, bbox=(250, ground, 980, ground + 60))
    # stack of planks and the shipwright carrying one
    for i in range(6):
        s.box(1000 + (i % 2) * 6, ground + 50 - i * 9, 150, 9, 14, side_gap=1.4, top_gap=0)
    fy = ground + 92
    s.figure(960, fy, 1.4, "walk")
    s.add(f'<g transform="translate(960,{fy - 44}) rotate(-6)"><rect x="-80" y="-4" width="150" height="8" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/></g>')
    s.hatch(f"M955,{fy} l60,5 l-2,4 l-60,-4 Z", angle=0, gap=1.4, w=0.7, bbox=(950, fy - 4, 1020, fy + 12))
    return s


def scene5():
    """An Audit Found 55% Was Overdue: a town square, a clock tower whose clock has stopped, a postbox spilling letters."""
    s = Svg(5)
    ground = 470
    s.add(f'<rect x="0" y="{ground}" width="{W}" height="{H - ground}" fill="{PAPER}"/>')
    # paving in perspective
    vx = 620
    for i in range(-20, 21):
        s.poly([(vx + i * 30, ground), (vx + i * 120, H)], w=0.5, op=0.75)
    for i in range(14):
        y = ground + (i ** 1.7) * 1.4
        if y > H: break
        s.poly([(0, y), (W, y)], w=0.5 + i * 0.04)
    s.stipple(0, W, ground + 60, H, 700, bias=2.6)
    # buildings along the back of the square, low
    for bx, bw, bh, d in ((0, 200, 120, 0), (190, 150, 90, 0), (870, 170, 110, 0), (1030, 170, 140, 0)):
        s.box(bx, ground, bw, bh, d, front_gap=4.5)
        for wx in range(bx + 22, bx + bw - 20, 38):
            s.add(f'<rect x="{wx}" y="{ground - bh + 26}" width="14" height="22" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>')
            s.hatch(f"M{wx},{ground - bh + 26} h14 v22 h-14 Z", angle=90, gap=1.6, w=0.6, bbox=(wx, ground - bh, wx + 14, ground))
        s.path(f"M{bx - 4},{ground - bh} h{bw + 8}", w=2)
    # the tower
    tx, tw, th, td = 520, 120, 210, 40
    s.box(tx, ground, tw, th, td, front_gap=0, side_gap=1.8)
    for yy in range(ground - 20, ground - th, -22):
        s.path(f"M{tx},{yy} h{tw}", w=0.4)
        off = 0 if (yy // 22) % 2 else tw / 2
        for xx in range(int(tx + 30 + off) % 60 + tx, tx + tw, 60):
            pass
    s.path(f"M{tx + tw / 2 - 14},{ground} v-48 a14,14 0 0,1 28,0 v48 Z", w=1.2)
    s.hatch(f"M{tx + tw / 2 - 14},{ground} v-48 a14,14 0 0,1 28,0 v48 Z", angle=90, gap=1.6, w=0.8, bbox=(tx, ground - 70, tx + tw, ground))
    # belfry + spire
    by = ground - th
    s.box(tx + 10, by, tw - 20, 70, td * 0.8, side_gap=1.6)
    for k in range(2):
        ax = tx + 26 + k * 40
        s.path(f"M{ax},{by - 6} v-40 a12,12 0 0,1 24,0 v40 Z", w=1.0)
        s.hatch(f"M{ax},{by - 6} v-40 a12,12 0 0,1 24,0 v40 Z", angle=90, gap=1.5, w=0.9, bbox=(ax, by - 70, ax + 24, by))
    sp = f"M{tx + 4},{by - 70} L{tx + tw / 2 + 10},{by - 200} L{tx + tw + td * 0.8},{by - 70 - td * 0.4} L{tx + tw - 4},{by - 70} Z"
    s.add(f'<path d="{sp}" fill="{PAPER}"/>')
    s.hatch(f"M{tx + tw / 2 + 10},{by - 200} L{tx + tw + td * 0.8},{by - 70 - td * 0.4} L{tx + tw - 4},{by - 70} Z", angle=70, gap=1.7, w=0.8, bbox=(tx, by - 210, tx + tw + td, by - 60))
    s.hatch(f"M{tx + 4},{by - 70} L{tx + tw / 2 + 10},{by - 200} L{tx + tw - 4},{by - 70} Z", angle=-60, gap=4, w=0.45, bbox=(tx, by - 210, tx + tw, by - 60))
    s.path(sp, w=1.2)
    s.path(f"M{tx + tw / 2 + 10},{by - 200} v-24 M{tx + tw / 2 + 2},{by - 214} h16", w=1.4)
    # clock face, stopped
    cx, cy, r = tx + tw / 2, ground - th + 82, 40
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r + 6}" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
    for k in range(12):
        a = k * math.pi / 6
        s.path(f"M{cx + (r - 7) * math.sin(a):.1f},{cy - (r - 7) * math.cos(a):.1f} L{cx + (r - 1) * math.sin(a):.1f},{cy - (r - 1) * math.cos(a):.1f}", w=2 if k % 3 == 0 else 1)
    s.path(f"M{cx},{cy} L{cx - 16},{cy - 12} M{cx},{cy} L{cx + 5},{cy + 30}", w=2.6)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{INK}"/>')
    # a crack across the glass
    s.path(f"M{cx + 12},{cy - r + 2} l-6,14 l8,8 l-10,16", w=0.7)
    # tower shadow across the square
    s.hatch(f"M{tx + tw},{ground} L{tx + tw + td},{ground - td * 0.5} L{tx + tw + 300},{ground + 30} L{tx + tw + 180},{ground + 60} Z", angle=-10, gap=2.2, w=0.8, bbox=(tx, ground - 30, tx + tw + 320, ground + 70))
    # the figure looking up
    s.figure(430, ground + 70, 1.3, "stand")
    # postbox with letters spilling out
    px, py = 300, ground + 74
    pb = f"M{px - 18},{py} v-74 a18,12 0 0,1 36,0 v74 Z"
    s.add(f'<path d="{pb}" fill="{PAPER}"/>')
    s.hatch(f"M{px + 4},{py} v-80 a18,12 0 0,1 14,6 v74 Z", angle=90, gap=1.5, w=0.9, bbox=(px - 20, py - 90, px + 20, py))
    s.path(pb, w=1.3)
    s.path(f"M{px - 12},{py - 58} h24", w=2.4)
    s.path(f"M{px - 22},{py - 74} a22,10 0 0,1 44,0", w=1.6)
    for i in range(13):
        lx = px - 70 + s.r.uniform(-30, 120); ly = py + s.r.uniform(-6, 22) if i > 3 else py - 58 - i * 3
        if i <= 3:
            lx = px - 8 + i * 4
        ang = s.r.uniform(-40, 40)
        s.add(f'<g transform="translate({lx:.1f},{ly:.1f}) rotate({ang:.0f})"><rect x="-11" y="-7" width="22" height="14" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/><path d="M-11,-7 L0,1 L11,-7" fill="none" stroke="{INK}" stroke-width="0.6"/></g>')
    return s


def scene6():
    """Closes the Day Without Me: a shop on an empty street at night, its shutter coming down on its own, the owner walking home."""
    s = Svg(6)
    s.sky(0, 340, gap=3.4, w0=0.75, w1=0.15, holes=[(170, 110, 46)])
    s.moon(170, 110, 30, 0.35)
    for _ in range(26):
        x, y = s.r.uniform(260, W), s.r.uniform(20, 250)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s.r.uniform(1.2, 2.2):.1f}" fill="{PAPER}"/>')
    street = 470
    # far row of dark houses
    xs = 0
    while xs < W:
        bw = s.r.uniform(70, 140); bh = s.r.uniform(60, 120)
        if not (400 < xs < 880):
            d = f"M{xs},{street - 20} v{-bh} l{bw / 2},{-bh * 0.3} l{bw / 2},{bh * 0.3} v{bh} Z"
            s.add(f'<path d="{d}" fill="{PAPER}"/>')
            s.hatch(d, angle=90, gap=1.9, w=0.8, bbox=(xs, street - 200, xs + bw, street))
            s.path(d, w=1)
        xs += bw
    # the shop
    sx, sw, sh, sd = 420, 400, 240, 60
    s.box(sx, street, sw, sh, sd, front_gap=5, side_gap=1.6)
    roof = f"M{sx - 14},{street - sh} L{sx + sw / 2 + 10},{street - sh - 70} L{sx + sw + 14},{street - sh} Z"
    s.add(f'<path d="{roof}" fill="{PAPER}"/>')
    s.hatch(roof, angle=-20, gap=2.0, w=0.8, bbox=(sx - 20, street - sh - 80, sx + sw + 20, street - sh))
    s.path(roof, w=1.2)
    s.add(f'<rect x="{sx + 110}" y="{street - sh + 22}" width="180" height="30" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    s.path(f"M{sx + 130},{street - sh + 37} h140", w=0.6, extra='stroke-dasharray="6 3"')
    # shopfront opening with the shutter two-thirds down; lit gap at the bottom
    ox, oy, ow, oh = sx + 40, street, sw - 80, 150
    low = 108
    s.add(f'<rect x="{ox}" y="{oy - oh}" width="{ow}" height="{oh}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    for yy in range(int(oy - oh) + 4, int(oy - oh + low), 5):
        s.poly([(ox, yy), (ox + ow, yy)], w=1.2)
        s.poly([(ox, yy + 2.2), (ox + ow, yy + 2.2)], w=0.4)
    s.path(f"M{ox},{oy - oh + low} h{ow}", w=2.4)
    s.path(f"M{ox + ow / 2 - 12},{oy - oh + low} v6 h24 v-6", w=1.4)
    s.glow(ox + ow / 2, oy - 18, 20, 70, 3)
    # pulley gear and cord on the side
    gx, gy, gr = sx + sw + 18, street - sh + 30, 16
    teeth = " ".join(f"L{gx + (gr + (3 if k % 2 else 0)) * math.cos(k * math.pi / 8):.1f},{gy + (gr + (3 if k % 2 else 0)) * math.sin(k * math.pi / 8):.1f}" for k in range(16))
    s.path("M" + teeth[1:] + " Z", w=1.2, fill=PAPER)
    s.add(f'<circle cx="{gx}" cy="{gy}" r="4" fill="{INK}"/>')
    s.path(f"M{gx - gr},{gy} V{oy - oh + low} H{ox + ow}", w=0.8)
    s.path(f"M{gx + 8},{gy - 28} a24,24 0 0,1 18,28", w=0.8)
    s.path(f"M{gx + 26},{gy} l-5,-6 m5,6 l3,-7", w=0.8)
    # street
    s.add(f'<rect x="0" y="{street}" width="{W}" height="{H - street}" fill="{PAPER}"/>')
    for i in range(12):
        y = street + 4 + i * (3 + i * 0.9)
        s.poly([(0, y), (W, y)], w=0.4 + i * 0.05)
    s.poly([(0, street), (W, street)], w=1.3)
    # lamp post and the owner walking away along the street
    lx = 1010
    s.path(f"M{lx},{street + 10} V{street - 190}", w=3)
    s.path(f"M{lx - 12},{street - 190} h24 l-5,-22 h-14 Z", w=1.2, fill=PAPER)
    s.glow(lx, street - 200, 10, 60, 4)
    s.figure(1080, street + 30, 0.9, "walk")
    s.hatch(f"M1080,{street + 30} l40,6 l-2,3 l-40,-4 Z", angle=0, gap=1.4, w=0.7, bbox=(1070, street + 25, 1130, street + 42))
    return s


def scene7():
    """Run Your Own AI Assistant on WhatsApp: a figure on a far hill sends a pigeon across the valley to a house with a lit window."""
    s = Svg(7)
    hill_l = lambda x: 300 + (x / 500) ** 2 * 260 - gauss(x, 120, 150, 30)
    hill_r = lambda x: 360 + ((1200 - x) / 520) ** 2 * 200 - gauss(x, 1060, 160, 30)
    far = lambda x: 420 - gauss(x, 650, 260, 50) - gauss(x, 900, 200, 30)
    s.land(far, 300, 1000, H, gap=3.4, light_w=0.4, shade_w=0.9, outline_w=0.9, fade=520)
    s.tree(600, far(600) + 30, 0.5); s.tree(700, far(700) + 50, 0.6); s.tree(560, far(560) + 70, 0.55)
    s.land(hill_r, 640, W, H + 20, gap=4.6, fade=560)
    s.land(hill_l, 0, 620, H + 20, gap=4.8, fade=560)
    s.stipple(0, 560, 560, H, 500, bias=2.4)
    s.stipple(700, W, 560, H, 500, bias=2.4)
    # sender on the left hilltop, arm up
    fx = 140
    s.figure(fx, hill_l(fx) + 3, 1.3, "arm")
    s.grass(90, hill_l(90) + 2, 10, 12); s.grass(220, hill_l(220) + 2, 10, 12)
    # the house on the right hill, lit window
    hx = 990
    s.frame_house(hx, hill_r(hx + 40) + 6, 90, 58, side=30)
    s.tree(1140, hill_r(1140) + 4, 1.0)
    # flight path: dotted arc, with the pigeon partway
    arc = bez((fx + 14, hill_l(fx) - 60), (560, 30), (hx + 30, hill_r(hx) - 110), 60)
    s.dotted(arc[3:-4], r=1.0, step=11)
    bx, by = arc[24]
    # pigeon, wings up, drawn a little larger
    s.add(f'<g transform="translate({bx:.1f},{by:.1f}) scale(1.6)" fill="{INK2}"><path d="M-14,2 C-8,-2 -2,-1 4,0 C8,-4 12,-4 14,-2 L11,0 C10,4 4,6 -4,5 L-14,8 Z"/>'
          f'<path d="M-4,0 C-6,-14 -2,-22 6,-26 C4,-16 4,-8 2,0 Z"/><path d="M0,1 C6,-10 14,-14 22,-14 C16,-8 10,-2 4,2 Z" opacity="0.85"/></g>')
    s.path(f"M{bx + 8:.1f},{by + 6:.1f} l6,4", w=1)
    s.bird(800, 120, 0.6, 0.8); s.bird(830, 140, 0.5, 0.7)
    return s


def scene8():
    """Neat Books and a Real Financial Plan: a figure on a rise reads a map; the road is marked to a distant town; a strongbox beside."""
    s = Svg(8)
    far = lambda x: 300 - gauss(x, 900, 260, 40) - gauss(x, 500, 300, 20)
    mid = lambda x: 380 - gauss(x, 650, 300, 40) + gauss(x, 1100, 200, 10)
    near = lambda x: 470 - gauss(x, 220, 260, 90) + gauss(x, 900, 300, 30)
    s.land(far, 0, W, 400, gap=3.0, light_w=0.4, shade_w=0.8, shade_extra=False, outline_w=0.9)
    # the distant town on the far ridge
    for i, tx in enumerate(range(880, 1000, 22)):
        hh = 12 + (i * 7) % 10
        s.frame_house(tx, far(tx) + 3, 16, hh, roof=0.6, lit=False, door=False, side=5)
    s.path(f"M940,{far(940) - 30} v-26 M934,{far(940) - 48} h12", w=1.2)
    s.land(mid, 0, W, 480, gap=3.8, light_w=0.5, shade_w=1.0, outline_w=1.1)
    s.land(near, 0, W, H + 20, gap=5.0, fade=580)
    s.stipple(0, W, 570, H, 800, bias=2.4)
    # the marked road: winds from the rise down and across to the town
    road = bez((260, near(260) + 6), (520, 520), (640, mid(640) + 8), 30) + bez((640, mid(640) + 8), (820, 330), (900, far(900) + 4), 30)[1:]
    s.dotted(road, r=1.3, step=10)
    for (x, y) in (road[30], road[45]):
        s.path(f"M{x - 5:.1f},{y - 5:.1f} l10,10 m0,-10 l-10,10", w=1.3)
    s.tree(380, near(380) + 4, 1.0); s.tree(760, mid(760) + 4, 0.7); s.tree(1080, mid(1080) + 4, 0.8)
    # figure with the big map
    fx, fy = 200, near(200) + 4
    s.figure(fx, fy, 1.5, "stand")
    mp = [(fx - 26, fy - 44), (fx + 30, fy - 48), (fx + 33, fy - 20), (fx - 24, fy - 17)]
    s.poly(mp, w=1.2, fill=PAPER, close=True)
    s.path(f"M{fx + 2},{fy - 46} L{fx + 4},{fy - 18} M{fx - 11},{fy - 45} l2,28 M{fx + 16},{fy - 47} l2,28", w=0.5)
    s.path(f"M{fx - 20},{fy - 22} q12,-8 18,-12 t22,-10", w=0.8, extra='stroke-dasharray="2 2"')
    # rock with a strongbox and a closed ledger
    rx, ry = 300, near(300) + 8
    rock = f"M{rx - 10},{ry} q-4,-24 20,-30 q40,-6 62,6 q12,12 8,24 Z"
    s.add(f'<path d="{rock}" fill="{PAPER}"/>')
    s.hatch(rock, angle=-50, gap=2.0, w=0.8, bbox=(rx - 20, ry - 40, rx + 90, ry))
    s.path(rock, w=1.2)
    s.box(rx + 4, ry - 28, 44, 24, 14, front_gap=1.6, side_gap=1.2, top_gap=1.6)
    for bx2 in (rx + 14, rx + 38):
        s.path(f"M{bx2},{ry - 28} v-24", w=2.4)
    s.add(f'<rect x="{rx + 21}" y="{ry - 46}" width="10" height="10" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    s.add(f'<circle cx="{rx + 26}" cy="{ry - 41}" r="2" fill="{INK}"/>')
    s.box(rx + 58, ry - 30, 26, 6, 10, side_gap=1.2, top_gap=1.6)
    return s


def scene9():
    """One Screen for All My AI Agents: a signal box above many tracks, every train and signal in view."""
    s = Svg(9)
    hz = 300
    vx = 820
    # sky is empty paper; ground in perspective
    s.add(f'<rect x="0" y="{hz}" width="{W}" height="{H - hz}" fill="{PAPER}"/>')
    for i in range(8):
        y = hz + 2 + (i ** 2) * 1.2
        s.poly([(0, y), (W, y)], w=0.35, op=0.7)
    s.stipple(0, W, hz + 10, H, 2600, bias=1.6)
    s.poly([(0, hz), (W, hz)], w=1)
    s.tree(1120, hz + 4, 0.6); s.tree(1160, hz + 6, 0.5); s.tree(80, hz + 4, 0.55)
    # parallel tracks converging to the vanishing point
    rails = []
    tracks = [-520, -300, -80, 140, 360]
    for c in tracks:
        for g in (-46, 46):
            bx = vx + c * 2.2 + g
            rails.append(bx)
            s.poly([(vx + (bx - vx) * 0.04, hz), (bx, H)], w=1.6)
        # sleepers
        for k in range(1, 30):
            t = (k / 30) ** 2.1
            y = hz + (H - hz) * t
            if y < hz + 4: continue
            xa = vx + (vx + c * 2.2 - 60 - vx) * t; xb = vx + (vx + c * 2.2 + 60 - vx) * t
            s.poly([(xa, y), (xb, y)], w=0.6 + 2.6 * t)
    def at(c, t):
        return vx + c * 2.2 * t, hz + (H - hz) * t
    # trains: simple engraved carriages on two tracks
    for c, t0, n in ((-80, 0.32, 4), (360, 0.18, 3)):
        for k in range(n):
            t = t0 + k * 0.035
            x, y = at(c, t)
            sc = t * 2.6
            w, h = 70 * sc, 34 * sc
            s.box(x - w / 2, y - 3 * sc, w, h, 10 * sc, front_gap=0, side_gap=1.6)
            for wx in range(3):
                s.add(f'<rect x="{x - w / 2 + 8 * sc + wx * 20 * sc:.1f}" y="{y - h + 5 * sc:.1f}" width="{12 * sc:.1f}" height="{9 * sc:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>')
    # signal posts with lamps
    for c, t, up in ((-300, 0.55, True), (140, 0.45, False), (-520, 0.3, False), (360, 0.62, True)):
        x, y = at(c, t)
        x += 70 * t * 2.2
        hgt = 220 * t
        s.path(f"M{x:.1f},{y:.1f} V{y - hgt:.1f}", w=1 + 2 * t)
        arm = f"M{x:.1f},{y - hgt + 6 * t:.1f} l{40 * t:.1f},{(-14 if up else 0) * t:.1f}"
        s.path(arm, w=4 * t + 1)
        s.add(f'<circle cx="{x:.1f}" cy="{y - hgt - 8 * t:.1f}" r="{7 * t + 2:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')
        s.glow(x, y - hgt - 8 * t, 10 * t + 3, 34 * t + 8, 3)
    # the signal box on stilts, front left
    bx, by, bw, bh, bd = 90, 470, 260, 110, 50
    for lx in (bx + 10, bx + 90, bx + 170, bx + 250):
        s.path(f"M{lx},{by + 120} V{by}", w=4)
    s.path(f"M{bx + 10},{by + 120} L{bx + 90},{by} M{bx + 90},{by + 120} L{bx + 170},{by} M{bx + 170},{by + 120} L{bx + 250},{by}", w=1.4)
    s.box(bx, by, bw, bh, bd, front_gap=0, side_gap=1.8)
    # big windows, lit, with the row of levers and the lamp board showing inside
    s.add(f'<rect x="{bx + 14}" y="{by - bh + 14}" width="{bw - 28}" height="{bh - 40}" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    for k in range(1, 5):
        s.path(f"M{bx + 14 + k * (bw - 28) / 5:.1f},{by - bh + 14} v{bh - 40}", w=1.2)
    for k in range(14):
        lx = bx + 26 + k * 16
        s.path(f"M{lx},{by - 26} l{(-6 if k % 3 else 6)},-30", w=1.6)
    for k in range(9):
        s.add(f'<circle cx="{bx + 40 + k * 22}" cy="{by - bh + 26}" r="3" fill="{INK if k % 3 else PAPER}" stroke="{INK}" stroke-width="0.8"/>')
    s.path(f"M{bx + 30},{by - bh + 26} H{bx + 230}", w=0.5)
    s.figure(bx + 150, by - 26, 1.0, "arm")
    roof = f"M{bx - 16},{by - bh} L{bx + bw / 2},{by - bh - 60} L{bx + bw + bd + 10},{by - bh - bd * 0.5} L{bx + bw + 16},{by - bh} Z"
    s.add(f'<path d="{roof}" fill="{PAPER}"/>')
    s.hatch(roof, angle=-24, gap=1.9, w=0.85, bbox=(bx - 20, by - bh - 70, bx + bw + bd + 20, by - bh))
    s.path(roof, w=1.3)
    # stairs
    s.path(f"M{bx + bw + 10},{by + 120} L{bx + bw + 70},{by + 6}", w=1.8)
    for k in range(10):
        t = k / 10
        s.path(f"M{bx + bw + 10 + 60 * t:.1f},{by + 120 - 114 * t:.1f} h-18", w=1)
    return s


def scene0():
    """FounderOS hub page: one house on a hill, day on the left and night on the right; the figure at the door sends out
    many carrier pigeons at once (agents in parallel), and on the night side a windmill keeps turning on its own."""
    s = Svg(100)
    # ---- sky: paper by day on the left, engraved night thickening to the right
    mx, my, mr = 1060, 92, 30
    y = 0
    while y < 360:
        t = y / 360
        xs = 380
        while xs < W:
            xe = min(W, xs + s.r.uniform(40, 200))
            u = (xs - 380) / (W - 380)                       # 0 at dusk edge, 1 at the right
            w = (0.12 + 0.95 * u ** 1.2) * (1 - t * 0.8)
            segs = [(xs, xe)]
            if abs(y - my) < mr + 10:
                dx = math.sqrt((mr + 10) ** 2 - (y - my) ** 2)
                segs = [(a, b) for a, b in ((xs, min(xe, mx - dx)), (max(xs, mx + dx), xe)) if b - a > 1]
            for a, b in segs:
                if s.r.random() < 0.25 + u * 0.75 - t * 0.3 and w > 0.1:
                    s.poly([(a, y + s.r.uniform(-.3, .3)), (b, y + s.r.uniform(-.3, .3))], w=w)
            xs = xe + s.r.uniform(2, 7)
        y += 3.4 * (1 + t * 0.7)
    s.moon(mx, my, mr, 0.35)
    for _ in range(22):
        x, yy = s.r.uniform(860, W - 10), s.r.uniform(15, 230)
        if math.hypot(x - mx, yy - my) > mr + 16:
            s.add(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{s.r.uniform(1.1, 2.0):.1f}" fill="{PAPER}"/>')
    # sun on the day side: alternating long and short rays, like the engraved sun in the page diagram
    sx, sy = 150, 120
    s.add(f'<circle cx="{sx}" cy="{sy}" r="26" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    s.add(f'<circle cx="{sx}" cy="{sy}" r="21" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    for i in range(48):
        a = i * math.pi * 2 / 48
        r1, r2 = 33, (52 if i % 2 == 0 else 43)
        s.poly([(sx + r1 * math.cos(a), sy + r1 * math.sin(a)), (sx + r2 * math.cos(a), sy + r2 * math.sin(a))], w=1.0 if i % 2 == 0 else 0.6)
    # ---- far hills along the horizon
    far = lambda x: 372 - gauss(x, 180, 160, 26) - gauss(x, 470, 140, 14) - gauss(x, 860, 170, 30) - gauss(x, 1120, 120, 18)
    s.land(far, 0, W, 470, gap=3.0, light_w=0.35, shade_w=0.75, outline_w=0.8)
    # ---- right knoll with the windmill and the village (night side)
    knoll = lambda x: 410 - gauss(x, 960, 150, 52)
    s.land(knoll, 760, W, H + 30, gap=3.4, light_w=0.45, shade_w=1.0, outline_w=1.0)
    wx, wy = 965, knoll(965) + 4
    tw = f"M{wx - 20},{wy} L{wx - 12},{wy - 92} L{wx + 12},{wy - 92} L{wx + 20},{wy} Z"
    s.add(f'<path d="{tw}" fill="{PAPER}"/>')
    s.hatch(f"M{wx + 2},{wy} L{wx + 2},{wy - 92} L{wx + 12},{wy - 92} L{wx + 20},{wy} Z", angle=90, gap=1.7, w=0.8, bbox=(wx - 22, wy - 100, wx + 22, wy))
    s.path(tw, w=1.1)
    s.add(f'<rect x="{wx - 7}" y="{wy - 60}" width="8" height="11" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>')
    s.glow(wx - 3, wy - 54, 6, 18, 2)
    s.path(f"M{wx - 15},{wy - 92} Q{wx},{wy - 116} {wx + 15},{wy - 92} Z", w=1.1, fill=PAPER)
    hx, hy = wx - 2, wy - 100
    for k in range(4):   # four sails, caught mid-turn
        a = math.radians(28 + k * 90)
        ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        p0 = (hx + ux * 8, hy + uy * 8); p1 = (hx + ux * 78, hy + uy * 78)
        s.poly([(hx, hy), p1], w=1.4)
        q = [(p0[0] + nx * 1, p0[1] + ny * 1), (p1[0] + nx * 1, p1[1] + ny * 1), (p1[0] + nx * 15, p1[1] + ny * 15), (p0[0] + nx * 15 + ux * 14, p0[1] + ny * 15 + uy * 14)]
        s.poly(q, w=0.9, close=True, fill=PAPER)
        for j in range(1, 6):
            f = 0.12 + j * 0.15
            s.poly([(hx + ux * 78 * f + nx, hy + uy * 78 * f + ny), (hx + ux * 78 * f + nx * 15, hy + uy * 78 * f + ny * 15)], w=0.6)
        s.poly([(p0[0] + nx * 8, p0[1] + ny * 8), (p1[0] + nx * 8, p1[1] + ny * 8)], w=0.5)
    s.add(f'<circle cx="{hx}" cy="{hy}" r="3.2" fill="{INK}"/>')
    # motion arc: it keeps turning on its own
    s.path(f"M{hx + 58},{hy - 66} A88,88 0 0,1 {hx + 90},{hy - 8}", w=0.6, op=0.7, extra='stroke-dasharray="2 4"')
    s.path(f"M{hx + 90},{hy - 8} l-6,-5 m6,5 l2,-7", w=0.7, op=0.8)
    for vx, vw, vh in ((850, 34, 22), (1065, 38, 24), (1120, 30, 20)):
        s.frame_house(vx, knoll(vx + vw / 2) + 5, vw, vh, side=10, door=False)
    # ---- the main hill with the house
    hill = lambda x: 452 - gauss(x, 560, 230, 128) + gauss(x, 160, 120, 10) + max(0, x - 820) ** 2 / 2200
    s.land(hill, 0, W, H + 30, gap=4.8, fade=560)
    s.stipple(0, W, 540, H, 1300, bias=2.4)
    for gx in (70, 150, 250, 350, 800, 880):
        s.grass(gx, hill(gx) + 2, n=10, h=12)
    cx = 530
    cy = hill(cx + 50) + 6
    s.frame_house(cx, cy, 104, 66, side=36)
    s.path(f"M{cx + 86},{cy - 66 - 30} v-26 h10 v{26 + 14:.0f}", w=1.1, fill=PAPER)   # chimney
    for k in range(3):
        s.path(f"M{cx + 91 + k * 6},{cy - 128 - k * 16} q10,-8 0,-16", w=0.6, op=0.7 - k * 0.15)
    # the figure beside the door, arm raised, sending the birds out
    fx = cx - 26
    s.figure(fx, hill(fx) + 3, 1.2, "arm")
    # ---- many pigeons going out at once, each on its own dotted trail
    ox, oy = fx + 10, hill(fx) + 3 - 48
    flights = [((380, 150), (200, 175), 1.25), ((450, 60), (330, 70), 1.05),
               ((560, 40), (700, 85), 1.15), ((640, 140), (820, 150), 1.35), ((720, 90), (1150, 262), 1.2)]
    for ctl, end, sc in flights:
        pts = bez((ox, oy), ctl, end, 50)
        s.add('<g opacity="0.6">'); s.dotted(pts[3:-4], r=0.85, step=8); s.add('</g>')
        s.bird(end[0], end[1], s=sc, w=1.5)
    return s


SCENES = {0: scene0, 1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7, 8: scene8, 9: scene9, 10: scene10, 11: scene11, 12: scene12}


def main(a):
    os.makedirs(OUT, exist_ok=True)
    nums = [int(x) for x in a] or sorted(SCENES)
    for n in nums:
        svg = SCENES[n]().render()
        p = os.path.join(OUT, f"founderos-{n:02d}-hero.svg")
        open(p, "w").write(svg)
        print(f"wrote {os.path.relpath(p)} ({len(svg) // 1024} KB)")


if __name__ == "__main__":
    main(sys.argv[1:])
