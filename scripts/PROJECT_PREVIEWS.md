# Project UI recordings

These GIFs show actual project UI with sample data. They are not generated app mockups.

## Sources

- Family Guard local source: `a968a8f10b38c08f038439bb92f9df2e03dc0519` from `asuwathkumaresh07-cyber/childguard-ak-`.
- EASATA local source: `b4b19e2ea0b49f9de3e2d1f6371713ffebd5320d` from `asuwathkumaresh07-cyber/EASATA`.
- Recorded on December 3, 2026.

## Family Guard

`capture_family_guard.dart` uses the original Flutter `ChildCompanionCard` and `ChildActivityChart` widgets. It opens the original learning and focus dialogs, animates the original hamster, and supplies a sample task and seven sample activity records. It uses a capture scaffold around the real widgets; it is not an end-to-end Android recording. VPN, accessibility, location, native device services and cloud synchronization are not exercised.

Copy this file temporarily into the Child app's `test/` folder. Set `PROFILE_CAPTURE_DIR` to this repository's `captures/family` folder and run `flutter test` on that file. The capture loads the Windows Segoe UI and Material Icons fonts; adjust the font paths on other systems. The temporary test can be removed after capture.

## EASATA

Start the original frontend with `npm ci` and `npm run dev -- --host 127.0.0.1 --port 5173`. Install Playwright in this repository's ignored `.capture-tools` directory and run `node scripts/capture_easata.cjs`. The recorder uses an isolated headless Chrome session and the app's own simulation routes.

The recorder sets the existing auto-email preference to off. It captures the dashboard, high-risk scenario, simulated result, explanations and updated dashboard. The frontend simulation's scoring is rules-based; this recording does not demonstrate backend CatBoost inference or real payment processing. No email is sent.

## Export

Run `python scripts/render_project_previews.py` with Pillow installed. It arranges the captured UI frames into profile-sized layouts and exports looping GIFs plus static PNG posters. It preserves the captured UI rather than drawing replacement app screens. Raw frame folders and capture dependencies are ignored by Git.

The desktop showcases use a highlighted step guide and brief fades between recorded scenes. For EASATA's mobile recording, run the same capture script with `PROFILE_CAPTURE_MOBILE=1`; it uses the application's responsive layout at a 430-pixel viewport. The renderer also exports portrait GIFs and posters for both projects. The README's picture sources choose these versions on narrow screens, with static alternatives for reduced-motion preferences.

The profile's EASATA button points to the existing hosted demo. Its availability is separate from this locally recorded preview. Family Guard's button opens its recorded UI preview; it is not labelled as a hosted Android app.
