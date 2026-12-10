# AoT motion edition

The current visual identity uses **genuine Eren Yeager reaction and transformation footage**. The banner is a debugging meme: calm Eren, a transformation after a type error, and a reaction when the compiler still refuses the fix. The earlier generated illustrations are retired from the profile.

## Visual system

The authored graphics use charcoal `#101113`, warm ivory `#EEE5D4`, and crimson `#BA3A32`, with an approximate 60/30/10 balance across the page. Source footage is graded into these families. Actual project recordings preserve their original colours for accuracy. Typography remains steady and legible while footage, scan lines, particles, and accents move.

The profile contains a cinematic hero, a fan-made Survey Corps ID card, and twelve distinct section/project motion headings, each with desktop and phone compositions. Every scene has animated WebP, GIF, MP4, and reduced-motion PNG outputs. Animated WebP is preferred because it retains more detail at a smaller size; GIF is the fallback. The MP4 exports retain the full authored dimensions and 20 frames per second. GIF fallbacks are optimized under 10 MiB. Source footage remains at its actual resolution inside the heading layout; it is not represented as newly filmed HD material.

The hero uses actual Eren footage with three caption phases: “Me: just a quick fix,” “One type error later,” and “The compiler: still no.” The ID card uses a moving Eren reaction clip, the developer's own name and codename, a fictional developer role, a moving credential scan, a subtle card tilt, and a light sweep. The footage is not represented as the developer's photograph. All section headings also use genuine Eren character motion. Still images are provided only as reduced-motion alternatives.

Professional project descriptions and the original demonstration scope notes are retained verbatim. Each project also links to an MP4 export of its existing demonstration GIF; no new functionality or telemetry is simulated in those exports.

## Motion sources and credits

- Eren moving forward: [Tenor source page](https://tenor.com/view/attack-on-titan-eren-yeager-titans-war-anime-gif-19920254).
- Eren transformation: [Tenor source page](https://tenor.com/view/attack-on-titan-eren-yeager-attack-titan-eren-transform-eren-transformation-gif-20936554).
- Eren close-up: [Tenor source page](https://tenor.com/view/eren-yeager-aot-attack-on-titan-anime-talk-tachi-gif-24701018).
- Direct footage URLs: [eren_sources.json](eren_sources.json).
- Earlier generated illustrations and prompts, no longer displayed: [archive notes](EREN_ART.md).

Attack on Titan imagery belongs to its respective rights holders. This is a fan-made developer profile with no affiliation or endorsement. Full source frames are contained inside the heading panel rather than cropped to hide source credits.

## Rebuild motion assets

Authoring dependencies: Python with `imageio-ffmpeg` and Pillow, Node 24 or newer, and Chrome. Public-stat refresh uses only Python's standard library. Downloading media requires network access.

```powershell
python scripts/prepare_aot_motion.py
python -m http.server 8096 --bind 127.0.0.1
# In a second terminal:
node scripts/render_aot_motion.cjs --resume
python scripts/optimize_motion.py
python scripts/build_aot.py
```

Scene layouts live in `scripts/motion-stage.html`, heading text and source assignments in `scripts/motion_scenes.json`, and README assembly in `scripts/build_aot_v3.py`. The renderer uses a separate headless Chrome profile, retrieves Canvas frames through its own local DevTools connection, and encodes them with FFmpeg. The current generated media is in `assets/aot/eren-motion`; genuine project videos remain at `assets/aot/motion/demos`. Temporary decoded frames and downloaded sources stay in ignored `.preview` folders. Use `--preview` to render only stills, `--only=about` to render one output, or `--encode-only` to encode cached frames.

Use `--features` to render only the transformation banner and video-portrait ID card in both layouts. Their new filenames (`hero-transformation` and `scout-id-video`) avoid displaying previously cached illustrated versions.

## Public activity cards

`refresh_live_stats.py` fetches two complete public calendars before replacing the last successful assets. GitHub data is read from the unauthenticated public contribution page, including validated tooltip counts. LeetCode data comes from its public GraphQL submission calendar. A failed response or a changed upstream format fails the refresh rather than inventing activity. The cards show current streak, longest streak in the displayed 365 days, active days, and contribution/submission totals, together with UTC fetch timestamps. Current streak allows today to remain incomplete. LeetCode submissions include repeat attempts; counts do not mean unique problems solved.

The SVG snake has a continuous, shaded and tapered body, scale highlights, a shaped head, eyes, and a flicking tongue. Its head and body positions interpolate smoothly; populated cells disappear when the head reaches them. Body animation and cell consumption share the same timeline. The snake does not create contributions. Still cards contain all calendar cells and no motion.

```powershell
python scripts/refresh_live_stats.py
python -m unittest discover -s scripts -p 'test_*stats.py'
python scripts/verify_aot.py
```

## Six-hour Windows refresh

The user selected a local Windows schedule. `automation/install-windows-refresh.ps1 -RunNow` installs **Asuwath-Profile-Live-Stats**, which repeats every six hours and catches up when the PC/session is available. It runs as the current user with limited privileges, has a 15-minute timeout, and prevents overlapping runs. No password or API token is placed in the repository or the task action.

A dedicated sparse checkout is kept at `%USERPROFILE%\.profile-refresh\repo`; the renderer does not modify the user's working copy. The task fetches the latest `main`, regenerates `assets/aot/live`, commits only those public assets as **Profile Refresh Bot**, and pushes using the existing GitHub CLI credential helper. The bot email is separate from the user's email, so routine refresh commits do not artificially maintain the user's GitHub streak. Its last run is recorded at `%USERPROFILE%\.profile-refresh\last-run.log`. It needs this PC to be running with the configured user session available, plus working internet and GitHub credentials. It is a periodic refresh, not a live websocket feed. GitHub image caching can delay display of newly published assets.

To inspect or disable the schedule, use Windows Task Scheduler or:

```powershell
Get-ScheduledTask -TaskName 'Asuwath-Profile-Live-Stats'
Get-ScheduledTaskInfo -TaskName 'Asuwath-Profile-Live-Stats'
Disable-ScheduledTask -TaskName 'Asuwath-Profile-Live-Stats'
```
