#!/usr/bin/env python3
"""Install the FounderOS series illustrations in one go. See STYLE.md.

  python3 scripts/illustrations/apply_heroes.py FOLDER [--only 3,7] [--white 205]

FOLDER holds Gemini's images named by part number: 1.png ... 10.png (.jpg/.jpeg/.webp also fine; missing numbers are skipped).
Each is remapped to the site's teal ink on cream paper and cropped to 1200x630 (duotone.py), saved as
public/images/blog/<slug>-hero.jpg, and the post's heroImage line is set to it (replacing the stock photo).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import duotone  # noqa: E402

PARTS = {
    1: "my-new-operating-system-for-work",
    2: "my-operating-system-one-month-later",
    3: "the-real-test-of-a-system",
    4: "the-system-is-not-its-tools",
    5: "the-system-was-lying-to-me",
    6: "my-operating-system-now-closes-the-day-without-me",
    7: "run-your-own-ai-assistant-on-whatsapp-for-free",
    8: "neat-books-and-a-real-financial-plan-without-learning-accounting",
    9: "one-screen-for-all-my-ai-agents",
    10: "my-system-no-longer-runs-on-claude-alone",
}


def set_hero(md_path, url):
    s = open(md_path).read()
    head_end = s.index("\n---", 3)
    head, body = s[:head_end], s[head_end:]
    if re.search(r"^heroImage:.*$", head, re.M):
        head = re.sub(r"^heroImage:.*$", f'heroImage: "{url}"', head, flags=re.M)
    else:
        head = re.sub(r"^(pubDate:.*)$", lambda m: m.group(1) + f'\nheroImage: "{url}"', head, count=1, flags=re.M)
    open(md_path, "w").write(head + body)


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return
    folder = os.path.expanduser(a[0])
    only = {int(x) for x in a[a.index("--only") + 1].split(",")} if "--only" in a else None
    extra = ["--white", a[a.index("--white") + 1]] if "--white" in a else []
    done = []
    for n, file in PARTS.items():
        if only and n not in only:
            continue
        src = next((os.path.join(folder, f"{n}{ext}") for ext in (".png", ".jpg", ".jpeg", ".webp", ".PNG", ".JPG")
                    if os.path.isfile(os.path.join(folder, f"{n}{ext}"))), None)
        if not src:
            continue
        out_rel = f"/images/blog/founderos-{n:02d}-hero.jpg"
        duotone.main([src, os.path.join(ROOT, "public") + out_rel, *extra])
        set_hero(os.path.join(ROOT, "src", "content", "blog", file + ".md"), out_rel)
        done.append(n)
    missing = [n for n in PARTS if n not in done and (not only or n in only)]
    print(f"installed parts {done or 'none'}" + (f"; no image found for {missing}" if missing else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
