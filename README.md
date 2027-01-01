<picture>
  <source media="(max-width: 600px)" srcset="assets/editorial/cover-mobile.svg">
  <img src="assets/editorial/cover.svg" width="1280" alt="Asuwath Kumaresh / Whatever07. Useful software. A little attitude. Software development, cybersecurity, and applied AI.">
</picture>

<p align="center">
  <a href="#selected-projects"><strong>PROJECTS</strong></a> &nbsp; / &nbsp;
  <a href="#toolkit"><strong>TOOLKIT</strong></a> &nbsp; / &nbsp;
  <a href="#activity"><strong>ACTIVITY</strong></a> &nbsp; / &nbsp;
  <a href="https://leetcode.com/u/Whatever077/"><strong>LEETCODE ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories"><strong>ALL REPOS ↗</strong></a>
</p>

# Hey, I'm Asuwath.

I build applications for **digital wellbeing, security investigations, explainable AI, and practical learning**. I enjoy turning complicated workflows into software people can understand and use.

My projects span Flutter apps, React interfaces, Python services, and local AI experiments. I care about clear interfaces, useful explanations, and understanding what happens beyond the happy path.

> Serious about the work. Slightly sarcastic about the process.

## Selected projects

The ideas are ambitious. The descriptions below have been asked to stay reasonable.

### 01 / Family Guard

**Digital wellbeing, built around the family.**

Connected parent and Android child applications for device controls, screen-time routines, tasks, and rewards. The child experience includes learning activities and animated companions; the parent dashboard brings activity and controls into one place.

**Inside:** app and website controls · daily limits · location and geofence views · parent-approved rewards.

`Flutter` `Dart` `Android` `SQLite` `Supabase`

[**Explore the source ↗**](https://github.com/asuwathkumaresh07-cyber/childguard-ak-) · [Watch the UI walkthrough](assets/family-guard-ui-demo.gif)

<details>
<summary>See the interface and implementation details</summary>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/family-guard-ui-mobile.png">
    <img src="assets/family-guard-ui-demo.png" width="1000" alt="Family Guard interface showing its companion, learning quest, focus timer, and screen-time charts." loading="lazy">
  </picture>
</p>

Android VPN and accessibility services support device controls. A local SQLite event queue connects to Supabase authentication, database, and realtime features.

<sub>The preview uses actual Flutter widgets with sample data. Android device services and cloud synchronization are outside the recording.</sub>

</details>

### 02 / EASATA

**A risk score should come with an explanation.**

A transaction-risk demonstration connecting suspicious-payment analysis, supporting explanations, analyst review, and customer verification. Follow a payment scenario through investigation, simulated account actions, and case management.

**Inside:** CatBoost risk scoring · SHAP explanations · analyst workflows · case history and audit trails.

`React` `TypeScript` `FastAPI` `CatBoost` `SHAP` `SQLite`

[**Try the live demo ↗**](https://easata.onrender.com/) · [Explore the source](https://github.com/asuwathkumaresh07-cyber/EASATA) · [Watch the UI walkthrough](assets/easata-ui-demo.gif)

<details>
<summary>See the interface and demo scope</summary>

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/easata-ui-mobile.png">
    <img src="assets/easata-ui-demo.png" width="1000" alt="EASATA interface showing payment scenarios, flagged results, and supporting risk explanations." loading="lazy">
  </picture>
</p>

The project explores how explanations can support an analyst's next decision. Anomaly signals are presented separately, and a flagged score supports review rather than proving fraud.

<sub>The walkthrough demonstrates the frontend simulation with synthetic payments, rules-based scores, and simulated outcomes. It does not demonstrate backend model inference or real payment processing.</sub>

</details>

### Also on the workbench

| Project | What I'm building | Explore |
| :--- | :--- | :--- |
| **RecallMind** | Notes into study plans, quizzes, flashcards, and source-linked study guides. Flutter, Dart, and SQLite; optional AI generation. | [Live app](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [Source](https://github.com/asuwathkumaresh07-cyber/recallmind) |
| **CyberSentinel** | Brand impersonation and phishing investigations, from lookalike-domain discovery to evidence reports and analyst review. Python, Streamlit, and FastAPI. | [Source](https://github.com/asuwathkumaresh07-cyber/CyberSentinel) |
| **Daywell** | Tasks, focus sessions, progress tracking, and an animated companion, with optional on-device AI. Flutter, SQLite, and llama.cpp / llamadart. | [Source](https://github.com/asuwathkumaresh07-cyber/FocusFlow) |

<sub>One small side project became five. Scope creep has excellent networking skills.</sub>

## Toolkit

| Where I work | What I use |
| :--- | :--- |
| **Mobile & web** | Flutter · Dart · React · TypeScript · JavaScript |
| **APIs & data** | Python · FastAPI · Supabase · SQLite |
| **Applied AI** | CatBoost · SHAP · computer vision experiments · on-device language models |
| **Currently exploring** | CTFs · reverse engineering · web and network security · AWS cloud security |

I choose tools around the problem. The dependency conflicts choose me.

## A few influences. One very full terminal.

<picture>
  <source media="(max-width: 600px)" srcset="assets/editorial/influences-mobile.svg">
  <img src="assets/editorial/influences.svg" width="1200" alt="Four influences: Naruto for persistence, One Piece for curiosity, Iron Man for building, and Batman for contingency plans." loading="lazy">
</picture>

| Inspiration | How it translates to development |
| :--- | :--- |
| **Naruto** | Persistence. Every difficult bug gets called a training arc. Very convenient branding. |
| **One Piece** | Curiosity. I went looking for one feature and discovered an entirely new backlog. |
| **Iron Man** | Build, test, improve. The workshop currently has fewer flying suits and more charging cables. |
| **Batman** | Contingency plans. The backup plan should probably have a backup. And a test. |

<details>
<summary><strong>Read the unofficial developer documentation</strong></summary>

```text
$ developer --status
focus       building something useful
debugging   asking yesterday's me some difficult questions
sleep       feature requested; no release date
sarcasm     enabled by default
```

**“It works on my machine.”** Excellent. Your laptop has been promoted to production.

**“It's just a small change.”** The most expensive sentence in this repository.

**“We'll document it later.”** Archaeologists appreciate the job security.

</details>

## Activity

The contribution graph can speak for itself. It has seen things.

### GitHub

<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/live/github-calendar-mobile.svg">
  <img src="assets/aot/live/github-calendar.svg" width="1000" alt="GitHub public contribution calendar, activity totals, streaks, and snapshot timestamp." loading="lazy">
</picture>

### LeetCode

<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/live/leetcode-calendar-mobile.svg">
  <img src="assets/aot/live/leetcode-calendar.svg" width="1000" alt="LeetCode submission calendar, activity totals, streaks, and snapshot timestamp for Whatever077." loading="lazy">
</picture>

[**LeetCode profile ↗**](https://leetcode.com/u/Whatever077/) · [GitHub contributions](https://github.com/asuwathkumaresh07-cyber?tab=overview) · [Play the existing activity-board demo](https://asuwath-dragon-dev-dojo.gildedbear16.chatgpt.site?provider=github#dragon)

<sub>Boards show recorded public data, with fetch times displayed on each card. Refresh runs every six hours while the configured Windows PC and user session are available. Streaks use UTC days; LeetCode totals count submissions, including repeated attempts.</sub>

---

<p align="center"><strong>Useful ideas. Thoughtful interfaces. Occasionally cooperative software.</strong><br>
<a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">Explore my repositories ↗</a> &nbsp; · &nbsp; <a href="https://leetcode.com/u/Whatever077/">Find me on LeetCode ↗</a></p>
