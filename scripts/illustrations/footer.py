#!/usr/bin/env python3
"""Footer vignette for GrowthToDo.com: a row of plants from seed to young tree, a gardener watering the first.
Right to-dos (each plant one item), right order (seed before tree), right speed (a garden grows at its own pace).
Writes public/images/growth-row.svg (transparent, teal ink). Drawn 640x150, shown at about 320 px wide. Built 8 Dec 2026."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engrave as e

VW, VH, G = 640, 150, 118          # viewBox and ground line
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public", "images", "growth-row.svg")


def leaf(s, x, y, ang, L, w=1.7):
    """Almond leaf from (x, y) pointing at ang degrees, midrib, lower half hatched."""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    tx, ty = x + ux * L, y + uy * L
    b = L * 0.32
    c1 = (x + ux * L * 0.4 + nx * b, y + uy * L * 0.4 + ny * b)
    c2 = (x + ux * L * 0.4 - nx * b, y + uy * L * 0.4 - ny * b)
    d = f"M{x:.1f},{y:.1f} Q{c1[0]:.1f},{c1[1]:.1f} {tx:.1f},{ty:.1f} Q{c2[0]:.1f},{c2[1]:.1f} {x:.1f},{y:.1f} Z"
    s.add(f'<path d="{d}" fill="{e.PAPER}"/>')
    half = f"M{x:.1f},{y:.1f} L{tx:.1f},{ty:.1f} Q{c2[0]:.1f},{c2[1]:.1f} {x:.1f},{y:.1f} Z"
    s.hatch(half, angle=ang + 60, gap=1.9, w=0.9, bbox=(min(x, tx) - L, min(y, ty) - L, max(x, tx) + L, max(y, ty) + L), breaks=0)
    s.path(d, w=w)
    s.path(f"M{x:.1f},{y:.1f} L{x + ux * L * 0.85:.1f},{y + uy * L * 0.85:.1f}", w=1.0)


def stem(s, x, h, bend=4, w=2.2):
    s.path(f"M{x},{G} q{bend},{-h / 2} 0,{-h}", w=w)
    return x, G - h


def build():
    s = e.Svg(42)
    # soil: a few engraved lines under the ground, fading out, and stipple
    for i in range(6):
        y = G + 4 + i * (3.2 + i * 0.8)
        s.poly([(40 + i * 18 + s.r.uniform(-6, 6), y), (600 - i * 18 + s.r.uniform(-6, 6), y)], w=1.5 - i * 0.2)
    s.stipple(60, 580, G + 2, G + 30, 160, rmin=0.6, rmax=1.3, bias=0.8)
    s.path(f"M30,{G} H610", w=2.4)
    # 1. the seed, in the soil, a first root
    sx = 180
    s.add(f'<ellipse cx="{sx}" cy="{G + 9}" rx="6" ry="4" fill="{e.INK}" transform="rotate(-20 {sx} {G + 9})"/>')
    s.path(f"M{sx + 3},{G + 12} q2,6 -1,10", w=1)
    # 2. sprout: a hook and two seed leaves
    x, top = stem(s, 290, 16, 3)
    leaf(s, x, top, -150, 11); leaf(s, x, top, -30, 11)
    # 3. seedling
    x, top = stem(s, 370, 34, 5)
    leaf(s, x, top + 14, -160, 14); leaf(s, x, top + 8, -25, 15)
    leaf(s, x, top, -115, 14); leaf(s, x, top, -65, 14)
    # 4. sapling: thin trunk, a few branches of leaves
    x, top = stem(s, 455, 62, 6, w=2.8)
    for (bx, by, ang) in ((x, top + 22, -150), (x, top + 14, -30), (x, top + 6, -140), (x, top + 2, -45), (x, top, -95)):
        leaf(s, bx, by, ang, 17)
    leaf(s, x, top + 32, -20, 14)
    # 5. young tree
    tx, cy, R = 555, G - 62, 34
    s.add(f'<path d="M{tx - 4},{G} L{tx - 2},{cy + 10} L{tx + 2},{cy + 10} L{tx + 4},{G} Z" fill="{e.INK2}"/>')
    s.path(f"M{tx},{cy + 22} l-12,-12 M{tx + 1},{cy + 16} l11,-10", w=1.8)
    bumps = 11
    pts = []
    for k in range(bumps):
        a0 = 2 * math.pi * k / bumps; a1 = 2 * math.pi * (k + 1) / bumps
        p0 = (tx + R * math.cos(a0), cy + R * 0.86 * math.sin(a0)); p1 = (tx + R * math.cos(a1), cy + R * 0.86 * math.sin(a1))
        pts.append((p0, p1))
    d = f"M{pts[0][0][0]:.1f},{pts[0][0][1]:.1f} " + " ".join(f"A8,8 0 0,1 {p1[0]:.1f},{p1[1]:.1f}" for _, p1 in pts) + " Z"
    s.add(f'<path d="{d}" fill="{e.PAPER}"/>')
    s.hatch(f"M{tx + 2},{cy - R} A{R},{R} 0 0,1 {tx + 2},{cy + R} Z", angle=-60, gap=2.2, w=1.0, bbox=(tx - R, cy - R - 8, tx + R + 8, cy + R + 8), breaks=0)
    s.path(d, w=2.0)
    for k in range(9):
        a = s.r.uniform(0, 2 * math.pi); rr = R * s.r.uniform(0.25, 0.7)
        px, py = tx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.86
        s.path(f"M{px - 4:.1f},{py:.1f} q4,-5 8,0", w=1.1)
    s.hatch(f"M555,{G + 1} q36,-3 52,1 q-20,5 -52,2 Z", angle=0, gap=1.6, w=0.9, bbox=(550, G - 4, 612, G + 8), breaks=0)
    # the gardener, watering the seed
    fx = 130
    s.figure(fx, G, 1.25, "lantern")
    hx, hy = fx + 7.6 * 1.25, G - 20 * 1.25        # hand
    can = f"M{hx - 2},{hy + 2} h13 l-1.5,12 h-10 Z"
    s.add(f'<path d="{can}" fill="{e.PAPER}"/>')
    s.hatch(can, angle=90, gap=1.7, w=0.9, bbox=(hx - 4, hy, hx + 14, hy + 16), breaks=0)
    s.path(can, w=1.6)
    s.path(f"M{hx + 10},{hy + 7} l16,-10 M{hx + 24},{hy - 5} l4,3", w=1.8)
    s.path(f"M{hx},{hy + 2} q6,-8 11,0", w=1.3)
    for i, (dx, dy) in enumerate(((31, 0), (34, 7), (37, 14), (33, 11), (39, 20))):
        s.path(f"M{hx + dx:.1f},{hy + dy:.1f} l0.8,3.2", w=1.4)
    return s


def main():
    s = build()
    defs = (f'<filter id="ink" filterUnits="userSpaceOnUse" x="-10" y="-10" width="{VW + 20}" height="{VH + 20}">'
            '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5" result="n"/>'
            '<feDisplacementMap in="SourceGraphic" in2="n" scale="0.8" xChannelSelector="R" yChannelSelector="G"/></filter>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW} {VH}" width="{VW}" height="{VH}" role="img" '
           f'aria-label="A row of plants growing from a seed to a young tree, with a gardener watering the seed"><defs>{defs}</defs>'
           f'<g filter="url(#ink)">{"".join(s.parts)}</g></svg>')
    open(OUT, "w").write(svg)
    print(f"wrote {os.path.relpath(OUT)} ({len(svg) // 1024} KB)")


if __name__ == "__main__":
    main()
