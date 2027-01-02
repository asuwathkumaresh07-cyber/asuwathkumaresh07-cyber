<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/studio/cover-mobile.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/cover.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/studio/cover-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/studio/cover-mobile.gif">
  <source type="image/webp" srcset="assets/studio/cover.webp">
  <img src="assets/studio/cover.gif" width="1440" alt="Asuwath Kumaresh. Software, security, and applied AI. An illustrated late-night workspace with a sleeping cat, rising coffee steam, and gently moving stars.">
</picture>

<br>

<p align="center">
  <a href="#the-streaks"><strong>STREAKS</strong></a> &nbsp; · &nbsp;
  <a href="#selected-work"><strong>WORK</strong></a> &nbsp; · &nbsp;
  <a href="#the-toolbox"><strong>TOOLBOX</strong></a> &nbsp; · &nbsp;
  <a href="#outside-the-debugger"><strong>OFF DUTY</strong></a> &nbsp; · &nbsp;
  <a href="#activity--practice"><strong>ACTIVITY</strong></a> &nbsp; · &nbsp;
  <a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories"><strong>REPOSITORIES ↗</strong></a>
</p>

## The streaks

Consistency, with receipts.

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/aot/live/studio-streaks-mobile-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/live/studio-streaks-still.svg">
  <source media="(max-width: 600px)" srcset="assets/aot/live/studio-streaks-mobile.svg">
  <img src="assets/aot/live/studio-streaks.svg" width="1440" alt="GitHub and LeetCode streak dashboard: large current or explicitly dated recorded streaks, longest streaks, active days, activity heatmaps, and verification timestamps.">
</picture>

[**GitHub contributions ↗**](https://github.com/asuwathkumaresh07-cyber?tab=overview) &nbsp; · &nbsp; [**LeetCode / Whatever077 ↗**](https://leetcode.com/u/Whatever077/)

<sub>Dates and fetch times are shown on each board. An older snapshot is labeled “recorded streak,” not current. Streaks use UTC; today's unfinished activity does not end a streak. LeetCode counts submissions, including repeat attempts. Longest streaks cover the displayed 365 days.</sub>

### Thoughtful software. A healthy amount of curiosity.

I'm Asuwath, also known as **Whatever07**. I build applications around digital wellbeing, security investigations, explainable AI, and practical learning. I enjoy making complicated workflows easier to understand and use.

My work moves between Flutter apps, React interfaces, Python services, and local AI experiments. I care about the interface, the explanation behind a result, and what happens when someone does the thing the happy-path demo didn't account for.

> The username says “whatever.” The attention to detail suggests otherwise.

## Selected work

### 01 — Family Guard

<a href="https://github.com/asuwathkumaresh07-cyber/childguard-ak-">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/studio/family-guard-mobile.png">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/family-guard.png">
    <source media="(max-width: 600px)" type="image/webp" srcset="assets/studio/family-guard-mobile.webp">
    <source media="(max-width: 600px)" srcset="assets/studio/family-guard-mobile.gif">
    <source type="image/webp" srcset="assets/studio/family-guard.webp">
    <img src="assets/studio/family-guard.gif" width="1440" alt="Family Guard: calmer screens, better routines. A looping recording of the actual Flutter child interface, with its companion, tasks, and focus controls." loading="lazy">
  </picture>
</a>

<br>

Connected parent and Android child apps for **device controls, screen-time routines, tasks, and rewards**. A parent dashboard brings activity and settings together; the child experience adds learning activities and animated companions.

**Flutter · Dart · Android · SQLite · Supabase**

[**View the project ↗**](https://github.com/asuwathkumaresh07-cyber/childguard-ak-) &nbsp; · &nbsp; [Full UI walkthrough](assets/family-guard-ui-demo.gif)

<details>
<summary>Implementation and preview notes</summary>

App and website controls, daily limits, location and geofence views, and parent-approved time rewards. Android VPN and accessibility services support device controls; a local SQLite event queue connects to Supabase authentication, database, and realtime features.

The preview shows actual Flutter widgets with sample data. Android device services and cloud synchronization are outside this recording.

</details>

### 02 — EASATA

<a href="https://easata.onrender.com/">
  <picture>
    <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/studio/easata-mobile.png">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/studio/easata.png">
    <source media="(max-width: 600px)" type="image/webp" srcset="assets/studio/easata-mobile.webp">
    <source media="(max-width: 600px)" srcset="assets/studio/easata-mobile.gif">
    <source type="image/webp" srcset="assets/studio/easata.webp">
    <img src="assets/studio/easata.gif" width="1440" alt="EASATA: from a risk signal to an informed decision. A looping frontend simulation showing the transaction dashboard, payment scenarios, results, and explanations." loading="lazy">
  </picture>
</a>

<br>

A transaction-risk demonstration connecting **suspicious-payment analysis, supporting explanations, analyst review, and customer verification**. It explores the workflow around a risk score: investigating an alert, understanding the evidence, and deciding what comes next.

**React · TypeScript · FastAPI · CatBoost · SHAP · SQLite**

[**Open the demo ↗**](https://easata.onrender.com/) &nbsp; · &nbsp; [Source code](https://github.com/asuwathkumaresh07-cyber/EASATA) &nbsp; · &nbsp; [Full UI walkthrough](assets/easata-ui-demo.gif)

<details>
<summary>Implementation and preview notes</summary>

The project includes CatBoost scoring, SHAP-based explanations, analyst review, simulated account actions, case management, and an audit trail. Anomaly signals are presented separately; a flagged score supports review and is not proof of fraud.

The animation shows the frontend simulation with synthetic payments, rules-based scores, and simulated outcomes. It does not demonstrate backend model inference or real payment processing.

</details>

### Also in the workshop

**[RecallMind](https://github.com/asuwathkumaresh07-cyber/recallmind)** — Turn notes into study plans, quizzes, flashcards, and source-linked study guides. Flutter, Dart, and SQLite, with optional AI generation. [Try it ↗](https://asuwathkumaresh07-cyber.github.io/recallmind/)

**[CyberSentinel](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)** — Brand impersonation and phishing investigations, from lookalike-domain discovery to evidence reports and analyst review. Python, Streamlit, and FastAPI.

**[Daywell](https://github.com/asuwathkumaresh07-cyber/FocusFlow)** — Tasks, focus sessions, progress tracking, and an animated companion, with optional on-device AI. Flutter, SQLite, and llama.cpp / llamadart.

<sub>The original plan was one side project. The original plan has declined to comment.</sub>

## The toolbox

**Interfaces** &nbsp; Flutter · Dart · React · TypeScript · JavaScript<br>
**Services & data** &nbsp; Python · FastAPI · Supabase · SQLite<br>
**Applied AI** &nbsp; CatBoost · SHAP · computer vision experiments · on-device language models

Currently exploring CTFs, reverse engineering, web and network security, and AWS cloud security. I like tools that make a problem easier to reason about. Their dependency trees sometimes have other ambitions.

## Outside the debugger

A little anime. A little cinema. An unreasonable number of ideas.

- **Naruto:** keep going. Calling it a training arc is excellent PR for a difficult bug.
- **One Piece:** stay curious. I set out for one feature and returned with a new backlog.
- **Iron Man:** build, test, improve. My workshop has fewer flying suits and more charging cables.
- **Batman:** have a plan. Then test the backup plan before dramatically disappearing.

<details>
<summary><strong>A few notes from the unofficial engineering handbook</strong></summary>

**“It works on my machine.”** Congratulations to your laptop on its promotion to production.

**“It's only a five-minute change.”** A fascinating estimate from someone who hasn't opened the file.

**“We'll document it later.”** Future me appreciates the mystery. Allegedly.

</details>

## Activity & practice

[**GitHub contributions ↗**](https://github.com/asuwathkumaresh07-cyber?tab=overview) &nbsp; · &nbsp; [**LeetCode / Whatever077 ↗**](https://leetcode.com/u/Whatever077/)

<details>
<summary>Open the GitHub and LeetCode activity boards</summary>

### GitHub

<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/live/github-calendar-mobile.svg">
  <img src="assets/aot/live/github-calendar.svg" width="1000" alt="Recorded GitHub public contribution calendar, activity totals, streaks, and fetch timestamp." loading="lazy">
</picture>

### LeetCode

<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/live/leetcode-calendar-mobile.svg">
  <img src="assets/aot/live/leetcode-calendar.svg" width="1000" alt="Recorded LeetCode submission calendar, activity totals, streaks, and fetch timestamp for Whatever077." loading="lazy">
</picture>

Boards show recorded public data with fetch times on each card. Refresh runs every six hours while the configured Windows PC and user session are available. Streaks use UTC days; LeetCode totals count submissions, including repeated attempts.

</details>

---

<p align="center"><strong>Made with curiosity. Maintained with patience.</strong><br>
<a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">Take a look around ↗</a></p>

<details>
<summary>Visuals and motion</summary>

The workspace is an original illustration, not a screenshot of my room. The cover and project cards use self-hosted looping images with separate mobile layouts, GIF fallbacks, and stills for reduced-motion preferences. The project animations use the existing UI recordings described above.

[Artwork provenance and rebuild instructions](scripts/STUDIO_DESIGN.md)

</details>
