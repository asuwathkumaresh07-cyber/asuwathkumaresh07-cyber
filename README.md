<!-- Saffron #FF9300 / ivory #FFF3D6 / forest #073B2A. All section headings have GIF motion and PNG alternatives. -->
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/hero-mobile-v2.png">
  <source media="(max-width: 600px)" srcset="assets/hero-mobile-v2.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-motion-v2.png">
  <img src="assets/hero-motion-v2.gif" width="1200" alt="Whatever07 — Asuwath Kumaresh. Naruto attacks with Rasengan inside a rotating chakra ring. Main character energy. Side-quest attention span. A terminal types: 99 clones. Same stack trace.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/about-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/about-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/about.png">
  <img src="assets/headings/about.gif" width="1200" alt="THE DEVELOPER. ALLEGEDLY. — Writes software. Negotiates with error messages. Loses occasionally.">
</picture>
</h2>

I build software around **digital wellbeing, security investigations, explainable AI, and practical learning tools**. I like turning a complicated workflow into something a person can actually use.

Outside that sentence, my development process involves ambitious ideas, an unreasonable number of browser tabs, and politely asking a stack trace what its problem is.

> **Talk-no-jutsu does not work on TypeScript. Apparently it wants actual types. Unreasonable.**

<a name="main-quests"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/main-quests-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/main-quests-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/main-quests.png">
  <img src="assets/headings/main-quests.gif" width="1200" alt="THE PORTFOLIO HAS ENTERED THE CHAT. — Actual projects. Actual workflows. The occasional dramatic loading screen.">
</picture>
</h2>

<a name="family-guard"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/family-guard-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/family-guard-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/family-guard.png">
  <img src="assets/headings/family-guard.gif" width="1200" alt="FAMILY GUARD — Connected family digital wellbeing and child-specific device controls.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/easata-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/easata-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/easata.png">
  <img src="assets/headings/easata.gif" width="1200" alt="EASATA — Explainable transaction-risk analysis and customer-response workflows.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/sidequests-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/sidequests-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/sidequests.png">
  <img src="assets/headings/sidequests.gif" width="1200" alt="SIDE QUESTS GOT OUT OF HAND. — I said one more project. The repository list has requested legal counsel.">
</picture>
</h2>

The original plan was to finish one project. The original plan is no longer available for comment.

<a name="recallmind"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/recallmind-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/recallmind-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/recallmind.png">
  <img src="assets/headings/recallmind.gif" width="1200" alt="RECALLMIND — Source-linked study planning, quizzes, flashcards, and spaced repetition.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/cybersentinel-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/cybersentinel-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/cybersentinel.png">
  <img src="assets/headings/cybersentinel.gif" width="1200" alt="CYBERSENTINEL — Brand-impersonation discovery, phishing investigation, and evidence reporting.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/daywell-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/daywell-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/daywell.png">
  <img src="assets/headings/daywell.gif" width="1200" alt="DAYWELL — Personal planning and focus sessions with private, on-device AI assistance.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/loadout-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/loadout-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/loadout.png">
  <img src="assets/headings/loadout.gif" width="1200" alt="FORBIDDEN JUTSU. LEGAL DEPENDENCIES. — A carefully chosen stack. And several packages I am emotionally dependent on.">
</picture>
</h2>

Every tool below has helped me build something. Some have also helped me develop a deeply personal relationship with their issue tracker.

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-FF9300?style=for-the-badge&amp;logo=flutter&amp;logoColor=073B2A" alt="Flutter">
  <img src="https://img.shields.io/badge/Dart-073B2A?style=for-the-badge&amp;logo=dart&amp;logoColor=FFF3D6" alt="Dart">
  <img src="https://img.shields.io/badge/Python-FF9300?style=for-the-badge&amp;logo=python&amp;logoColor=073B2A" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-073B2A?style=for-the-badge&amp;logo=typescript&amp;logoColor=FFF3D6" alt="TypeScript">
  <img src="https://img.shields.io/badge/JavaScript-FF9300?style=for-the-badge&amp;logo=javascript&amp;logoColor=073B2A" alt="JavaScript">
  <img src="https://img.shields.io/badge/React-073B2A?style=for-the-badge&amp;logo=react&amp;logoColor=FFF3D6" alt="React">
  <img src="https://img.shields.io/badge/FastAPI-FF9300?style=for-the-badge&amp;logo=fastapi&amp;logoColor=073B2A" alt="FastAPI">
  <img src="https://img.shields.io/badge/Supabase-073B2A?style=for-the-badge&amp;logo=supabase&amp;logoColor=FFF3D6" alt="Supabase">
  <img src="https://img.shields.io/badge/SQLite-FF9300?style=for-the-badge&amp;logo=sqlite&amp;logoColor=073B2A" alt="SQLite">
</p>

<a name="training"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/training-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/training-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/training.png">
  <img src="assets/headings/training.gif" width="1200" alt="THE TRAINING ARC NEVER ENDS. — Neither does the documentation. An unfortunate coincidence.">
</picture>
</h2>

**Currently exploring:** CTFs, reverse engineering, web and network security, computer vision, useful AI, and AWS cloud security.

Also practicing the forbidden technique of reading the error message **before** rewriting half the application. Progress has been inconsistent.

> **99 shadow clones. 99 different theories. One missing semicolon. A leadership crisis.**

<a name="debug"></a>
<h2>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/debug-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/debug-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/debug.png">
  <img src="assets/headings/debug.gif" width="1200" alt="THE COMPILER&#x27;S COMPLAINT DESK. — Open 24/7. Accepts valid syntax. Rejects my entire personality.">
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
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/activity-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/activity-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/activity.png">
  <img src="assets/headings/activity.gif" width="1200" alt="THE COMMIT HISTORY HAS RECEIPTS. — A training montage, but the camera never leaves the keyboard.">
</picture>
</h2>

Because “trust me, I code” apparently isn't an accepted portfolio format.

<a href="https://github.com/asuwathkumaresh07-cyber?tab=overview">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/activity.png">
  <img src="assets/activity.gif" width="1200" alt="GitHub contribution calendar and public-repository language shares with an animated scan highlight.">
</picture>
</a>

<sub>The values are a dated snapshot at the timestamp shown; the scan highlight animates. Language share measures public-repository code bytes. An optional refresh workflow is prepared in <a href="automation/refresh-profile.yml">automation/refresh-profile.yml</a>.</sub>

<details>
<summary><strong>Bonus demos, credits, and how all this motion works ↓</strong></summary>

<a name="previews"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/previews-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/previews-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/previews.png">
  <img src="assets/headings/previews.gif" width="1200" alt="BONUS FOOTAGE. NO FILLER ARC. — The projects move too. Finally, someone else is doing the work.">
</picture>
</h3>

- [Family Guard companion artwork](https://raw.githubusercontent.com/asuwathkumaresh07-cyber/childguard-ak-/main/artifacts/live-pets-preview.png)
- [EASATA globe animation](https://raw.githubusercontent.com/asuwathkumaresh07-cyber/EASATA/main/docs/easata-globe.gif)
- [How the actual project previews were captured](scripts/PROJECT_PREVIEWS.md)

<a name="motion"></a>
<h3>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/headings/motion-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/headings/motion-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/headings/motion.png">
  <img src="assets/headings/motion.gif" width="1200" alt="YES, THE HEADINGS ARE MOVING. — The bugs requested equal screen time. Their application was denied.">
</picture>
</h3>

Every section heading and project heading uses its own looping GIF, with a static PNG alternative for reduced-motion settings. The compact banners use rotating rings, a travelling underline, and a section-specific icon animation. Project banners and explanations use factual, professional language; the personal sections contain the sarcasm.

The Naruto hero, portrait mobile hero, and reaction GIF remain active. Authored graphics use saffron, ivory, and forest green; anime footage and genuine app screenshots retain their source colours. Animation is decorative, not live project telemetry.

[Heading animation source and rebuild instructions](scripts/HEADING_MOTION.md) · [Naruto GIF credits and hero rendering instructions](scripts/MOTION_V2.md)

</details>
