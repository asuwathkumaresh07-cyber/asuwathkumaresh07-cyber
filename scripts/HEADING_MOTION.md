# Animated section headings

The profile has 14 distinct, self-hosted GIF heading banners, including a
professional banner for each of the five featured projects. Every banner has a
static PNG selected by `prefers-reduced-motion: reduce`. Every heading also has
a 640 × 210 mobile composition with wrapped, larger text; desktop uses 1200 × 134.

Each GIF loops over four seconds, with 80 frames at 20 fps. Shared motion includes
a rotating outer ring and travelling underline; the icon changes per section:
code cursor, shuriken, shield check, radar scan, opening book, timer, turning gear,
animated chart, video progress, or orbit paths. Charts and scans are decorative
graphics, not live project measurements.

The three design colours are saffron `#FF9300`, ivory `#FFF3D6`, and forest
`#073B2A`. Heading copy is in `scripts/heading_motion.json`. Project copy is
maintained separately in `scripts/build_profile_readme.py`, based on the linked
project READMEs. Project descriptions explain documented capabilities, intended
use, workflows, and architecture without claiming deployment validation or
performance measurements.

## Rebuild

From the repository root:

```sh
npm install --no-save --package-lock=false @resvg/resvg-js
python -m pip install Pillow
node scripts/render_heading_motion.cjs
python scripts/encode_heading_motion.py
python scripts/build_profile_readme.py
```

Intermediate PNG frames are written into `.heading-frames/`; do not commit that
directory or `node_modules/`. Final GIF/PNG pairs are in `assets/headings/`.
The original hero renderer and source GIF credits remain documented in
`scripts/MOTION_V2.md`.
