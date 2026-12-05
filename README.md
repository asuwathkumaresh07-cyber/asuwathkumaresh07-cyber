<!-- Classic Naruto identity: orange #FF8A1F / ink #14151A / parchment #F4E2B4. Character-background GIFs with static alternatives. -->
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/hero-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/hero-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/hero-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/hero.png">
  <source type="image/webp" srcset="assets/classic/hero.webp">
  <img src="assets/classic/hero.webp" width="1200" alt="Whatever07 — Asuwath Kumaresh. Classic Naruto and Sasuke move across an ink-black background, with orange ninja lettering and a parchment debugging scroll. Believe it. The build failed again.">
</picture>

<p align="center"><strong>Asuwath Kumaresh · Software Development · Cybersecurity · Applied AI</strong><br><em>My ninja way is shipping useful things. My compiler has filed a restraining order.</em></p>

<p align="center">
  <a href="#main-quests"><strong>PROJECTS</strong></a> &nbsp; / &nbsp;
  <a href="https://easata.onrender.com/"><strong>LIVE EASATA ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><strong>LIVE RECALLMIND ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories"><strong>ALL REPOS ↗</strong></a>
</p>

<a name="about"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/about-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/about-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/about.png">
  <img src="assets/classic/headings/about.gif" width="1200" alt="HIDDEN LEAF DEVELOPER FILE — Rank: Genin. Confidence: Hokage. Build status: do not ask.">
</picture>
</h2>

I build software around **digital wellbeing, security investigations, explainable AI, and practical learning tools**. I like turning a complicated workflow into something a person can actually use.

Outside that sentence, my development process involves ambitious ideas, an unreasonable number of browser tabs, and politely asking a stack trace what its problem is.

> **Talk-no-jutsu does not work on TypeScript. Apparently it wants actual types. Unreasonable.**

<a name="main-quests"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/main-quests-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/main-quests-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/main-quests-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/main-quests.png">
  <source type="image/webp" srcset="assets/classic/headings/main-quests.webp">
  <img src="assets/classic/headings/main-quests.webp" width="1200" alt="MISSION SCROLLS: ACTUAL PROJECTS — Less filler than the anime. Slightly more npm install.">
</picture>
</h2>

<a name="family-guard"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/family-guard-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/family-guard-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/family-guard.png">
  <img src="assets/classic/headings/family-guard.gif" width="1200" alt="FAMILY GUARD — Connected family digital wellbeing and child-specific device controls.">
</picture>
</h3>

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

<a name="easata"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/easata-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/easata-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/easata-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/easata.png">
  <source type="image/webp" srcset="assets/classic/headings/easata.webp">
  <img src="assets/classic/headings/easata.webp" width="1200" alt="EASATA — Explainable transaction-risk analysis and customer-response workflows.">
</picture>
</h3>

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
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/sidequests-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/sidequests-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/sidequests-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/sidequests.png">
  <source type="image/webp" srcset="assets/classic/headings/sidequests.webp">
  <img src="assets/classic/headings/sidequests.webp" width="1200" alt="SIDE QUESTS. THE FILLER ARC. — One weekend project became a whole season. Nobody approved the budget.">
</picture>
</h2>

The original plan was to finish one project. The original plan is no longer available for comment.

<a name="recallmind"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/recallmind-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/recallmind-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/recallmind.png">
  <img src="assets/classic/headings/recallmind.gif" width="1200" alt="RECALLMIND — Source-linked study planning, quizzes, flashcards, and spaced repetition.">
</picture>
</h3>

**A study workflow built around the learner's own material.**

RecallMind turns imported notes into study plans, quizzes, flashcards, summaries, and additional study aids. Learners can move from source material to structured practice, inspect supporting passages, and track progress through a locally stored study library.

- **Import and organize:** paste notes or import TXT, Markdown, and text from Word documents.
- **Practice and verify:** source-linked questions and answers, quiz history, spaced-repetition cards, and study-plan completion.
- **Choose a generation mode:** source extraction works without an API key; optional OpenAI or Gemini generation uses the learner's configured provider and key.

**Built with:** Flutter · Dart · SQLite

<p align="center"><a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.gif" width="850" alt="Actual RecallMind workflow: import notes, request study materials, generate a study set, and take a quiz."></a></p>

[**Open live app ↗**](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [View source ↗](https://github.com/asuwathkumaresh07-cyber/recallmind)

<a name="cybersentinel"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/cybersentinel-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/cybersentinel-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/cybersentinel-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/cybersentinel.png">
  <source type="image/webp" srcset="assets/classic/headings/cybersentinel.webp">
  <img src="assets/classic/headings/cybersentinel.webp" width="1200" alt="CYBERSENTINEL — Brand-impersonation discovery, phishing investigation, and evidence reporting.">
</picture>
</h3>

**An evidence-focused workspace for brand impersonation and phishing investigations.**

CyberSentinel helps an analyst move from lookalike-domain discovery to investigation, risk assessment, and a reviewable response. It keeps supporting observations alongside findings so the reviewer can understand both the signals that were collected and the evidence that is still missing.

- **Discover:** certificate signals, historical certificate-transparency records, and generated domain variants.
- **Investigate:** DNS, HTTP, TLS, WHOIS/RDAP, page screenshots, credential-form signals, and perceptual image similarity.
- **Review and report:** severity and confidence breakdowns, analyst decisions, PDF evidence reports, and prepared registrar notices.

**Built with:** Python · Streamlit · FastAPI · SQLite

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/CyberSentinel"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.gif" width="1000" alt="Illustrated CyberSentinel workflow: discover domains, investigate evidence, assess risk, and prepare a response with analyst review."></a></p>

<sub>Workflow animation is illustrative, not live monitoring telemetry.</sub>

[**Explore the investigation workflow ↗**](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)

<a name="daywell"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/daywell-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/daywell-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/daywell.png">
  <img src="assets/classic/headings/daywell.gif" width="1200" alt="DAYWELL — Personal planning and focus sessions with private, on-device AI assistance.">
</picture>
</h3>

**Personal planning and focus support with optional on-device AI.**

Daywell brings tasks, focus sessions, progress tracking, and an animated companion into a Flutter application. An optional downloaded language model generates short task steps locally, allowing the planning flow to run without a cloud API request after the model is installed.

- **Plan and execute:** editable tasks and subtasks, categories, search, focus timers, and short or long breaks.
- **Keep progress visible:** persistent streaks, once-only task rewards, milestone badges, and bonus-break redemptions.
- **Local assistance:** SQLite storage and on-device task suggestions, with an explicitly identified built-in fallback when the model is unavailable or its output is unusable.

**Built with:** Flutter · Dart · SQLite · llama.cpp / llamadart

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/FocusFlow"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.gif" width="380" alt="Daywell's recorded dashboard with an animated procedural 3D companion and responsive controls."></a></p>

[**View Daywell source ↗**](https://github.com/asuwathkumaresh07-cyber/FocusFlow)

<a name="loadout"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/loadout-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/loadout-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/loadout.png">
  <img src="assets/classic/headings/loadout.gif" width="1200" alt="THE FORBIDDEN JUTSU LOADOUT — Ninjutsu. Genjutsu. npm install. One of these is still terrifying.">
</picture>
</h2>

Every tool below has helped me build something. Some have also helped me develop a deeply personal relationship with their issue tracker.

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-FF8A1F?style=for-the-badge&amp;logo=flutter&amp;logoColor=14151A" alt="Flutter">
  <img src="https://img.shields.io/badge/Dart-14151A?style=for-the-badge&amp;logo=dart&amp;logoColor=F4E2B4" alt="Dart">
  <img src="https://img.shields.io/badge/Python-FF8A1F?style=for-the-badge&amp;logo=python&amp;logoColor=14151A" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-14151A?style=for-the-badge&amp;logo=typescript&amp;logoColor=F4E2B4" alt="TypeScript">
  <img src="https://img.shields.io/badge/JavaScript-FF8A1F?style=for-the-badge&amp;logo=javascript&amp;logoColor=14151A" alt="JavaScript">
  <img src="https://img.shields.io/badge/React-14151A?style=for-the-badge&amp;logo=react&amp;logoColor=F4E2B4" alt="React">
  <img src="https://img.shields.io/badge/FastAPI-FF8A1F?style=for-the-badge&amp;logo=fastapi&amp;logoColor=14151A" alt="FastAPI">
  <img src="https://img.shields.io/badge/Supabase-14151A?style=for-the-badge&amp;logo=supabase&amp;logoColor=F4E2B4" alt="Supabase">
  <img src="https://img.shields.io/badge/SQLite-FF8A1F?style=for-the-badge&amp;logo=sqlite&amp;logoColor=14151A" alt="SQLite">
</p>

<a name="training"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/training-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/training-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/training-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/training.png">
  <source type="image/webp" srcset="assets/classic/headings/training.webp">
  <img src="assets/classic/headings/training.webp" width="1200" alt="TRAINING ARC: READ THE SCROLL. — Kakashi said read the docs. I chose character development instead.">
</picture>
</h2>

**Currently exploring:** CTFs, reverse engineering, web and network security, computer vision, useful AI, and AWS cloud security.

Also practicing the forbidden technique of reading the error message **before** rewriting half the application. Progress has been inconsistent.

> **99 shadow clones. 99 different theories. One missing semicolon. A leadership crisis.**

<a name="debug"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/debug-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/debug-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/debug.png">
  <img src="assets/classic/headings/debug.gif" width="1200" alt="TALK-NO-JUTSU VS THE COMPILER — I gave a heartfelt speech. It returned 47 type errors.">
</picture>
</h2>

<table>
<tr>
<td width="72%" valign="middle">
<p><strong>“It works on my machine.”</strong><br>Great. We'll deploy your machine.</p>
<p><strong>“Just one small feature.”</strong><br>That's how the last three repositories happened.</p>
<p><strong>“Have you tried clearing the cache?”</strong><br>I have tried clearing my schedule. Same problem.</p>
<p><a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories"><strong>INSPECT THE DAMAGE. I MEAN, THE REPOS. ↗</strong></a></p>
</td>
<td width="28%" align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/naruto-reaction-v2.png">
  <img src="assets/naruto-reaction-v2.gif" width="230" alt="Naruto grins smugly — the expression of a developer who has not opened the CI results yet.">
</picture>
</td>
</tr>
</table>

<a name="activity"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/activity-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/activity-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/activity-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/activity.png">
  <source type="image/webp" srcset="assets/classic/headings/activity.webp">
  <img src="assets/classic/headings/activity.webp" width="1200" alt="THE VILLAGE DEMANDS RECEIPTS — My contribution graph has more continuity than my sleep schedule.">
</picture>
</h2>

Because “trust me, I code” apparently isn't an accepted portfolio format.

<a href="https://github.com/asuwathkumaresh07-cyber?tab=overview">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/activity.png">
  <img src="assets/classic/activity.gif" width="1200" alt="Classic Naruto mission archive: a dated GitHub activity snapshot with orange contribution cells, public language shares, and a moving scan highlight.">
</picture>
</a>

<sub>The values are a dated snapshot at the timestamp shown; the scan highlight animates. Language share measures public-repository code bytes. An optional refresh workflow is prepared in <a href="automation/refresh-profile.yml">automation/refresh-profile.yml</a>.</sub>

<details>
<summary><strong>Bonus demos, credits, and how all this motion works ↓</strong></summary>

<a name="previews"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/previews-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/previews-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/previews-mobile.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/previews.png">
  <source type="image/webp" srcset="assets/classic/headings/previews.webp">
  <img src="assets/classic/headings/previews.webp" width="1200" alt="BONUS EPISODES. SKIP NOTHING. — The demo is moving. So is the deadline. Fascinating.">
</picture>
</h3>

- [Family Guard companion artwork](https://raw.githubusercontent.com/asuwathkumaresh07-cyber/childguard-ak-/main/artifacts/live-pets-preview.png)
- [EASATA globe animation](https://raw.githubusercontent.com/asuwathkumaresh07-cyber/EASATA/main/docs/easata-globe.gif)
- [How the actual project previews were captured](scripts/PROJECT_PREVIEWS.md)

<a name="motion"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/motion-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/motion-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/motion.png">
  <img src="assets/classic/headings/motion.gif" width="1200" alt="ANIMATION-NO-JUTSU: ACTIVE. — The background has more energy than me before a code review.">
</picture>
</h3>

Every section heading and project heading uses its own looping GIF with a moving Naruto, Sasuke, or Kakashi character background. Ninja-scroll frames, rotating leaf seals, and typed shinobi status messages carry the classic Naruto theme. Project banners and explanations use factual, professional language; the personal sections contain the sarcasm.

The hero uses full-background Naruto and Sasuke footage with an animated parchment debugging scroll. Authored graphics use orange, ink-black, and parchment; anime footage and genuine app screenshots retain their source colours. Desktop and phone layouts have static alternatives for reduced-motion settings. Animation is decorative, not live project telemetry.

[Classic theme, character GIF credits, and rebuild instructions](scripts/CLASSIC_THEME.md)

</details>
