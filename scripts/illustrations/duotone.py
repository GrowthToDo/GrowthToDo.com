#!/usr/bin/env python3
"""Remap a generated illustration to the site's paper and ink, and crop it to the blog banner size. See STYLE.md.

  python3 scripts/illustrations/duotone.py INPUT OUTPUT.jpg [--size 1200x630] [--clean-corner] [--focus 0.5,0.5] [--white 205]

Every pixel's lightness is mapped onto the line between INK (dark) and PAPER (light), after a levels stretch, so any
generator's blue, black or brown ink comes out as exactly the site's teal on cream. --clean-corner paints the bottom-right
corner paper-coloured (generator watermarks sit there). --white sets the lightness (0-255) above which everything becomes
clean paper: lower it to wipe more texture, raise it to keep faint lines. --focus picks the crop centre (0..1 in x and y).
"""
import sys
from PIL import Image, ImageOps

PAPER = (0xFA, 0xF8, 0xF4)
INK = (0x0F, 0x76, 0x6E)


def main(a):
    if len(a) < 2 or a[0] in ("-h", "--help"):
        print(__doc__); return
    src, out = a[0], a[1]
    w, h = (int(x) for x in (a[a.index("--size") + 1] if "--size" in a else "1200x630").split("x"))
    fx, fy = (float(x) for x in (a[a.index("--focus") + 1] if "--focus" in a else "0.5,0.5").split(","))
    im = Image.open(src).convert("L")
    im = ImageOps.autocontrast(im, cutoff=1)                    # dark lines to full ink
    wp = int(a[a.index("--white") + 1]) if "--white" in a else 205
    im = im.point(lambda v: 255 if v >= wp else int(v * 255 / wp))   # paper grain and faint watermarks become clean paper
    if "--clean-corner" in a:
        W, H = im.size
        im.paste(255, (int(W * 0.80), int(H * 0.90), W, H))
    # cover-crop to the target ratio around the focus point
    W, H = im.size
    scale = max(w / W, h / H)
    im = im.resize((round(W * scale), round(H * scale)), Image.LANCZOS)
    W, H = im.size
    left = min(max(int(fx * W - w / 2), 0), W - w)
    top = min(max(int(fy * H - h / 2), 0), H - h)
    im = im.crop((left, top, left + w, top + h))
    ImageOps.colorize(im, black=INK, white=PAPER).save(out, quality=88, optimize=True, progressive=True)
    print(f"saved {out} ({w}x{h}, ink {'#%02x%02x%02x' % INK} on paper {'#%02x%02x%02x' % PAPER})")


if __name__ == "__main__":
    main(sys.argv[1:])
