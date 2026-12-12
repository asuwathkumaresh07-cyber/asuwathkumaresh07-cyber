# Dragon Ball Dev Dojo

The profile uses one inline reaction GIF: a single Goku and Vegeta clip in the hero, with alternate desktop and phone encodings. All anime footage retains its original RGB colours. Section headings and the multi-character developer card are still images. Project preview images are stills, with recordings available on click. Bangers display lettering and Space Grotesk labels use bright electric-blue (`#3983FF`), emerald (`#39D99A`), and orange (`#FFAB3B`) accents over neutral navy and white. Personal copy is sarcastic; all five complete professional project descriptions and demonstration scope notes are preserved under expandable details.

## Mouse interaction

The public companion is recorded in `dragonball_site.json`. GitHub's README renderer cannot run mouse-controlled JavaScript. Its animated preview links to the companion page, which supports mouse/touch guidance, switching the character cast, subtle hover tilt, pause/replay, one-step feeding, speed controls, and switching between GitHub and LeetCode activity.

The website source is maintained in the sibling `dragon-dev-dojo` Sites project. A reviewable source copy is also stored under `companion/dragon-dev-dojo` in this repository. It is buildless HTML, CSS, and JavaScript; no visitor account or credentials are required. The page fetches the public JSON data from this repository and falls back to its dated bundled snapshot on a network failure. Interactive play never updates the recorded contributions or submissions.

## Dragon routing and growth

`dragon_path.py` builds a Sunday-first calendar of the latest 365 days. Only positive-count dates become food. The dragon finds the nearest reachable food with breadth-first search and checks that the proposed move keeps its tail reachable. If a direct food route would trap it, it follows the vacating tail or another safe step to reopen space. It never crosses its own occupied body. Each active day is consumed once and adds 0.22 tiles to its visible body length, starting at 3 tiles. All targets, growth events, and routes are exported in the public snapshot.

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

`assets/dragonball/motion` retains 28 desktop/phone compositions with WebP, GIF, MP4, and PNG alternatives. The profile now embeds only the hero's animation; the remaining compositions use their PNG stills. The hero plays one Goku and Vegeta reaction, and the fan-made Capsule Corp licence keeps a still cast montage. Source assignments are in `db_scenes.json`; exact public source pages and MP4 URLs are in `dragonball_sources.json`.

- Goku + Vegeta reaction: [Tenor source](https://tenor.com/view/broken-goku-vegeta-the-table-funny-memes-gif-6621589094510262030).
- Gohan + Krillin + Piccolo reaction: [Tenor source](https://tenor.com/view/gohan-krillin-piccolo-anime-dbz-gif-17826400).
- Piccolo + Gohan: [Tenor source](https://tenor.com/en-GB/view/gohan-piccolo-clothes-beam-super-hero-dragon-ball-gif-25846968).
- Goku + Vegeta victory dance: [Tenor source](https://tenor.com/view/dancing-goku-dragon-ball-vegeta-lol-gif-16699723).

The motion stage, renderer, and optimiser are `db_motion_stage.html`, `render_db_motion.cjs`, and `optimize_db_motion.py`. Download and decode sources with `prepare_dragonball.py`, serve the repository on port 8097, then run the renderer. Authoring uses Chrome, Node, Python, Pillow, and imageio-ffmpeg. Scheduled stats refresh uses only Python's standard library.

Both fonts are from Google Fonts and licensed under the SIL Open Font License; license texts are stored alongside them. Dragon Ball imagery belongs to its respective rights holders. This is a fan-made developer profile with no affiliation or endorsement. Actual project recordings retain their original colours and factual limitations.
