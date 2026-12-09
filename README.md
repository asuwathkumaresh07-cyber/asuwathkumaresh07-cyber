<!-- Original AoT-inspired vector artwork. All project descriptions retain their factual scope. -->
<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/hero-mobile.svg">
  <img src="assets/aot/hero.svg" width="1200" alt="Asuwath Kumaresh — Build beyond the walls. Attack on Titan inspired illustration of the walls, a titan, and a scout insignia.">
</picture>

<p align="center"><strong>Asuwath Kumaresh · Software Development · Cybersecurity · Applied AI</strong><br><em>Dedicate your heart. Then check the build logs.</em></p>

<p align="center">
  <a href="#main-quests"><strong>MISSIONS</strong></a> &nbsp; / &nbsp;
  <a href="https://easata.onrender.com/"><strong>LIVE EASATA ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><strong>RECALLMIND ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://leetcode.com/u/Whatever077/"><strong>LEETCODE ↗</strong></a>
</p>

<p align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/salute-still.svg">
  <img src="assets/aot/scouts.gif" width="700" alt="Attack on Titan: a scout dedicates their heart with the Survey Corps salute.">
</picture>
</p>


<a name="about"></a>

<p><img src="assets/aot/about.svg" width="1200" alt="SCOUT PERSONNEL FILE"></p>

I build software around **digital wellbeing, security investigations, explainable AI, and practical learning tools**. I like turning a complicated workflow into something a person can actually use.

Outside the walls: ambitious ideas, too many browser tabs, and a stack trace that thinks it is the final boss.

> **The Titans are outside. The production bug is already inside.**


<a name="main-quests"></a>

<p><img src="assets/aot/main-quests.svg" width="1200" alt="MISSIONS BEYOND THE WALLS"></p>

### Family Guard

**A connected platform for family digital wellbeing.**

Family Guard pairs a parent dashboard with an Android child application to help families manage device use through child-specific controls, clear activity views, and positive daily routines. The parent experience brings monitoring and configuration together; the child experience combines protection features with tasks, rewards, learning activities, and animated companions.

- **Family controls:** website and content-category filtering, app blocking, daily limits, and location/geofence views for the selected child.
- **Child engagement:** task deadlines, parent-approved time rewards, focus activities, optional shared check-ins, and selectable animated companions.
- **Application architecture:** Android VPN and accessibility services support device controls; a local SQLite event queue connects to Supabase authentication, database, and realtime features.

**Built with:** Flutter · Dart · Android · SQLite · Supabase

<a href="assets/family-guard-ui-demo.gif">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/family-guard-ui-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/family-guard-ui-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/family-guard-ui-demo.png">
  <img src="assets/family-guard-ui-demo.gif" width="1200" alt="Family Guard's real Flutter widgets: companion, learning quest, focus timer, and screen-time activity charts.">
</picture>
</a>

<p><a href="https://github.com/asuwathkumaresh07-cyber/childguard-ak-"><strong>VIEW SOURCE ↗</strong></a> &nbsp; · &nbsp; <a href="assets/family-guard-ui-demo.gif">Open full UI walkthrough ↗</a></p>
<sub>The recording uses real Flutter widgets with sample data. Android device services and cloud synchronization are outside this UI recording.</sub>

### EASATA

**From a transaction-risk signal to an explainable review and response.**

EASATA is a transaction-risk demonstration that connects suspicious-payment analysis, supporting explanations, analyst review, and customer verification in one workflow. It explores how a risk system can help a reviewer understand an alert and follow the next steps, rather than presenting an isolated score.

- **Risk and explanation:** point-in-time customer features, CatBoost scoring, verified reason templates, and SHAP-based analyst explanations; anomaly signals are presented separately.
- **Review and response:** payment scenarios, alert investigation, customer verification, simulated account actions, case management, and an audit trail.
- **Clear interpretation:** synthetic transaction data and simulated outcomes; a flagged score supports review and is not proof of fraud.

**Built with:** React · TypeScript · FastAPI · CatBoost · SHAP · SQLite

<a href="https://easata.onrender.com/">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/easata-ui-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/easata-ui-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/easata-ui-demo.png">
  <img src="assets/easata-ui-demo.gif" width="1200" alt="EASATA's frontend simulation moves through dashboard, payment scenarios, flagged results, and supporting risk explanations.">
</picture>
</a>

<p><a href="https://easata.onrender.com/"><strong>OPEN LIVE DEMO ↗</strong></a> &nbsp; · &nbsp; <a href="https://github.com/asuwathkumaresh07-cyber/EASATA">View source ↗</a></p>
<sub>The recording demonstrates the frontend simulation with synthetic payments, rules-based scores, and simulated outcomes. It does not demonstrate backend model inference or real payment processing.</sub>


<a name="sidequests"></a>

<p><img src="assets/aot/sidequests.svg" width="1200" alt="FIELD EXPEDITIONS"></p>

### RecallMind

**A study workflow built around the learner's own material.**

RecallMind turns imported notes into study plans, quizzes, flashcards, summaries, and additional study aids. Learners can move from source material to structured practice, inspect supporting passages, and track progress through a locally stored study library.

- **Import and organize:** paste notes or import TXT, Markdown, and text from Word documents.
- **Practice and verify:** source-linked questions and answers, quiz history, spaced-repetition cards, and study-plan completion.
- **Choose a generation mode:** source extraction works without an API key; optional OpenAI or Gemini generation uses the learner's configured provider and key.

**Built with:** Flutter · Dart · SQLite

<p align="center"><a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.gif" width="850" alt="Actual RecallMind workflow: import notes, request study materials, generate a study set, and take a quiz."></a></p>

[**Open live app ↗**](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [View source ↗](https://github.com/asuwathkumaresh07-cyber/recallmind)

### CyberSentinel

**An evidence-focused workspace for brand impersonation and phishing investigations.**

CyberSentinel helps an analyst move from lookalike-domain discovery to investigation, risk assessment, and a reviewable response. It keeps supporting observations alongside findings so the reviewer can understand both the signals that were collected and the evidence that is still missing.

- **Discover:** certificate signals, historical certificate-transparency records, and generated domain variants.
- **Investigate:** DNS, HTTP, TLS, WHOIS/RDAP, page screenshots, credential-form signals, and perceptual image similarity.
- **Review and report:** severity and confidence breakdowns, analyst decisions, PDF evidence reports, and prepared registrar notices.

**Built with:** Python · Streamlit · FastAPI · SQLite

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/CyberSentinel"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.gif" width="1000" alt="Illustrated CyberSentinel workflow: discover domains, investigate evidence, assess risk, and prepare a response with analyst review."></a></p>

<sub>Workflow animation is illustrative, not live monitoring telemetry.</sub>

[**Explore the investigation workflow ↗**](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)

### Daywell

**Personal planning and focus support with optional on-device AI.**

Daywell brings tasks, focus sessions, progress tracking, and an animated companion into a Flutter application. An optional downloaded language model generates short task steps locally, allowing the planning flow to run without a cloud API request after the model is installed.

- **Plan and execute:** editable tasks and subtasks, categories, search, focus timers, and short or long breaks.
- **Keep progress visible:** persistent streaks, once-only task rewards, milestone badges, and bonus-break redemptions.
- **Local assistance:** SQLite storage and on-device task suggestions, with an explicitly identified built-in fallback when the model is unavailable or its output is unusable.

**Built with:** Flutter · Dart · SQLite · llama.cpp / llamadart

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/FocusFlow"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.gif" width="380" alt="Daywell's recorded dashboard with an animated procedural 3D companion and responsive controls."></a></p>

[**View Daywell source ↗**](https://github.com/asuwathkumaresh07-cyber/FocusFlow)


<a name="loadout"></a>

<p><img src="assets/aot/loadout.svg" width="1200" alt="ODM GEAR / ENGINEERING KIT"></p>

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-718866?style=for-the-badge&amp;logo=flutter&amp;logoColor=F1EAD8" alt="Flutter">
  <img src="https://img.shields.io/badge/Dart-17231C?style=for-the-badge&amp;logo=dart&amp;logoColor=BDCCAA" alt="Dart">
  <img src="https://img.shields.io/badge/Python-718866?style=for-the-badge&amp;logo=python&amp;logoColor=F1EAD8" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-17231C?style=for-the-badge&amp;logo=typescript&amp;logoColor=BDCCAA" alt="TypeScript">
  <img src="https://img.shields.io/badge/JavaScript-718866?style=for-the-badge&amp;logo=javascript&amp;logoColor=F1EAD8" alt="JavaScript">
  <img src="https://img.shields.io/badge/React-17231C?style=for-the-badge&amp;logo=react&amp;logoColor=BDCCAA" alt="React">
  <img src="https://img.shields.io/badge/FastAPI-718866?style=for-the-badge&amp;logo=fastapi&amp;logoColor=F1EAD8" alt="FastAPI">
  <img src="https://img.shields.io/badge/Supabase-17231C?style=for-the-badge&amp;logo=supabase&amp;logoColor=BDCCAA" alt="Supabase">
  <img src="https://img.shields.io/badge/SQLite-718866?style=for-the-badge&amp;logo=sqlite&amp;logoColor=F1EAD8" alt="SQLite">
</p>


<a name="training"></a>

<p><img src="assets/aot/training.svg" width="1200" alt="TRAINING REGIMENT"></p>

**Currently exploring:** CTFs, reverse engineering, web and network security, computer vision, useful AI, and AWS cloud security.

Also training in the advanced technique of reading the error message before launching a full expedition through the codebase.

> **Levi would clean the codebase. I opened another branch.**


<a name="activity"></a>

<p><img src="assets/aot/activity.svg" width="1200" alt="THE CONSISTENCY CAMPAIGN"></p>

<p align="center"><strong>One day. One more attempt. Keep moving forward.</strong></p>

<a href="https://leetcode.com/u/Whatever077/">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/leetcode-calendar.svg">
  <img src="assets/aot/leetcode-snake.svg" width="1200" alt="Whatever077's real LeetCode submission calendar: an animated snake eats the active days. Current streak and longest streak in the last 365 days appear above the grid.">
</picture>
</a>

<sub>Real public LeetCode submission activity, including repeat attempts; dates and streaks use UTC. Current streak allows today to remain incomplete. Longest streak covers the displayed 365 days. The timestamp on the card shows the last successful refresh. <a href="assets/aot/leetcode-calendar.svg">Open the still calendar ↗</a></sub>

---

<p align="center"><strong>THE NEXT WALL IS JUST ANOTHER PROBLEM.</strong><br><a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">Explore all repositories ↗</a> · <a href="https://leetcode.com/u/Whatever077/">Follow the training arc ↗</a></p>

<details>
<summary><strong>Field notes / artwork, data, and automation</strong></summary>

The AoT-inspired hero and section artwork are original SVG illustrations built by `scripts/build_aot.py`. This fan-made profile is inspired by Attack on Titan; it is not affiliated with its creators. App screenshots and recordings retain their original colours and factual explanations.

The snake is an animated image, generated from LeetCode's public submission calendar by `scripts/leetcode_snake.py`. It travels through the calendar and consumes active cells; GitHub READMEs display the animation without keyboard controls. A static version is available for reduced motion.

See [setup, sources, and rebuild instructions](scripts/AOT_THEME.md).

</details>
