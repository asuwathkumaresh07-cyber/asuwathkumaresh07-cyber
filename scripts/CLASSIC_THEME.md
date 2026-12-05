# Classic Naruto profile identity

The active profile uses orange `#FF8A1F`, ink-black `#14151A`, and parchment
`#F4E2B4`. The hero has full-background Naruto and Sasuke footage, italic ninja
lettering, orange page edges, a rotating Hidden Leaf-style seal, wind trails,
and typed jokes in a parchment debugging scroll.

All 14 section/project headings have moving Naruto, Sasuke, or Kakashi
backgrounds. Scroll frames alternate parchment and ink. Personal sections carry
sarcastic captions and typed status messages. The five project headings and
project descriptions retain professional wording.

This theme is rendered inside GitHub README image panels. It does not change
GitHub's surrounding page chrome or install a custom full-page wallpaper.

## Motion and accessibility

- Hero: 120 frames, 20 fps, six-second loop.
- Optimized animated hero sizes: 1024 × 444 desktop and 640 × 764 phone;
  full-resolution PNG/GIF exports are retained in the local build.
- Heading banners: 80 frames, 20 fps, four-second loop.
- Activity illustration: 80 frames, 20 fps, four-second loop.
- Every authored panel has a static PNG alternative for reduced-motion settings.
- Each panel uses the smaller of its animated GIF and WebP exports. Only the
  selected animation and PNG alternatives are published; both formats can be
  regenerated locally with the included encoders.
- Hero and heading banners have separate phone layouts selected below 600px.
- Footage is sampled from the source GIFs; heading clips are retimed to an integer
  number of source loops. No invented intermediate anime frames are claimed.
- Anime footage and real project screenshots retain their source colours.

The activity panel uses `assets/classic/activity-snapshot.json`, copied from the
existing public profile snapshot. Its timestamp and values are preserved. The
scan highlight and character motion are decorative, not live GitHub telemetry.

## Character GIF credits

The preparation script stores downloaded source GIFs in `assets/classic/source/`
when rebuilding. The original downloaded files are also retained in the local
design workspace; the live repository publishes the selected finished panels.

| Clip | Source |
| --- | --- |
| Naruto / Rasengan | [Shared by kakaXD on Tenor](https://tenor.com/view/naruto-rasengan-anime-running-gif-16159006) |
| Naruto / smile | [Shared by BertramBonadie on Tenor](https://tenor.com/view/naruto-anime-smile-smirk-gif-17568662) |
| Kakashi / reading | [Shared by DaisukeKambe on Tenor](https://tenor.com/view/kakashi-kakashi-hatake-hatake-kakashi-kakashi-reading-kaksakshi-gif-22182005) |
| Sasuke / Chidori | [Shared by Apro19 on Tenor](https://tenor.com/view/sasuke-naruto-chidori-gif-22108008) |

Naruto, its characters, and the underlying anime artwork belong to their
respective creators and rights holders. This personal fan profile is not
affiliated with them. Motion design, typography, scrolls, captions, and profile
composition are project-specific additions.

## Rebuild

From the repository root, with Node.js and Python installed:

```sh
npm install --no-save --package-lock=false @resvg/resvg-js
python -m pip install Pillow
python scripts/configure_classic.py
python scripts/prepare_classic.py
node scripts/render_classic.cjs
python scripts/encode_classic.py
python scripts/encode_classic_webp.py
python scripts/build_profile_readme.py
```

The preparation script downloads the credited Kakashi and Sasuke GIFs when the
saved source files are missing, and otherwise reuses the preserved originals. It also
copies the existing local Naruto source GIFs. Work frames go in `.classic-frames/`;
do not commit this directory or `node_modules/`. Final assets are in
`assets/classic/`. The source activity JSON must be present before rendering.
Pillow needs WebP support to create the optimized animation variants.

Use `node scripts/render_classic.cjs --preview` to export the static panels before
rendering full animations. The compositor uses existing Windows Arial/Consolas
fonts when present, and otherwise falls back to installed system fonts.
