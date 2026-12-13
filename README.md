<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/ui-hero.png"><img src="assets/profile/ui-hero.gif" width="184" alt="Ultra Instinct Goku / hero" loading="lazy" align="right"></picture>

# Asuwath Kumaresh

Software development · Security · Applied AI

I build practical tools for digital wellbeing, security investigations and learning.

[LeetCode](https://leetcode.com/u/Whatever077/) · [Interactive activity](https://asuwath-dragon-dev-dojo.gildedbear16.chatgpt.site#dragon)

<br clear="right">

## Selected projects

**Family Guard** — Connected family digital-wellbeing and Android device controls.<br>
[Source](https://github.com/asuwathkumaresh07-cyber/childguard-ak-)

**EASATA** — Explainable transaction-risk analysis and analyst review.<br>
[Source](https://github.com/asuwathkumaresh07-cyber/EASATA) · [Live demo](https://easata.onrender.com/)

**RecallMind** — Source-linked study plans, quizzes and spaced repetition.<br>
[Source](https://github.com/asuwathkumaresh07-cyber/recallmind) · [Live demo](https://asuwathkumaresh07-cyber.github.io/recallmind/)

**CyberSentinel** — Evidence-focused phishing and brand-impersonation investigations.<br>
[Source](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)

**Daywell** — Personal planning, focus sessions and optional on-device AI.<br>
[Source](https://github.com/asuwathkumaresh07-cyber/FocusFlow)

<details>
<summary>Project details and demonstrations</summary>

<a name="family-guard"></a>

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
  <source media="(max-width: 600px)" srcset="assets/family-guard-ui-mobile.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/family-guard-ui-demo.png">
  <img src="assets/family-guard-ui-demo.png" width="1200" alt="Family Guard's real Flutter widgets: companion, learning quest, focus timer, and screen-time activity charts.">
</picture>
</a>

<p><a href="https://github.com/asuwathkumaresh07-cyber/childguard-ak-"><strong>VIEW SOURCE ↗</strong></a> &nbsp; · &nbsp; <a href="assets/family-guard-ui-demo.gif">Open full UI walkthrough ↗</a></p>
<sub>The recording uses real Flutter widgets with sample data. Android device services and cloud synchronization are outside this UI recording.</sub>

<a name="easata"></a>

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
  <source media="(max-width: 600px)" srcset="assets/easata-ui-mobile.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/easata-ui-demo.png">
  <img src="assets/easata-ui-demo.png" width="1200" alt="EASATA's frontend simulation moves through dashboard, payment scenarios, flagged results, and supporting risk explanations.">
</picture>
</a>

<p><a href="https://easata.onrender.com/"><strong>OPEN LIVE DEMO ↗</strong></a> &nbsp; · &nbsp; <a href="https://github.com/asuwathkumaresh07-cyber/EASATA">View source ↗</a></p>
<sub>The recording demonstrates the frontend simulation with synthetic payments, rules-based scores, and simulated outcomes. It does not demonstrate backend model inference or real payment processing.</sub>

<a name="recallmind"></a>

### RecallMind

**A study workflow built around the learner's own material.**

RecallMind turns imported notes into study plans, quizzes, flashcards, summaries, and additional study aids. Learners can move from source material to structured practice, inspect supporting passages, and track progress through a locally stored study library.

- **Import and organize:** paste notes or import TXT, Markdown, and text from Word documents.
- **Practice and verify:** source-linked questions and answers, quiz history, spaced-repetition cards, and study-plan completion.
- **Choose a generation mode:** source extraction works without an API key; optional OpenAI or Gemini generation uses the learner's configured provider and key.

**Built with:** Flutter · Dart · SQLite

<p align="center"><a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><img src="assets/dragonball/project-stills/recallmind.png" width="850" alt="Actual RecallMind workflow: import notes, request study materials, generate a study set, and take a quiz."></a></p>

[**Open live app ↗**](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [View source ↗](https://github.com/asuwathkumaresh07-cyber/recallmind)

<a name="cybersentinel"></a>

### CyberSentinel

**An evidence-focused workspace for brand impersonation and phishing investigations.**

CyberSentinel helps an analyst move from lookalike-domain discovery to investigation, risk assessment, and a reviewable response. It keeps supporting observations alongside findings so the reviewer can understand both the signals that were collected and the evidence that is still missing.

- **Discover:** certificate signals, historical certificate-transparency records, and generated domain variants.
- **Investigate:** DNS, HTTP, TLS, WHOIS/RDAP, page screenshots, credential-form signals, and perceptual image similarity.
- **Review and report:** severity and confidence breakdowns, analyst decisions, PDF evidence reports, and prepared registrar notices.

**Built with:** Python · Streamlit · FastAPI · SQLite

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/CyberSentinel"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.png" width="1000" alt="Illustrated CyberSentinel workflow: discover domains, investigate evidence, assess risk, and prepare a response with analyst review."></a></p>

<sub>Workflow animation is illustrative, not live monitoring telemetry.</sub>

[**Explore the investigation workflow ↗**](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)

<a name="daywell"></a>

### Daywell

**Personal planning and focus support with optional on-device AI.**

Daywell brings tasks, focus sessions, progress tracking, and an animated companion into a Flutter application. An optional downloaded language model generates short task steps locally, allowing the planning flow to run without a cloud API request after the model is installed.

- **Plan and execute:** editable tasks and subtasks, categories, search, focus timers, and short or long breaks.
- **Keep progress visible:** persistent streaks, once-only task rewards, milestone badges, and bonus-break redemptions.
- **Local assistance:** SQLite storage and on-device task suggestions, with an explicitly identified built-in fallback when the model is unavailable or its output is unusable.

**Built with:** Flutter · Dart · SQLite · llama.cpp / llamadart

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/FocusFlow"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.png" width="380" alt="Daywell's recorded dashboard with an animated procedural 3D companion and responsive controls."></a></p>

[**View Daywell source ↗**](https://github.com/asuwathkumaresh07-cyber/FocusFlow)

</details>

## About

I work with Flutter, Dart, Python, TypeScript, React, FastAPI, SQLite and Supabase.

My estimates are optimistic. My stack traces are very specific.

<img src="assets/profile/developer-id.svg" width="560" alt="Asuwath Kumaresh developer ID with a still silver-haired Goku portrait">

<p><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/ui-github.png"><img src="assets/profile/ui-github.gif" width="96" alt="Ultra Instinct Goku / github" loading="lazy"></picture> &nbsp; <picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/ui-leetcode.png"><img src="assets/profile/ui-leetcode.gif" width="96" alt="Ultra Instinct Goku / leetcode" loading="lazy"></picture> &nbsp; <picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/ui-debug.png"><img src="assets/profile/ui-debug.gif" width="96" alt="Ultra Instinct Goku / debug" loading="lazy"></picture></p>

## Coding activity

<picture>
  <source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="assets/aot/live/github-calendar-mobile.svg">
  <source media="(max-width:600px)" srcset="assets/aot/live/github-snake-mobile.svg">
  <source media="(prefers-reduced-motion:reduce)" srcset="assets/aot/live/github-calendar.svg">
  <img src="assets/aot/live/github-snake.svg" width="850" alt="GitHub coding activity, streak and growing dragon">
</picture>

<picture>
  <source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="assets/aot/live/leetcode-calendar-mobile.svg">
  <source media="(max-width:600px)" srcset="assets/aot/live/leetcode-snake-mobile.svg">
  <source media="(prefers-reduced-motion:reduce)" srcset="assets/aot/live/leetcode-calendar.svg">
  <img src="assets/aot/live/leetcode-snake.svg" width="850" alt="LeetCode coding activity, streak and growing dragon">
</picture>

[Open interactive activity and optional sound](https://asuwath-dragon-dev-dojo.gildedbear16.chatgpt.site#dragon)

<sub>Public snapshots refresh every six hours while the configured PC and user session are available. Fetch times appear on the cards. LeetCode totals count submissions, including repeated attempts.</sub>

<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/ui-training.png"><img src="assets/profile/ui-training.gif" width="144" alt="Ultra Instinct Goku / training" loading="lazy" align="right"></picture>

### Currently learning

CTFs, reverse engineering, web security, computer vision and applied AI.

Read the error. Disagree with it. Read it again.

<br clear="right">

[All repositories](https://github.com/asuwathkumaresh07-cyber?tab=repositories) · [Media credits and data notes](scripts/DRAGONBALL_THEME.md)
