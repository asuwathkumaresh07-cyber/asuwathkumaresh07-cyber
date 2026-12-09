<!-- Cinematic AoT profile. Personal sections contain humour; project descriptions retain their factual scope. -->
<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/hero-cinematic-mobile.png">
  <img src="assets/aot/hero-cinematic.png" width="1200" alt="Asuwath Kumaresh. Levi and the Colossal Titan above the walls. I ship code. The bugs ship themselves.">
</picture>
<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/status-mobile-v2.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/status-still-v2.svg">
  <img src="assets/aot/status-v2.svg" width="1200" alt="Current threat level: one small feature.">
</picture>

<p align="center">
<a href="#main-quests"><strong>PROJECTS</strong></a> &nbsp; / &nbsp;
<a href="https://easata.onrender.com/"><strong>EASATA LIVE ↗</strong></a> &nbsp; / &nbsp;
<a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><strong>RECALLMIND LIVE ↗</strong></a> &nbsp; / &nbsp;
<a href="https://leetcode.com/u/Whatever077/"><strong>LEETCODE ↗</strong></a>
</p>


<a name="about"></a>

<picture>
<source media="(max-width: 600px)" srcset="assets/aot/about-mobile-v2.svg">
<img src="assets/aot/about-v2.svg" width="1200" alt="HUMANITY HAS TITANS. I HAVE TYPE ERRORS.">
</picture>

I build software for **digital wellbeing, security investigations, explainable AI, and practical learning**. I like taking a complicated workflow and turning it into something a person can actually use.

The Survey Corps goes beyond the walls. I go beyond the documentation. We both return with casualties.

| Field report | Current situation |
| :--- | :--- |
| **Special ability** | Turning “a quick idea” into a repository with its own problems. |
| **Combat strategy** | Read the stack trace. Disagree with it. Read it again. |
| **Relationship with Git** | Committed. Occasionally detached. |
| **Levi’s code review** | “I said clean code. Why is there a `final_final_v3`?” |

> **I don't fear the Colossal Titan. I fear a green CI pipeline with no tests.**


<a name="main-quests"></a>

<picture>
<source media="(max-width: 600px)" srcset="assets/aot/main-quests-mobile-v2.svg">
<img src="assets/aot/main-quests-v2.svg" width="1200" alt="SELECTED PROJECTS">
</picture>

A selection of applications and investigation tools, with source code, demonstrations, and implementation details.

| Project | Focus | Explore |
| :--- | :--- | :--- |
| **Family Guard** | Connected family digital wellbeing and device controls | [Source](https://github.com/asuwathkumaresh07-cyber/childguard-ak-) |
| **EASATA** | Explainable transaction-risk analysis and review workflows | [Live demo](https://easata.onrender.com/) · [Source](https://github.com/asuwathkumaresh07-cyber/EASATA) |
| **RecallMind** | Source-linked study planning and practice | [Live app](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [Source](https://github.com/asuwathkumaresh07-cyber/recallmind) |
| **CyberSentinel** | Brand impersonation and phishing investigations | [Source](https://github.com/asuwathkumaresh07-cyber/CyberSentinel) |
| **Daywell** | Personal planning and optional on-device AI | [Source](https://github.com/asuwathkumaresh07-cyber/FocusFlow) |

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

<details>
<summary><strong>RecallMind</strong> — Study planning, quizzes, and spaced repetition</summary>

**A study workflow built around the learner's own material.**

RecallMind turns imported notes into study plans, quizzes, flashcards, summaries, and additional study aids. Learners can move from source material to structured practice, inspect supporting passages, and track progress through a locally stored study library.

- **Import and organize:** paste notes or import TXT, Markdown, and text from Word documents.
- **Practice and verify:** source-linked questions and answers, quiz history, spaced-repetition cards, and study-plan completion.
- **Choose a generation mode:** source extraction works without an API key; optional OpenAI or Gemini generation uses the learner's configured provider and key.

**Built with:** Flutter · Dart · SQLite

<p align="center"><a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.gif" width="850" alt="Actual RecallMind workflow: import notes, request study materials, generate a study set, and take a quiz."></a></p>

[**Open live app ↗**](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [View source ↗](https://github.com/asuwathkumaresh07-cyber/recallmind)

</details>

<details>
<summary><strong>CyberSentinel</strong> — Evidence-focused phishing investigations</summary>

**An evidence-focused workspace for brand impersonation and phishing investigations.**

CyberSentinel helps an analyst move from lookalike-domain discovery to investigation, risk assessment, and a reviewable response. It keeps supporting observations alongside findings so the reviewer can understand both the signals that were collected and the evidence that is still missing.

- **Discover:** certificate signals, historical certificate-transparency records, and generated domain variants.
- **Investigate:** DNS, HTTP, TLS, WHOIS/RDAP, page screenshots, credential-form signals, and perceptual image similarity.
- **Review and report:** severity and confidence breakdowns, analyst decisions, PDF evidence reports, and prepared registrar notices.

**Built with:** Python · Streamlit · FastAPI · SQLite

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/CyberSentinel"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.gif" width="1000" alt="Illustrated CyberSentinel workflow: discover domains, investigate evidence, assess risk, and prepare a response with analyst review."></a></p>

<sub>Workflow animation is illustrative, not live monitoring telemetry.</sub>

[**Explore the investigation workflow ↗**](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)

</details>

<details>
<summary><strong>Daywell</strong> — Personal planning with optional local AI</summary>

**Personal planning and focus support with optional on-device AI.**

Daywell brings tasks, focus sessions, progress tracking, and an animated companion into a Flutter application. An optional downloaded language model generates short task steps locally, allowing the planning flow to run without a cloud API request after the model is installed.

- **Plan and execute:** editable tasks and subtasks, categories, search, focus timers, and short or long breaks.
- **Keep progress visible:** persistent streaks, once-only task rewards, milestone badges, and bonus-break redemptions.
- **Local assistance:** SQLite storage and on-device task suggestions, with an explicitly identified built-in fallback when the model is unavailable or its output is unusable.

**Built with:** Flutter · Dart · SQLite · llama.cpp / llamadart

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/FocusFlow"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.gif" width="380" alt="Daywell's recorded dashboard with an animated procedural 3D companion and responsive controls."></a></p>

[**View Daywell source ↗**](https://github.com/asuwathkumaresh07-cyber/FocusFlow)

</details>


<a name="loadout"></a>

<picture>
<source media="(max-width: 600px)" srcset="assets/aot/loadout-mobile-v2.svg">
<img src="assets/aot/loadout-v2.svg" width="1200" alt="ODM GEAR, BUT THE DEPENDENCIES ARE WORSE.">
</picture>

Levi gets two blades and a gas canister. I get nine tools, fourteen version conflicts, and a package manager that needs emotional support.

<p align="center">
<img src="https://img.shields.io/badge/Flutter-A8342D?style=for-the-badge&amp;logo=flutter&amp;logoColor=F0E5D3" alt="Flutter">
<img src="https://img.shields.io/badge/Dart-19191D?style=for-the-badge&amp;logo=dart&amp;logoColor=D5BBA2" alt="Dart">
<img src="https://img.shields.io/badge/Python-A8342D?style=for-the-badge&amp;logo=python&amp;logoColor=F0E5D3" alt="Python">
<img src="https://img.shields.io/badge/TypeScript-19191D?style=for-the-badge&amp;logo=typescript&amp;logoColor=D5BBA2" alt="TypeScript">
<img src="https://img.shields.io/badge/JavaScript-A8342D?style=for-the-badge&amp;logo=javascript&amp;logoColor=F0E5D3" alt="JavaScript">
<img src="https://img.shields.io/badge/React-19191D?style=for-the-badge&amp;logo=react&amp;logoColor=D5BBA2" alt="React">
<img src="https://img.shields.io/badge/FastAPI-A8342D?style=for-the-badge&amp;logo=fastapi&amp;logoColor=F0E5D3" alt="FastAPI">
<img src="https://img.shields.io/badge/Supabase-19191D?style=for-the-badge&amp;logo=supabase&amp;logoColor=D5BBA2" alt="Supabase">
<img src="https://img.shields.io/badge/SQLite-A8342D?style=for-the-badge&amp;logo=sqlite&amp;logoColor=F0E5D3" alt="SQLite">
</p>

**Currently training:** CTFs, reverse engineering, web and network security, computer vision, applied AI, and AWS cloud security.

**Also training:** reading the error before rewriting the architecture. Results remain classified.


<a name="activity"></a>

<picture>
<source media="(max-width: 600px)" srcset="assets/aot/activity-mobile-v2.svg">
<img src="assets/aot/activity-v2.svg" width="1200" alt="DEDICATE YOUR HEART. THE SNAKE IS HUNGRY.">
</picture>

The snake eats my LeetCode activity. Finally, someone benefits from my questionable sleep schedule.

<a href="https://leetcode.com/u/Whatever077/">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/aot/leetcode-calendar-mobile.svg">
  <source media="(max-width: 600px)" srcset="assets/aot/leetcode-snake-mobile.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/leetcode-calendar.svg">
  <img src="assets/aot/leetcode-snake.svg" width="1200" alt="Whatever077's LeetCode submission calendar and streaks, animated as a snake consuming active days.">
</picture>
</a>

<sub>Public LeetCode submissions, including repeat attempts. UTC dates; longest streak covers the displayed 365 days. The card shows its last successful fetch time. [Still calendar](assets/aot/leetcode-calendar.svg).</sub>

<br>

<a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">
<picture>
<source media="(max-width: 600px)" srcset="assets/aot/outro-mobile-v2.svg">
<img src="assets/aot/outro-v2.svg" width="1200" alt="Humanity survived the Titans. This repository will survive my next refactor. Probably. Explore all repositories.">
</picture>
</a>

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories"><strong>INSPECT THE REPOSITORIES ↗</strong></a> &nbsp; · &nbsp; <a href="https://leetcode.com/u/Whatever077/">Check the training arc ↗</a></p>

<details>
<summary>Artwork, data, and rebuild notes</summary>

The cinematic desktop and mobile banners were generated with imagegen for this fan-made Attack on Titan profile. This profile is not affiliated with the series. Project screenshots and recordings retain their source colours and original scope notes.

The snake uses real public LeetCode calendar data. It is an animated image; a still version is available for reduced motion. Automatic refresh remains pending activation of the prepared [workflow](automation/leetcode-snake.yml). The timestamp indicates the data's age.

[Theme, artwork prompts, and rebuild notes](scripts/AOT_V2_ART.md) · [LeetCode data and setup](scripts/AOT_THEME.md)

</details>
