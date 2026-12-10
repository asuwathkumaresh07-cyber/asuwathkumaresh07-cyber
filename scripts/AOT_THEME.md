# Attack on Titan profile

The current motion edition, animated ID card, live GitHub and LeetCode cards, and six-hour Windows refresh are documented in [AOT_MOTION.md](AOT_MOTION.md). The material below describes the earlier static/SVG edition and its optional GitHub Actions setup; the Windows task is now the selected refresh method.

The current cinematic profile uses generated anime artwork with Levi and the Colossal Titan, ivory typography, charcoal surfaces, and crimson accents. Desktop and phone use separately composed banners. Chapter headings, status graphics, and the calendar are code-native SVGs. Project descriptions, links, recordings, and their limitations are preserved from the preceding profile. [Artwork prompts and current rebuild notes](AOT_V2_ART.md).

## Rebuild

Python 3.12 or newer, with no third-party dependencies:

```sh
python scripts/build_aot.py
python scripts/leetcode_snake.py --username Whatever077
python -m unittest discover -s scripts -p 'test_leetcode_snake.py'
```

`README.original.md` is the source for the preserved project sections. The current assembly text lives in `scripts/build_aot_v2.py`; `build_aot.py` invokes it for compatibility. The LeetCode command fetches the public `matchedUser.userCalendar(year:)` GraphQL field directly from LeetCode. No password, session cookie, or API key is used.

The renderer shows the latest 365 days, aligned to a Sunday-first grid. Counts are daily **submissions**, including repeat attempts, rather than unique problems solved. Current streak is calculated from UTC dates, ending today or yesterday. Longest streak is for the 365-day display window. Older years are fetched when needed to calculate a current streak crossing January. The generated public JSON snapshot records the fetch time. Failures exit before replacing existing assets.

The snake follows an adjacent serpentine path, its tail follows the head, and populated cells disappear as it consumes them. It is a 30-second looping SVG animation, rather than a keyboard-playable game. The still calendar preserves all cells and is selected for reduced-motion preferences. LeetCode's undocumented public endpoint may change or rate-limit requests; the last successful card stays visible with its timestamp.

## Enable daily refresh

The prepared workflow is at `automation/leetcode-snake.yml`. Copy it to `.github/workflows/leetcode-snake.yml` on `main` to activate it. It runs daily at 01:23 UTC (06:53 IST), supports manual dispatch, and needs only the built-in `GITHUB_TOKEN` with `contents: write`. No repository secrets are needed. If the repository restricts Actions write access, enable read/write workflow permissions in Settings → Actions → General.

The workflow is stored outside `.github/workflows` because the GitHub CLI credential available during authoring has `repo` scope but lacks `workflow` scope. The checked-in image is real fetched data; it will remain a dated snapshot until the workflow is activated.

The reference workflow stages the entire `assets/aot` directory so that both desktop and phone calendars refresh together.

## Research references

- [Parv-01 profile](https://github.com/Parv-01/Parv-01): Attack on Titan profile inspiration. No personal biography or source graphics copied.
- The salute GIF is [this Giphy animation](https://media.giphy.com/media/4vaCmXkHTr8Z1GKPWk/giphy.gif), referenced by that profile; the embedded source watermark is preserved. Attack on Titan imagery belongs to its respective rights holders. The still alternative is an original vector poster.
- [Platane/snk](https://github.com/Platane/snk): reference for the animated calendar snake concept. Its Action uses GitHub contributions; this renderer is independently implemented against LeetCode data.
- [leetcode-calander-svg](https://github.com/shailesh-hacker/leetcode-calander-svg): reference for LeetCode calendar cards.
- [OpenUwU/anime-readme-quotes](https://github.com/OpenUwU/anime-readme-quotes): researched AoT quote theme; no hosted quote service is required by this profile.

This is a fan-made profile inspired by Attack on Titan, with no affiliation or endorsement.
