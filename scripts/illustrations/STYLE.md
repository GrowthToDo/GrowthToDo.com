# Blog illustrations: the engraved style (from 8 Dec 2026)

Every new FounderOS post (and later, other posts) gets one hero illustration in this style.
Reference Gautham chose: a lone figure on a sand dune, fine engraved line hatching in one blue ink on cream paper, lots of empty space.

## How they are made now (8 Dec 2026)

The ten series heroes are drawn in code, not generated: `scripts/illustrations/engrave.py` (one function per scene, shared helpers for
hills with contour hatching, houses, figures, skies, trees) writes SVGs to `scripts/illustrations/svg/` (gitignored), and
`scripts/illustrations/render.sh [N ...]` renders them to `public/images/blog/founderos-NN-hero.jpg` with headless Chrome.
New post: add a `sceneN()` function and a SCENES entry, run both, set heroImage. The Gemini route below still works for anything too hard to draw.

## Colours (always the site's own, fixed by `duotone.py`)

- Paper: `#faf8f4` (the page cream, cogniswitch base-100)
- Ink: `#0f766e` (teal-700). Mid-tones blend between the two, so the image reads as one ink on paper.

The generator does not need to get colours right. `duotone.py` remaps every image to exactly these two.

## The fixed prompt (only the SCENE line changes per post)

```
A vintage engraving illustration, fine parallel line hatching and cross-hatching like a 19th-century etching or banknote engraving,
printed in a single dark ink on plain cream paper. Monochrome: one ink colour only, no other colours, no gradients, no shading
except line hatching and stippled dots. Lots of empty paper around the subject. Wide 1200x630 banner composition,
subject small or off-centre with calm negative space. No text, no letters, no numbers, no logos, no borders, no frame.
No computers, screens, phones or robots.
SCENE: <one sentence describing the metaphor>
```

Rules for the scene: a metaphor, never literal technology; usually one small figure; a single clear idea; works in silhouette.

## Workflow

1. Metaboy writes the SCENE line for the post.
2. Gautham generates it (Gemini), picks the best, saves it anywhere (PNG or JPG, ideally 1200 px wide or more).
3. `python3 scripts/illustrations/duotone.py <input> public/images/blog/<slug>-hero.jpg`
   (remaps to paper and ink, crops to 1200x630 around the centre, removes any watermark corner with `--clean-corner`).
4. Set `heroImage: "/images/blog/<slug>-hero.jpg"` in the post.

## Scenes for the FounderOS series (8 Dec 2026)

Numbered as the batch script expects: save Gemini's images as 1.png ... 10.png (or .jpg) in one folder.

1. My New Operating System for Work (everything scattered, pulled into one place):
   SCENE: Loose pages blowing across an open field on a windy day; a small figure gathers them into one sturdy wooden cabinet with six labelled drawers standing alone in the grass.
2. My Operating System, One Month Later (people are not tasks; contacts became a network):
   SCENE: Dusk over a quiet hillside village; the lit windows of scattered cottages are joined by narrow footpaths, and a small figure with a lantern walks one path towards a door.
3. The Real Test of a System Is Handing It to Someone Else (a fitting, not a template):
   SCENE: A tailor kneels to pin the hem of a coat on another person standing on a low wooden stool, a measuring tape around the tailor's neck; behind them a dress form wears a coat of a different shape.
4. The System Is Not Its Tools (the shape stays, the parts get swapped):
   SCENE: An old wooden sailing ship rests in a dry dock while a lone shipwright fits one new plank into its hull; a neat stack of spare planks waits nearby and the ship keeps its whole shape.
5. An Audit of My Follow-Up Pipeline Found 55% Was Overdue (one clock that only ticked when I showed up):
   SCENE: A quiet town square with a tall clock tower whose single clock has stopped; a small figure stands looking up at it beside an old postbox overflowing with unanswered letters.
6. My Operating System Now Closes the Day Without Me (the day closes itself):
   SCENE: A small shop on an empty street at night, its shutters lowering by themselves on a clockwork pulley, while the owner walks home in the distance under a crescent moon.
7. How to Run Your Own AI Assistant on WhatsApp for Free (a message sent from anywhere, answered at home):
   SCENE: A small figure on a far hillside releases a carrier pigeon, which flies across a wide valley towards a small house with one lit window.
8. Neat Books and a Real Financial Plan, Without Learning Accounting (tidy records, a clear road ahead):
   SCENE: A small figure stands on a rise reading a large unfolded map, a clear path marked across the valleys to a distant town; beside them on a flat rock sit a small iron strongbox and a neatly closed ledger.
9. One Screen for All My AI Agents (seeing every agent at once):
   SCENE: Inside a railway signal box, a signalman stands at a long row of levers watching a board of small lamps, while several trains run on parallel tracks outside the tall windows.
10. My System No Longer Runs on Claude Alone (a big AI far away, a small one at home):
   SCENE: A small figure sits at a plain wooden table inside a cottage by the light of an oil lamp, with a tiny clockwork helper on the table sorting papers into neat stacks; through the open window behind them, far away on the horizon, a great lighthouse sends its beam across the sky.
11. Teaching My System a New Skill (know-how gets its own shelf, drawn in code as scene11):
   SCENE: A workshop wall with a long rack of hand tools, each hanging on its own peg; a small figure reaches up to hang a new hammer onto an empty peg where its outline is painted.

Then: `python3 scripts/illustrations/apply_heroes.py <folder>` converts all of them and sets each post's heroImage.

## The FounderOS hub page (/founder-os), scene0 (8 Dec 2026)

One house, day and night: a cottage on a hill, daylight with an engraved sun on the left, night with a moon on the right;
the figure at the door sends several carrier pigeons out at once (agents in parallel) and a windmill keeps turning on the
night side (work that runs while he's away). Render with `engrave.py 0 && render.sh 0` → `public/images/blog/founderos-00-hero.jpg`.

## Layer cards on /founder-os (8 Dec 2026)

Six 400x250 vignettes, one per layer, each borrowing its scene from the post that introduced it: Memory (the cabinet, Part 1),
Know-how (the tool wall, Part 11), The model (far lighthouse and near cottage, Part 10), Dictation (a horn whose sound becomes
writing), The interface (the signal box, Part 9), Always on (the windmill at night, from the hub hero). Drawn in
`scripts/illustrations/layers.py`, rendered at 2x by `render_layers.sh` → `public/images/founder-os/layer-*.jpg`.
A new layer = a new function in LAYERS plus an entry in the `layers` array in `src/pages/founder-os/index.astro`.
