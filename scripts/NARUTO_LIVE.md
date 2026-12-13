# Naruto profile with live activity

The README uses a polished Naruto mission dossier design with a new static cover illustration, vector headings and responsive ID layouts. Long project feature lists and previews are in expandable sections; the professional descriptions are preserved. Exactly one GIF is embedded once: `assets/naruto-reaction-v2.gif`. The static fan ID is `assets/naruto/polished/shinobi-id.svg`, with a separate mobile composition. Its portrait comes from the new generated fan illustration.

GitHub and LeetCode activity use the existing scheduled public snapshots in `assets/aot/live`. SVG motion shows a growing summon following real active days. Clicking either board opens that provider on the public interactive page: hover dates, guide with mouse or touch, pause, replay, step or change speed. Interaction does not change real activity. Public refresh runs every six hours while the configured Windows PC and user session are available. UTC streaks and submission counts are labelled on the boards.

Rebuild the static artwork with `python scripts/prepare_naruto_polish.py`, then assemble the README with `python scripts/build_naruto_profile.py`. The cover was generated with the built-in imagegen tool; [full prompt and provenance](../assets/naruto/polished/cover-art.provenance.json) are included. Compatibility theme commands use this builder. `README.original.md` remains the unmodified original Naruto template. The companion source is mirrored in `companion/dragon-dev-dojo`.

[Original Naruto media credits](CLASSIC_THEME.md) / [Dragon artwork and routing](DRAGON_ART.md) / [Project recording notes](PROJECT_PREVIEWS.md)
