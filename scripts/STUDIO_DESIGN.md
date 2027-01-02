# Studio profile

The README uses warm paper, charcoal typography, cobalt, and restrained orange.
Its cover and both featured project previews have separately composed desktop
and mobile versions. All cards use a 24 px corner radius and a 2 px outer
keyline at their original resolution. Text remains stationary during motion.

The cover loops over 6.72 seconds with a small vertical drift, rising coffee
steam, and quiet star accents. Project previews use existing recorded UI material
from this repository and dissolve into their first frame at the end. They retain
their sample-data and simulation labels. No product screens or results are
invented. The Family Guard viewport is taken from the real Flutter widget
recording; the EASATA viewport is from its frontend simulation.

Each animation is published as an animated WebP, a GIF fallback, and a PNG still.
The README selects mobile compositions below 600 px and PNGs when the reader
requests reduced motion. Assets are self-hosted with no scripts, remote fonts,
animation services, tracking images, or third-party rendering dependencies at
view time. The GitHub and LeetCode activity snapshots retain their existing
updater and explicitly displayed fetch times.

The always-visible streak cards appear at the very start of the README, before
the cover. Ordinary Markdown embeds use absolute raw asset URLs and two stacked
GIF cards so the numbers are visible in repository readers and on phones without
depending on SVG or responsive-picture support. PNG stills are also published.
Both raster formats are rebuilt by the existing activity refresh.

`scripts/studio_streaks.py` builds four native SVGs in `assets/aot/live`: desktop
and mobile versions, with animated and reduced-motion alternatives. The existing
`refresh_live_stats.py` refresh writes them during its normal run, so the Windows
updater stages and publishes them with the other activity assets. Counts remain
stationary; only the latest recorded active day has a slow highlight pulse.
An older or retained snapshot is labeled recorded, never current.

## Rebuild

With Python, Pillow, and the Windows Georgia, Segoe UI, and Consolas fonts:

```powershell
python scripts/build_studio.py
```

The script also recognizes a project-local Pillow installation under
`.preview/render-deps`. Intermediate review files stay in the ignored `.preview`
directory. Dimensions, frame counts, durations, and file sizes are recorded in
`assets/studio/motion-manifest.json`.

## Artwork provenance

`assets/studio/workspace.png` was created with the built-in image generation tool
using the imagegen skill. It is an original illustration, not a project
screenshot or a depiction of the developer's real room. The source is retained
unchanged; animated layouts are assembled by the rebuild script.

Prompt: A refined editorial illustration for a software developer's personal
GitHub profile, landscape 3:2, pale warm ivory background, generous breathing
room. A carefully constructed three-quarter isometric miniature developer desk:
dark charcoal desk, laptop with abstract cobalt interface shapes, upright dark
monitor with a restrained orange diagram, tangerine architect lamp, cream books,
cobalt mug, olive-green plant, and a sleeping orange tabby cat. A cobalt circular
window suggests a midnight city. Textured gouache, precise ink outlines, subtly
dimensional objects, imperfect linework, restrained shadows, premium and calm.
Limited warm ivory, charcoal, cobalt, olive and orange palette. Cohesive diorama,
soft grounding shadow, a few four-point stars. No words, logos, monograms,
badges, neon effects, human figures, or website mockups.
