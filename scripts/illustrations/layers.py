#!/usr/bin/env python3
"""Six small engraved vignettes for the layer cards on /founder-os, in the same style and world as the series heroes. Built 8 Dec 2026.

  python3 scripts/illustrations/layers.py && bash scripts/illustrations/render_layers.sh
Each card picture borrows its scene from the post that introduced the layer: the cabinet (Part 1), the tool wall (Part 11),
the far lighthouse and the lit cottage (Part 10), the signal box (Part 9) and the windmill at night (the FounderOS hero).
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engrave as E
from engrave import Svg, INK, INK2, PAPER, gauss, bez

W, H = 400, 250
E.W, E.H = W, H          # render() and moon() read these at call time
BB = (0, 0, W, H)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")


def ground(s, y, seed_n=500, x0=0, x1=W):
    s.poly([(x0, y), (x1, y)], w=1.1)
    for i in range(6):
        yy = y + 4 + i * (2.6 + i * 0.9)
        a = s.r.uniform(0, 30); b = W - s.r.uniform(0, 30)
        s.poly([(a, yy), (b, yy)], w=0.45 + i * 0.05, op=0.8)
    s.stipple(0, W, y + 6, H, seed_n, rmin=0.4, rmax=1.0, bias=2.2)


def memory():
    """The cabinet with drawers, one pulled open with pages in it."""
    s = Svg(201)
    gy = 205
    ground(s, gy)
    cx, cw, ch, cd = 140, 100, 128, 26
    side = f"M{cx + cw},{gy} L{cx + cw + cd},{gy - cd * 0.5} L{cx + cw + cd},{gy - ch - cd * 0.5} L{cx + cw},{gy - ch} Z"
    s.add(f'<path d="{side}" fill="{PAPER}"/>')
    s.hatch(side, angle=90, gap=1.8, w=0.85, bbox=BB); s.path(side, w=1.1)
    top = f"M{cx},{gy - ch} L{cx + cw},{gy - ch} L{cx + cw + cd},{gy - ch - cd * 0.5} L{cx + cd},{gy - ch - cd * 0.5} Z"
    s.add(f'<path d="{top}" fill="{PAPER}"/>')
    s.hatch(top, angle=0, gap=2.4, w=0.5, bbox=BB); s.path(top, w=1.1)
    s.box(cx, gy, cw, ch, lw=1.3)
    dh = ch / 3
    for row in range(3):
        for col in range(2):
            x = cx + 6 + col * (cw / 2 - 3); y = gy - ch + 6 + row * dh
            dw, dhh = cw / 2 - 9, dh - 10
            if row == 1 and col == 1:
                continue
            s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{dw:.1f}" height="{dhh:.1f}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
            s.hatch(f"M{x},{y + dhh - 4} h{dw} v4 h{-dw} Z", angle=0, gap=1.3, w=0.6, bbox=BB)
            s.add(f'<rect x="{x + dw / 2 - 7:.1f}" y="{y + 6:.1f}" width="14" height="6" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>')
            s.path(f"M{x + dw / 2 - 4:.1f},{y + dhh / 2 + 5:.1f} h8", w=1.5)
    # the open drawer: pulled forward and down-left in perspective, pages standing up in it
    x = cx + cw / 2 + 3; y = gy - ch + 6 + dh; dw, dhh = cw / 2 - 9, dh - 10
    s.hatch(f"M{x},{y} h{dw} v{dhh} h{-dw} Z", angle=90, gap=1.4, w=0.8, bbox=BB)
    s.path(f"M{x},{y} h{dw} v{dhh} h{-dw} Z", w=0.9)
    ox, oy = x + 8, y + 10
    for k, (dx, ang) in enumerate(((4, -8), (12, 3), (20, -2))):
        s.add(f'<g transform="translate({ox + dx},{oy - 10}) rotate({ang})"><rect x="-8" y="-12" width="17" height="22" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>'
              + "".join(f'<path d="M-5,{-8 + j * 4} h11" stroke="{INK}" stroke-width="0.45"/>' for j in range(4)) + '</g>')
    front = f"M{ox - 4},{oy} h{dw + 10} l-6,{dhh * 0.55} h{-dw - 10} Z"
    s.add(f'<path d="{front}" fill="{PAPER}"/>'); s.path(front, w=1.1)
    s.path(f"M{ox + dw / 2 - 6:.1f},{oy + dhh * 0.3:.1f} h9", w=1.5)
    s.hatch(f"M{cx + cw},{gy} L{cx + cw + cd},{gy - cd * 0.5} L{cx + cw + 110},{gy + 2} L{cx + cw + 40},{gy + 10} Z", angle=-8, gap=2.0, w=0.75, bbox=BB)
    s.figure(108, gy + 1, 0.95, "arm")
    # one page drifting in
    s.add(f'<g transform="translate(70,70) rotate(-24)"><rect x="-9" y="-12" width="18" height="24" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>'
          + "".join(f'<path d="M-6,{-7 + j * 4} h12" stroke="{INK}" stroke-width="0.45"/>' for j in range(4)) + '</g>')
    s.path("M20,96 q30,-10 60,0 t60,0", w=0.5, op=0.6)
    return s


def knowhow():
    """The tool wall: every tool on its own peg, one empty outline waiting for a new one."""
    s = Svg(202)
    gy = 215
    for x in range(30, 380, 22):
        s.poly([(x + s.r.uniform(-1, 1), 40 + s.r.uniform(0, 20)), (x + s.r.uniform(-1, 1), gy)], w=0.4, op=0.45)
    ry = 74
    s.box(30, ry + 8, 340, 8, lw=1.0, front_gap=1.6)
    pegs = [70, 125, 180, 240, 300]
    for px in pegs:
        s.add(f'<circle cx="{px}" cy="{ry + 4}" r="2.6" fill="{INK}"/>')
    # saw
    x = 70
    blade = f"M{x - 8},{ry + 20} L{x + 10},{ry + 20} L{x + 4},{ry + 120} L{x - 8},{ry + 120} Z"
    s.add(f'<path d="{blade}" fill="{PAPER}"/>'); s.hatch(blade, angle=90, gap=2.6, w=0.45, bbox=BB); s.path(blade, w=1.0)
    s.path(" ".join(f"M{x - 8},{ry + 26 + k * 6} l-4,3 l4,3" for k in range(16)), w=0.7)
    s.path(f"M{x - 10},{ry + 4} h22 v18 h-22 Z M{x - 4},{ry + 9} h10 v8 h-10 Z", w=1.1, fill=PAPER)
    # hammer
    x = 125
    s.path(f"M{x - 3},{ry + 6} h6 v100 h-6 Z", w=1.0, fill=PAPER)
    s.hatch(f"M{x},{ry + 6} h3 v100 h-3 Z", angle=90, gap=1.2, w=0.6, bbox=BB)
    head = f"M{x - 20},{ry + 98} h40 v14 h-40 Z"
    s.add(f'<path d="{head}" fill="{PAPER}"/>'); s.hatch(head, angle=0, gap=1.6, w=0.7, bbox=BB); s.path(head, w=1.1)
    # dividers
    x = 180
    s.add(f'<circle cx="{x}" cy="{ry + 14}" r="5" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
    s.path(f"M{x - 2},{ry + 18} L{x - 14},{ry + 104} M{x + 2},{ry + 18} L{x + 14},{ry + 104}", w=1.6)
    s.path(f"M{x - 9},{ry + 64} Q{x},{ry + 58} {x + 9},{ry + 64}", w=0.8)
    # the empty outline: a painted hammer shape, dashed
    x = 240
    s.path(f"M{x - 3},{ry + 6} h6 v100 h-6 Z M{x - 20},{ry + 98} h40 v14 h-40 Z", w=0.9, op=0.8, extra='stroke-dasharray="3 3"')
    # chisel
    x = 300
    s.path(f"M{x - 4},{ry + 8} h8 v38 h-8 Z", w=1.0, fill=PAPER)
    s.hatch(f"M{x},{ry + 8} h4 v38 h-4 Z", angle=90, gap=1.2, w=0.6, bbox=BB)
    s.path(f"M{x - 2.5},{ry + 46} h5 v50 l-2.5,8 l-2.5,-8 Z", w=1.0, fill=PAPER)
    # the figure bringing the new hammer up to its outline
    fx = 268
    s.figure(fx, gy, 1.1, "arm")
    hx, hy = fx + 10, gy - 46
    s.add(f'<g transform="translate({hx},{hy}) rotate(-30)"><rect x="-2" y="-30" width="4" height="34" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>'
          f'<rect x="-11" y="-36" width="22" height="8" fill="{INK}"/></g>')
    s.poly([(0, gy), (W, gy)], w=1.2)
    for i in range(5):
        yy = gy + 4 + i * (3 + i)
        s.poly([(0, yy), (W, yy)], w=0.45 + i * 0.08, op=0.8)
    return s


def model():
    """A great lighthouse far off on the horizon, a small cottage with a lit window close by."""
    s = Svg(203)
    hz = 132
    for i in range(9):
        y = hz + 5 + i * (2.6 + i * 0.8)
        xs = sorted(s.r.uniform(0, W) for _ in range(8))
        for a, b in zip(xs[::2], xs[1::2]):
            s.poly([(a, y), (b, y)], w=0.5 + i * 0.03, op=0.85)
    s.poly([(0, hz), (W, hz)], w=0.8)
    head = lambda x: hz - gauss(x, 320, 50, 16) - gauss(x, 370, 40, 8)
    s.land(head, 250, W, hz, gap=2.6, light_w=0.4, shade_w=0.8, outline_w=0.8)
    lx, ly = 322, head(322) + 1
    tower = f"M{lx - 6},{ly} L{lx - 4},{ly - 50} L{lx + 4},{ly - 50} L{lx + 6},{ly} Z"
    s.add(f'<path d="{tower}" fill="{PAPER}"/>')
    s.hatch(f"M{lx + 0.5},{ly} L{lx + 0.5},{ly - 50} L{lx + 4},{ly - 50} L{lx + 6},{ly} Z", angle=90, gap=1.4, w=0.6, bbox=BB)
    for yy in (ly - 16, ly - 33):
        s.poly([(lx - 5.5, yy), (lx + 5.5, yy)], w=2.0)
    s.path(tower, w=0.9)
    s.path(f"M{lx - 6},{ly - 50} H{lx + 6} M{lx - 3.5},{ly - 50} V{ly - 58} H{lx + 3.5} V{ly - 50} M{lx - 5},{ly - 58} L{lx},{ly - 64} L{lx + 5},{ly - 58} Z", w=0.9, fill=PAPER)
    by = ly - 54
    for i in range(18):
        a = math.radians(186 + 10 * i / 17)
        L = s.r.uniform(150, 300)
        s.poly([(lx + 5 * math.cos(a), by + 5 * math.sin(a)), (lx + L * math.cos(a), by + L * math.sin(a))], w=0.35, op=0.6)
    near = lambda x: 196 - gauss(x, 90, 110, 30) - gauss(x, 210, 70, 8) + max(0, x - 240) ** 2 / 900
    s.land(near, 0, W, H + 20, gap=3.8, fade=215)
    s.stipple(0, W, 210, H, 420, rmin=0.4, rmax=1.0, bias=2.4)
    for gx in (25, 190, 230):
        s.grass(gx, near(gx) + 2, n=8, h=9)
    s.frame_house(66, near(100) + 5, 58, 40, side=20)
    return s


def dictation():
    """A speaking horn whose sound turns into lines of writing on a page."""
    s = Svg(204)
    gy = 205
    ground(s, gy, 320)
    # cabinet the horn sits on
    s.box(46, gy, 74, 46, 18, front_gap=0, side_gap=1.6, lw=1.1)
    s.add(f'<rect x="58" y="{gy - 36}" width="50" height="26" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    s.path(f"M83,{gy - 46} v-14", w=2.0)
    # the horn: a flaring cone from the cabinet up to a wide mouth facing right
    mx, my, mrx, mry = 168, 74, 12, 46
    cone = (f"M80,{gy - 58} C110,{gy - 66} 140,{my + 60} {mx},{my + mry} "
            f"L{mx},{my - mry} C140,{my - 20} 104,{gy - 84} 80,{gy - 64} Z")
    s.add(f'<path d="{cone}" fill="{PAPER}"/>')
    s.hatch(f"M80,{gy - 61} C110,{gy - 66} 140,{my + 60} {mx},{my + mry} L{mx},{my + 8} C140,{my + 20} 108,{gy - 76} 80,{gy - 61} Z",
            angle=70, gap=1.6, w=0.7, bbox=BB)
    s.path(cone, w=1.1)
    for k in range(1, 5):   # ribs along the bell
        t = k / 5
        x = 80 + (mx - 80) * t ** 0.8
        s.path(f"M{x:.1f},{my + mry * t ** 1.4 + (gy - 60 - my) * (1 - t) ** 1.6:.1f} Q{x + 4:.1f},{my + 6:.1f} {x:.1f},{my - mry * t ** 1.4 + (gy - 66 - my) * (1 - t) ** 1.6:.1f}", w=0.5, op=0.8)
    s.add(f'<ellipse cx="{mx}" cy="{my}" rx="{mrx}" ry="{mry}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>')
    s.hatch(f"M{mx},{my - mry} a{mrx},{mry} 0 0,1 0,{2 * mry} a{mrx * 0.5},{mry} 0 0,0 0,{-2 * mry} Z", angle=90, gap=1.3, w=0.7, bbox=BB)
    # sound: arcs that straighten into lines of handwriting
    for k in range(3):
        r = 22 + k * 14
        s.path(f"M{mx + 8 + r * 0.35:.1f},{my - r:.1f} Q{mx + 14 + r:.1f},{my} {mx + 8 + r * 0.35:.1f},{my + r:.1f}", w=0.9 - k * 0.15, op=0.9 - k * 0.2)
    # the page, slightly curled, with lines of writing
    px, py, pw, ph = 262, 38, 104, 136
    page = f"M{px},{py} h{pw} v{ph - 12} q-10,14 -24,10 h{-pw + 24} Z"
    s.add(f'<g transform="rotate(4 {px + pw / 2} {py + ph / 2})">')
    s.hatch(f"M{px + 5},{py + 6} h{pw} v{ph} h{-pw} Z", angle=-38, gap=2.2, w=0.7, bbox=BB)
    s.add(f'<path d="{page}" fill="{PAPER}"/>'); s.path(page, w=1.1)
    for j in range(9):
        y = py + 16 + j * 12
        L = pw - 22 - (s.r.uniform(0, 30) if j % 3 == 2 else s.r.uniform(0, 8))
        pts = [(px + 10 + t, y + math.sin(t / 3.1 + j) * 1.3) for t in range(0, int(L), 2)]
        s.poly(pts, w=0.75)
    s.add('</g>')
    return s


def interface():
    """The signal box: a board of lamps, one per running agent, above a row of levers; the signalman at a lever."""
    s = Svg(205)
    gy = 214
    # board
    bx, by, bw, bh = 44, 26, 312, 92
    s.hatch(f"M{bx + 5},{by + 5} h{bw} v{bh} h{-bw} Z", angle=-38, gap=2.2, w=0.7, bbox=BB)
    s.box(bx, by + bh, bw, bh, lw=1.3)
    s.add(f'<rect x="{bx + 4}" y="{by + 4}" width="{bw - 8}" height="{bh - 8}" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    states = "WWnWdnWWnd" "nWdWWnWdWn" "WnWWdWnWWW"
    for row in range(3):
        y = by + 22 + row * 25
        s.poly([(bx + 14, y), (bx + bw - 14, y)], w=1.0)
        for i in range(10):
            x = bx + 26 + i * 29
            st = states[row * 10 + i]
            if st == "W":      # working: open lamp
                s.add(f'<circle cx="{x}" cy="{y}" r="4.6" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
            elif st == "n":    # needs me: solid lamp with a small glow
                s.add(f'<circle cx="{x}" cy="{y}" r="4.6" fill="{INK2}"/>')
                s.glow(x, y, 6, 11, 2)
            else:              # quiet: a dash
                s.path(f"M{x - 4},{y} h8", w=2.0)
    # lever frame
    fy = gy - 18
    s.box(40, fy + 8, 320, 10, lw=1.1, front_gap=1.6)
    for i in range(14):
        x = 54 + i * 22
        lean = -14 if i == 9 else (8 if i % 4 == 1 else 0)
        s.path(f"M{x},{fy} L{x + lean},{fy - 56}", w=2.6, c=INK2)
        s.add(f'<rect x="{x + lean - 3.5:.1f}" y="{fy - 64}" width="7" height="9" rx="1.5" fill="{PAPER}" stroke="{INK}" stroke-width="0.9"/>')
    s.figure(275, gy + 2, 1.05, "arm")
    s.poly([(0, gy + 2), (W, gy + 2)], w=1.2)
    for i in range(5):
        yy = gy + 6 + i * (3 + i)
        s.poly([(0, yy), (W, yy)], w=0.45 + i * 0.08, op=0.8)
    return s


def always_on():
    """Night: a windmill on a hill keeps turning on its own beside a house with one lit window."""
    s = Svg(206)
    s.sky(0, 150, gap=3.0, w0=0.8, w1=0.12, x0=0, x1=W, holes=[(330, 48, 26)])
    s.moon(330, 48, 17, 0.35)
    for _ in range(12):
        x, y = s.r.uniform(10, 290), s.r.uniform(10, 110)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s.r.uniform(0.9, 1.6):.1f}" fill="{PAPER}"/>')
    hill = lambda x: 200 - gauss(x, 170, 140, 42)
    s.land(hill, 0, W, H + 20, gap=3.8, fade=220)
    s.stipple(0, W, 215, H, 380, rmin=0.4, rmax=1.0, bias=2.4)
    wx, wy = 160, hill(160) + 3
    tw = f"M{wx - 15},{wy} L{wx - 9},{wy - 70} L{wx + 9},{wy - 70} L{wx + 15},{wy} Z"
    s.add(f'<path d="{tw}" fill="{PAPER}"/>')
    s.hatch(f"M{wx + 1.5},{wy} L{wx + 1.5},{wy - 70} L{wx + 9},{wy - 70} L{wx + 15},{wy} Z", angle=90, gap=1.5, w=0.75, bbox=BB)
    s.path(tw, w=1.1)
    s.add(f'<rect x="{wx - 5}" y="{wy - 44}" width="6" height="9" fill="{PAPER}" stroke="{INK}" stroke-width="0.8"/>')
    s.path(f"M{wx - 11},{wy - 70} Q{wx},{wy - 88} {wx + 11},{wy - 70} Z", w=1.0, fill=PAPER)
    hx, hy = wx - 1, wy - 76
    for k in range(4):
        a = math.radians(28 + k * 90)
        ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
        L = 60
        p0 = (hx + ux * 6, hy + uy * 6); p1 = (hx + ux * L, hy + uy * L)
        s.poly([(hx, hy), p1], w=1.3)
        q = [(p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny), (p1[0] + nx * 12, p1[1] + ny * 12), (p0[0] + nx * 12 + ux * 10, p0[1] + ny * 12 + uy * 10)]
        s.poly(q, w=0.85, close=True, fill=PAPER)
        for j in range(1, 5):
            f = 0.15 + j * 0.18
            s.poly([(hx + ux * L * f + nx, hy + uy * L * f + ny), (hx + ux * L * f + nx * 12, hy + uy * L * f + ny * 12)], w=0.55)
    s.add(f'<circle cx="{hx}" cy="{hy}" r="2.6" fill="{INK}"/>')
    s.path(f"M{hx + 44},{hy - 52} A68,68 0 0,1 {hx + 68},{hy - 4}", w=0.6, op=0.8, extra='stroke-dasharray="2 3.5"')
    s.path(f"M{hx + 68},{hy - 4} l-5,-4 m5,4 l1.5,-6", w=0.7)
    s.frame_house(262, hill(285) + 5, 46, 32, side=16)
    for gx in (40, 330, 370):
        s.grass(gx, hill(gx) + 2, n=7, h=8)
    return s


LAYERS = {"memory": memory, "knowhow": knowhow, "model": model, "dictation": dictation, "interface": interface, "always-on": always_on}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name in (sys.argv[1:] or LAYERS):
        p = os.path.join(OUT, f"layer-{name}.svg")
        open(p, "w").write(LAYERS[name]().render())
        print("wrote", os.path.relpath(p))
