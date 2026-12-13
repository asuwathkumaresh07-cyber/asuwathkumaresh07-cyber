# Developer profile and Dragon Ball activity

The profile opens with native text and five professional project summaries. Complete project descriptions and demonstrations remain in expandable notes. Five distinct Ultra Instinct scenes appear as small GIF accents; the developer ID uses a static silver-haired Goku portrait. The public companion follows the same projects-first layout with normal system typography and restrained blue links.

Build the current profile with `python scripts/build_clean_profile.py`. Rebuild its compact GIFs and static ID with `python scripts/prepare_clean_media.py`. The older `build_aot.py` and `build_dragonball.py` commands call the current builder. Current README media lives under `assets/profile`; earlier large compositions remain archived.

## Mouse interaction

The public companion is recorded in `dragonball_site.json`. It contains five muted Ultra Instinct players, the static portrait ID, mouse/touch guidance, pause/replay, stepping, and speed/provider controls. Offscreen videos pause and offscreen canvas drawing stops. The user can explicitly enable the sound button for original synthesized energy ambience and feeding chimes. AudioContext is created only after a click; audio fades and suspends when muted. No anime soundtrack is auto-played. GitHub README images are silent; its live-page link provides the sound controls.

The website source is maintained in the sibling `dragon-dev-dojo` Sites project. A reviewable source copy is also stored under `companion/dragon-dev-dojo` in this repository. It is buildless HTML, CSS, and JavaScript; no visitor account or credentials are required. The page fetches the public JSON data from this repository and falls back to its dated bundled snapshot on a network failure. Interactive play never updates the recorded contributions or submissions.

## Dragon routing and growth

`dragon_path.py` builds a Sunday-first calendar of the latest 365 days. Only positive-count dates become food. The dragon starts one tile before the first active column, with its initial body on empty dates, so the first move eats a real active day. It then seeks reachable food with breadth-first search and checks that its tail remains reachable. If a direct route would trap it, it follows its vacating tail or another safe step. Each active day is eaten once and adds 0.22 tiles to a starting length of 3. The spawn, targets, growth events and routes are exported in the public snapshot. SVGs hold the fully grown pose for 3.2 seconds before looping; the companion automatically replays after the same pause.

Empty squares can be crossed to reach food. They are not eaten and do not cause growth. A travelling sine wave flows from neck to tail, perpendicular to a smooth interpolated route, with the head anchored to its food path. Its phase follows forward distance, so pause freezes the wave. The continuous emerald body has directional shading, scale rows and a cream underside. Generated creature artwork supplies a detailed scaled head with antlers and four compact muscular limbs. Far limbs sit behind the torso; near limbs in front. The two pairs follow stable shoulder and hip positions instead of stick lines extending from the body. [Artwork, exact prompts and source files](DRAGON_ART.md) document the built-in image generation workflow. The SVG previews use the same sprites, smoothing and wave formula. Visual movement never changes the safe route or recorded activity.

The renderer in `dragon_activity.py` and `dragon_svg_art.py` makes animated SVG previews, embedding the optimized transparent PNG sprites so GitHub needs no external image requests. Still alternatives support reduced-motion preferences. `motion_activity.py` remains a compatibility entry point for scheduled refresh. Snapshots remain at `assets/aot/live`. The sparse Windows checkout includes `scripts`, `assets/aot/live` and the two optimized `assets/dragonball/dragon/*-v3.png` sprites.

```powershell
python scripts/refresh_live_stats.py
python scripts/build_aot.py
python -m unittest discover -s scripts -p 'test_*.py'
python scripts/verify_aot.py
python scripts/verify_db_motion.py
```

All data is public. Current streaks use UTC days and allow today to remain incomplete. Longest streaks are for the displayed 365 days. LeetCode counts are submissions including repeat attempts. The SVG and website show fetch times. Six-hour updates use the existing Windows task while that PC/user session is available; automatic refresh commits use a separate bot identity so they do not artificially maintain the user's streak.

## Motion assets and footage

`assets/dragonball/motion` retains earlier desktop/phone compositions as an archive. The current README uses compact raw clips under `assets/profile`, with still alternatives for reduced motion. The public companion uses the corresponding MP4s at compact sizes. The new raw Goku clip and poster are in `assets/dragonball/goku`. [Exact source and technical metadata](goku_source.json) and `prepare_goku.py` document rebuilding it. The public source is [Goku's Super Saiyan transformation/action loop](https://gifdb.com/gif/dragon-ball-super-broly-goku-super-saiyan-transformation-wtaomrz739nm81nb.html). The source watermark is retained. The delivered MP4 is genuine H.264; the upstream URL ending in `.mp4` serves GIF bytes.

Earlier archived footage credits:

- Goku + Vegeta reaction: [Tenor source](https://tenor.com/view/broken-goku-vegeta-the-table-funny-memes-gif-6621589094510262030).
- Gohan + Krillin + Piccolo reaction: [Tenor source](https://tenor.com/view/gohan-krillin-piccolo-anime-dbz-gif-17826400).
- Piccolo + Gohan: [Tenor source](https://tenor.com/en-GB/view/gohan-piccolo-clothes-beam-super-hero-dragon-ball-gif-25846968).
- Goku + Vegeta victory dance: [Tenor source](https://tenor.com/view/dancing-goku-dragon-ball-vegeta-lol-gif-16699723).

The motion stage, renderer, and optimiser are `db_motion_stage.html`, `render_db_motion.cjs`, and `optimize_db_motion.py`. Download and decode sources with `prepare_dragonball.py`, serve the repository on port 8097, then run the renderer. Authoring uses Chrome, Node, Python, Pillow, and imageio-ffmpeg. Scheduled stats refresh uses only Python's standard library.

Both fonts are from Google Fonts and licensed under the SIL Open Font License; license texts are stored alongside them. Dragon Ball imagery belongs to its respective rights holders. This is a fan-made developer profile with no affiliation or endorsement. Actual project recordings retain their original colours and factual limitations.


## Ultra Instinct media and rebuilding

[Per-clip source, native dimensions, form labels, hashes and credits](ultra_instinct_sources.json) documents all five current clips and the still portrait. Original source logos are retained. Run `python scripts/prepare_clean_media.py` to build current GIFs and the simple static ID from the bundled Ultra Instinct clips. Older composited banners can still be rebuilt with the archived motion tools. The sound engine is `companion/dragon-dev-dojo/energy-sound.js`; it uses Web Audio oscillators, filtered noise and a limiter, without external audio files.
