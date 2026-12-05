# Naruto motion profile, v2

The live README uses a single motion-designed hero and a small Naruto reaction
GIF. The earlier static illustration and chibi animation are retained as older
assets but are no longer referenced by the profile.

## What moves

- Actual Naruto Rasengan anime footage, at its original frame timing.
- Chakra-ring strokes rotating around the video panel.
- Ambient particles and speed trails.
- A travelling highlight at the top edge.
- Three developer jokes typed over a six-second loop, with a blinking cursor.
- A Naruto smirk reaction in the final joke panel.

The authored hero animation renders 120 frames at 20 fps. The original anime clip
has 12 frames over 1.2 seconds, and repeats five times inside the six-second hero.
No frame interpolation or fabricated character animation is claimed.

## Responsive files

| Asset | Purpose |
| --- | --- |
| `assets/hero-motion-v2.gif` | Desktop motion hero, 1200 × 500 |
| `assets/hero-mobile-v2.gif` | Portrait motion hero, 720 × 820 |
| `assets/hero-motion-v2.png` | Static desktop alternative |
| `assets/hero-mobile-v2.png` | Static phone alternative |
| `assets/naruto-reaction-v2.gif` | Original smirk reaction GIF |
| `assets/naruto-reaction-v2.png` | Static reaction alternative |
| `assets/naruto-rasengan-source.gif` | Original source clip for rebuilding |

The README selects the portrait hero below 600px and a static PNG when
`prefers-reduced-motion: reduce` is set. The three authored design colours are
saffron `#FF9300`, ivory `#FFF3D6`, and forest `#073B2A`. Anime footage and genuine
project screenshots retain their source colours.

## Source GIF credits

- Rasengan: [Naruto Rasengan GIF, shared by kakaXD on Tenor](https://tenor.com/view/naruto-rasengan-anime-running-gif-16159006).
  [Original media](https://media1.tenor.com/m/VXJeIRgdC_oAAAAd/naruto-rasengan.gif).
- Reaction: [Naruto Anime Smile / Smirk GIF, shared by BertramBonadie on Tenor](https://tenor.com/view/naruto-anime-smile-smirk-gif-17568662).
  [Original media](https://media1.tenor.com/m/XsPZbAKWly4AAAAd/naruto-anime.gif).

Naruto and the underlying anime artwork belong to their respective creators and
rights holders. This personal fan profile is not affiliated with them. Source
GIFs are preserved as downloaded; the hero adds original typography and motion
graphics around the footage. Terminal messages and clone counts are jokes.

## Rebuild

From the repository root, with Node.js and Python installed:

```sh
npm install --no-save --package-lock=false @resvg/resvg-js
python -m pip install Pillow
python scripts/prepare_anime.py
node scripts/render_motion_v2.cjs
python scripts/encode_motion_v2.py
```

The scripts put working frames in `.motion-v2/`. Do not commit that directory or
`node_modules/`. A palette sampled across the full loop prevents per-frame colour
flicker. PNG alternatives use a settled composition with the complete first joke.
The reaction PNG is a representative still from its original GIF.
