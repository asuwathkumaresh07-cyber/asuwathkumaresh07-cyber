# Naruto profile theme

The README displays `assets/naruto-banner.png` followed by a 12-second, 72-frame
`assets/naruto-debug-jutsu.gif`. Naruto is visible in both panels. The hero is
generated fan artwork. The second panel is an original vector chibi illustration
with blink and float animation, orbiting chakra, a cursor, and three rotating jokes.

Palette: saffron `#FF9300`, ivory `#FFF3D6`, forest green `#073B2A`.
Existing project screenshots retain their real UI colours.

The source is `assets/naruto-debug-jutsu.svg`. The README uses a GIF for dependable
GitHub image rendering, with `assets/naruto-debug-jutsu.png` selected by a
`prefers-reduced-motion: reduce` picture source. Joke text also appears in the SVG
description and README. The banner is static.

## Rebuild the animation

From the repository root, with Node.js and Python installed:

```sh
npm install --no-save --package-lock=false @resvg/resvg-js
python -m pip install Pillow
node scripts/render_naruto.cjs
python scripts/encode_naruto.py
```

The renderer writes temporary frames into `.naruto-frames/` and updates the PNG.
The encoder exports the looping GIF. Commit the final assets only; keep
`node_modules/` and `.naruto-frames/` out of commits. Rendering uses system fonts,
preferring Consolas / Courier New and Arial / Helvetica when installed.

Naruto belongs to its respective creators and rights holders. This is a personal
fan-themed profile, without affiliation or endorsement. Clone counts, test counts,
and terminal commands are jokes, not project metrics or executable instructions.
