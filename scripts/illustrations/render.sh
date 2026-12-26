#!/bin/bash
# Render founderos-NN-hero.svg files to JPG (1200x630) with headless Chrome. Usage: render.sh [N ...] (default all)
cd "$(dirname "$0")/../.." || exit 1
D=public/images/blog; T=$(mktemp -d)
for n in ${@:-1 2 3 4 5 6 7 8 9 10 11 12}; do
  nn=$(printf %02d "$n")
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1200,630 \
    --screenshot="$T/$nn.png" "file://$PWD/scripts/illustrations/svg/founderos-$nn-hero.svg" 2>/dev/null
  sips -s format jpeg -s formatOptions 88 "$T/$nn.png" --out "$D/founderos-$nn-hero.jpg" >/dev/null && echo "rendered $D/founderos-$nn-hero.jpg"
done
rm -rf "$T"
