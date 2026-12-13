# Naruto profile with live activity

The README uses a polished Naruto mission dossier design with a new static cover illustration, vector headings and responsive ID layouts. All five projects use the same single-column frame with a unique title GIF, complete professional summary, three feature groups, technology stack, source/demo links and an expandable preview. Eight different GIFs play throughout the profile. Each clip is used exactly once per page; the limit applies to repeats, not the total number of animations. Five GIFs belong to project headers; three remain in the personal and activity sections. Sasuke and Kakashi moved into EASATA and RecallMind rather than being repeated. The static fan ID is `assets/naruto/polished/shinobi-id.svg`, with a separate mobile composition. Its portrait comes from the new generated fan illustration.

GitHub and LeetCode activity use the existing scheduled public snapshots in `assets/aot/live`. SVG motion shows a growing summon following real active days. Clicking either board opens that provider on the public interactive page: hover dates, guide with mouse or touch, pause, replay, step or change speed. Interaction does not change real activity. Public refresh runs every six hours while the configured Windows PC and user session are available. UTC streaks and submission counts are labelled on the boards.

Rebuild the static artwork with `python scripts/prepare_naruto_polish.py`, then assemble the README with `python scripts/build_naruto_profile.py`. The cover was generated with the built-in imagegen tool; [full prompt and provenance](../assets/naruto/polished/cover-art.provenance.json) are included. Compatibility theme commands use this builder. `README.original.md` remains the unmodified original Naruto template. The companion source is mirrored in `companion/dragon-dev-dojo`.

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
| Family Guard | Naruto and Hinata embracing | [Tenor](https://tenor.com/view/naruto-hinata-anime-love-sweet-gif-10887845) |
| EASATA | Sasuke activating Chidori | [Tenor](https://tenor.com/view/sasuke-uchiha-chidori-rinnegan-sharingan-gif-25245431) |
| RecallMind | Kakashi reading his book | [Tenor](https://tenor.com/view/kakashi-hatake-reading-gif-13599148) |
| CyberSentinel | Itachi observing with Sharingan | [Tenor](https://tenor.com/view/itachi-sharingan-eyes-anime-naruto-gif-17453172) |
| Daywell | Rock Lee giving a thumbs-up | [Tenor](https://tenor.com/view/rock-lee-thumbs-up-rock-lee-thumbs-up-smile-naruto-gif-19157430) |

The README uses one-column HTML table frames for GitHub compatibility. The public companion uses matching responsive cards, and places theme artwork in a separate well from actual project previews. All 15 feature descriptions, stack details and recording limitations are preserved in `naruto_projects.json`.
