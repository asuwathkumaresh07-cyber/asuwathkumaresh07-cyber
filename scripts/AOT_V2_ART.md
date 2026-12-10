# Cinematic AoT profile / v2

The current animated presentation and local six-hour refresh are documented in [AOT_MOTION.md](AOT_MOTION.md). This file preserves the v2 artwork provenance and exact generation prompts reused by the motion edition.

This revision replaces the earlier simple vector hero with two high-resolution illustrations, separately composed for desktop and phone. The page uses charcoal, ivory, and crimson; readable chapter graphics; a responsive LeetCode card; short personal jokes; and professional project descriptions. All five full project descriptions and their limitations are retained verbatim. Two featured projects are visible, and three additional project details are expandable under a concise project index.

## Rebuild

```sh
python scripts/build_aot.py
python scripts/leetcode_snake.py --fixture assets/aot/leetcode.json
python scripts/verify_aot.py
python -m unittest discover -s scripts -p 'test_leetcode_snake.py'
```

Omit `--fixture` to fetch fresh public calendar data. Source text and SVG layout live in `build_aot_v2.py`. The LeetCode snake uses responsive desktop and phone compositions, with still alternatives for reduced motion. No hosted stats-card service is required. Daily automation is still subject to the activation notes in [AOT_THEME.md](AOT_THEME.md).

## Artwork / built-in imagegen

Generated using the built-in imagegen tool, copied into the repository at:

- `assets/aot/hero-cinematic.png` — desktop banner, 2172 × 724.
- `assets/aot/hero-cinematic-mobile.png` — dedicated portrait phone banner, 1122 × 1402.

These PNG files are the final generated outputs. Rebuilds reuse the checked-in files and do not make image generation or API calls. Attack on Titan characters and imagery belong to their respective rights holders. This is a fan-made developer profile.

### Desktop generation prompt

Create a polished premium anime key visual and GitHub developer profile banner inspired by Attack on Titan. Very wide landscape 3:1 composition, high detail 2400x800 or similar. A serious cinematic illustrated scene, not flat vector graphics. On the right, Levi Ackerman in dark green Survey Corps cloak, sharp expressive face, windswept black hair, holding dual blades and ODM gear, with intense red rim light. Behind him, enormous Colossal Titan emerging above the ancient stone walls, glowing eyes, intricate exposed muscle linework, billowing steam, tiny burning city lights below. Epic manga crosshatching, sophisticated anime painting, rich charcoal black and bone white with deep crimson and muted olive, atmospheric smoke and ember sparks, strong contrast. Left 55 percent mostly dark atmospheric negative space reserved for title typography. Include EXACT highly legible editorial typography on the left, no other words: small top eyebrow 'SURVEY CORPS / DEVELOPER DIVISION'; huge bold condensed ivory title in two lines 'ASUWATH' and 'KUMARESH'; below it smaller crimson subtitle 'I SHIP CODE. THE BUGS SHIP THEMSELVES.'; tiny bottom left 'SOFTWARE  /  SECURITY  /  APPLIED AI'. Typography should look like expensive anime film poster art direction, with aligned margins and precise spacing. No watermark, no UI cards, no fake buttons, no mockup border. Detailed and visually striking, suitable as the entire top banner of a GitHub profile. Keep all text comfortably inside canvas margins.

### Phone composition prompt

Reference image: the completed desktop banner above, passed as a local image reference to the built-in tool.

Create the mobile portrait companion to this exact GitHub profile banner, using the attached banner as the visual reference. Recompose into a 4:5 portrait, high resolution, preserving the same premium intricate anime painting and manga crosshatching, ivory typography, charcoal black, crimson embers, olive cloak. Levi Ackerman with dual blades occupies the bottom right; the Colossal Titan behind walls in smoky red light fills middle background. Top portion is dark negative space with exact typography, large enough to be readable on a 390px mobile screen: small eyebrow 'SURVEY CORPS / DEVELOPER DIVISION'; huge condensed ivory title on two lines 'ASUWATH' / 'KUMARESH'; bold crimson subtitle on two lines 'I SHIP CODE.' / 'THE BUGS SHIP THEMSELVES.' Bottom small text 'SOFTWARE / SECURITY / APPLIED AI'. All text must be correctly spelled, fully within generous safe margins and must not overlap faces. Same characters, same polished poster design, no additional text or watermark.
