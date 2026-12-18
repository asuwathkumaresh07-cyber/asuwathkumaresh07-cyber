# Naruto profile and interactive activity

The README opens with the original classic animated Naruto dossier rather than the generated cover illustration. Desktop and phone compositions are actual GIFs, converted from the preserved 120-frame original. Each project has a full-width animated title banner and a unique anime clip in the same 480 by 270 frame, displayed at 360px. Project descriptions, features, stack and previews remain professional. Native single-column sections replace table containers, so GitHub does not shrink different project frames to different widths. Banners, the developer ID and activity boards use a common content width.

Every displayed README visual is a GIF. Normal visuals contain changing frames; still GIFs are selected only for reduced-motion preferences. Source SVGs and PNGs remain editable assets. No GIF is embedded twice on either page. The companion source is mirrored in `companion/dragon-dev-dojo`.

GitHub and LeetCode activity use public snapshots in `assets/aot/live`. GIF boards show the fox following actual active days; the linked public canvas supports mouse/touch guidance, pause, replay, stepping and speed controls. Growth follows real meals and interaction never changes recorded activity. The six-hour Windows refresh operates while the configured PC and user session are available. UTC dates, counts and source fetch times are labelled. Unexpectedly empty GitHub responses retain a dated positive snapshot and are explicitly labelled as saved; LeetCode refresh continues independently.

Rebuild aligned media with `python scripts/prepare_aligned_media.py`, the large fox and internal motion sheet with `python scripts/render_kurama_showcase.py`, and activity boards with `python scripts/gif_activity.py`. Assemble the README with `python scripts/build_naruto_profile.py`. Generic authored heading/ID animations can be rebuilt with `python scripts/render_gif_assets.py --rasterize`.

[Original Naruto media credits](CLASSIC_THEME.md) / [Dragon artwork and routing](DRAGON_ART.md) / [Project recording notes](PROJECT_PREVIEWS.md)

## Fresh animation sources

All four downloaded GIFs retain their native dimensions and original bytes, with PNG still alternatives for reduced motion. Exact URLs, dimensions, frame counts and content hashes are recorded beside each GIF in `assets/naruto/live`. No clip is reused in another section.

- [naruto-rasengan](https://tenor.com/view/naruto-rasengan-gif-21574035) / ObitoUchiha33 on Tenor.
- [sasuke-chidori](https://tenor.com/view/sasuke-uchiha-chidori-rinnegan-sharingan-gif-25245431) / farhaan_144 on Tenor.
- [kakashi-reading](https://tenor.com/view/kakashi-hatake-reading-gif-13599148) / Kakashi27 on Tenor.
- [shikamaru-reaction](https://tenor.com/view/shikamaru-anime-scratch-head-sweat-drop-naruto-gif-16447362) / Jjocelynlopez12 on Tenor.

## Project title animations

| Project | Unique title animation | Source |
| --- | --- | --- |
| Family Guard | Subtitle-free Naruto laugh | [Tenor](https://tenor.com/view/naruto-laughing-happy-smile-anime-gif-16344288) |
| EASATA | Sasuke activating Chidori | [Tenor](https://tenor.com/view/sasuke-uchiha-chidori-rinnegan-sharingan-gif-25245431) |
| RecallMind | Kakashi reading his book | [Tenor](https://tenor.com/view/kakashi-hatake-reading-gif-13599148) |
| CyberSentinel | Itachi observing with Sharingan | [Tenor](https://tenor.com/view/itachi-sharingan-eyes-anime-naruto-gif-17453172) |
| Daywell | Rock Lee giving a thumbs-up | [Tenor](https://tenor.com/view/rock-lee-thumbs-up-rock-lee-thumbs-up-smile-naruto-gif-19157430) |

The README uses one-column HTML table frames for GitHub compatibility. The public companion uses matching responsive cards, and places theme artwork in a separate well from actual project previews. All 15 feature descriptions, stack details and recording limitations are preserved in `naruto_projects.json`.

## Kurama body and tail animation

The nine tails have root wagging, travelling curves, thinner coat outlines and short fur highlights. A 64-pose sprite mesh moves each paw independently, lifts the feet, breathes through the chest and nods the head while preserving the connected fur coat. The same poses drive GIF exports and the live canvas. The runtime sprite sheet is `assets/aot/live/kurama-motion.png`; it is an internal canvas source, never displayed as a profile image.

The completed route holds its final recorded position and count while Kurama continues breathing and wagging. Pausing freezes the body and tails. Reduced motion selects still GIFs and stops the canvas pose clock. Nine tails, meal-based growth, safe routing and real counts are preserved.

The body artwork was generated with imagegen; the original [prompt and provenance](../assets/naruto/refined/kurama-body.provenance.json) remain included. The original generated entrance illustration is retained as an editable source but is no longer used at the entrance.
