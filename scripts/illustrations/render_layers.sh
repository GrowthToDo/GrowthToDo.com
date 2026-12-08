#!/bin/bash
# Render the /founder-os layer-card vignettes (layer-*.svg, 400x250) to 2x JPGs. Usage: render_layers.sh [name ...] (default all)
cd "$(dirname "$0")/../.." || exit 1
D=public/images/founder-os; T=$(mktemp -d); mkdir -p "$D"
for n in ${@:-memory knowhow model dictation interface always-on}; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=400,250 \
    --force-device-scale-factor=2 --screenshot="$T/$n.png" "file://$PWD/scripts/illustrations/svg/layer-$n.svg" 2>/dev/null
  sips -s format jpeg -s formatOptions 86 "$T/$n.png" --out "$D/layer-$n.jpg" >/dev/null && echo "rendered $D/layer-$n.jpg"
done
rm -rf "$T"
