# Dragon Ball Dev Dojo

The profile has one inline anime GIF: a fresh adult Goku solo transformation/action loop, with alternate desktop and phone encodings. Its source is native 889×500 at 20fps, 73 frames / 3.65 seconds; it is not labelled 1080p or upscaled. The hero GIF renditions use 55 frames at 15fps. Live activity is placed immediately after the hero, before About and projects. Headings use typography and abstract rules; the developer card uses an AK monogram. No character footage is repeated in these still images. Project recordings open on click. Electric-blue, emerald and orange accents remain over neutral navy and white. All five complete professional project descriptions and demonstration scope notes are preserved.

## Mouse interaction

The public companion is recorded in `dragonball_site.json`. GitHub's README renderer cannot run mouse-controlled JavaScript. The companion supports mouse/touch guidance, pause/replay, one-step feeding, speed controls and switching between GitHub and LeetCode. Its only video player is the new Goku clip. Viewport observers pause the clip when the live arena takes focus, and pause simulation progress when the arena is out of view. The cast selector and old companion video files were removed.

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

`assets/dragonball/motion` retains 28 desktop/phone compositions. Only the hero animation is embedded; headings and the ID use their graphic PNG stills. Earlier unused animated compositions are archived. The new raw Goku clip and poster are in `assets/dragonball/goku`. [Exact source and technical metadata](goku_source.json) and `prepare_goku.py` document rebuilding it. The public source is [Goku's Super Saiyan transformation/action loop](https://gifdb.com/gif/dragon-ball-super-broly-goku-super-saiyan-transformation-wtaomrz739nm81nb.html). The source watermark is retained. The delivered MP4 is genuine H.264; the upstream URL ending in `.mp4` serves GIF bytes.

Earlier archived footage credits:

- Goku + Vegeta reaction: [Tenor source](https://tenor.com/view/broken-goku-vegeta-the-table-funny-memes-gif-6621589094510262030).
- Gohan + Krillin + Piccolo reaction: [Tenor source](https://tenor.com/view/gohan-krillin-piccolo-anime-dbz-gif-17826400).
- Piccolo + Gohan: [Tenor source](https://tenor.com/en-GB/view/gohan-piccolo-clothes-beam-super-hero-dragon-ball-gif-25846968).
- Goku + Vegeta victory dance: [Tenor source](https://tenor.com/view/dancing-goku-dragon-ball-vegeta-lol-gif-16699723).

The motion stage, renderer, and optimiser are `db_motion_stage.html`, `render_db_motion.cjs`, and `optimize_db_motion.py`. Download and decode sources with `prepare_dragonball.py`, serve the repository on port 8097, then run the renderer. Authoring uses Chrome, Node, Python, Pillow, and imageio-ffmpeg. Scheduled stats refresh uses only Python's standard library.

Both fonts are from Google Fonts and licensed under the SIL Open Font License; license texts are stored alongside them. Dragon Ball imagery belongs to its respective rights holders. This is a fan-made developer profile with no affiliation or endorsement. Actual project recordings retain their original colours and factual limitations.
