"""Build the profile with animated headings and evidence-based project descriptions."""
from pathlib import Path
import html
import json
import re

ROOT=Path(__file__).resolve().parent.parent
CONFIG=json.loads((ROOT/'scripts/classic_theme.json').read_text(encoding='utf-8'))
HEADINGS={h['id']:h for h in CONFIG}

def heading(key,level=2):
    h=HEADINGS[key]
    alt=html.escape(h['title']+' — '+h['subtitle'],quote=True)
    return f'''<a name="{key}"></a>
<h{level}>
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/headings/{key}-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/headings/{key}-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/headings/{key}-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/headings/{key}.png">
  <source type="image/webp" srcset="assets/classic/headings/{key}.webp">
  <img src="assets/classic/headings/{key}.gif" width="1200" alt="{alt}">
</picture>
</h{level}>'''

def demo(name,alt,url=None):
    prefix='family-guard' if name=='family-guard' else 'easata'
    target=url or f'assets/{prefix}-ui-demo.gif'
    return f'''<a href="{target}">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/{prefix}-ui-mobile.png">
  <source media="(max-width: 600px)" srcset="assets/{prefix}-ui-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/{prefix}-ui-demo.png">
  <img src="assets/{prefix}-ui-demo.gif" width="1200" alt="{alt}">
</picture>
</a>'''

parts=['''<!-- Classic Naruto identity: orange #FF8A1F / ink #14151A / parchment #F4E2B4. Character-background GIFs with static alternatives. -->
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="assets/classic/hero-mobile.png">
  <source media="(max-width: 600px)" type="image/webp" srcset="assets/classic/hero-mobile.webp">
  <source media="(max-width: 600px)" srcset="assets/classic/hero-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/hero.png">
  <source type="image/webp" srcset="assets/classic/hero.webp">
  <img src="assets/classic/hero.gif" width="1200" alt="Whatever07 — Asuwath Kumaresh. Classic Naruto and Sasuke move across an ink-black background, with orange ninja lettering and a parchment debugging scroll. Believe it. The build failed again.">
</picture>

<p align="center"><strong>Asuwath Kumaresh · Software Development · Cybersecurity · Applied AI</strong><br><em>My ninja way is shipping useful things. My compiler has filed a restraining order.</em></p>

<p align="center">
  <a href="#main-quests"><strong>PROJECTS</strong></a> &nbsp; / &nbsp;
  <a href="https://easata.onrender.com/"><strong>LIVE EASATA ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><strong>LIVE RECALLMIND ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories"><strong>ALL REPOS ↗</strong></a>
</p>''',heading('about'),'''
I build software around **digital wellbeing, security investigations, explainable AI, and practical learning tools**. I like turning a complicated workflow into something a person can actually use.

Outside that sentence, my development process involves ambitious ideas, an unreasonable number of browser tabs, and politely asking a stack trace what its problem is.

> **Talk-no-jutsu does not work on TypeScript. Apparently it wants actual types. Unreasonable.**
''',heading('main-quests'),heading('family-guard',3),'''
**A connected platform for family digital wellbeing.**

Family Guard pairs a parent dashboard with an Android child application to help families manage device use through child-specific controls, clear activity views, and positive daily routines. The parent experience brings monitoring and configuration together; the child experience combines protection features with tasks, rewards, learning activities, and animated companions.

- **Family controls:** website and content-category filtering, app blocking, daily limits, and location/geofence views for the selected child.
- **Child engagement:** task deadlines, parent-approved time rewards, focus activities, optional shared check-ins, and selectable animated companions.
- **Application architecture:** Android VPN and accessibility services support device controls; a local SQLite event queue connects to Supabase authentication, database, and realtime features.

**Built with:** Flutter · Dart · Android · SQLite · Supabase
''',demo('family-guard',"Family Guard's real Flutter widgets: companion, learning quest, focus timer, and screen-time activity charts."),'''
<p><a href="https://github.com/asuwathkumaresh07-cyber/childguard-ak-"><strong>VIEW SOURCE ↗</strong></a> &nbsp; · &nbsp; <a href="assets/family-guard-ui-demo.gif">Open full UI walkthrough ↗</a></p>
<sub>The recording uses real Flutter widgets with sample data. Android device services and cloud synchronization are outside this UI recording.</sub>
''',heading('easata',3),'''
**From a transaction-risk signal to an explainable review and response.**

EASATA is a transaction-risk demonstration that connects suspicious-payment analysis, supporting explanations, analyst review, and customer verification in one workflow. It explores how a risk system can help a reviewer understand an alert and follow the next steps, rather than presenting an isolated score.

- **Risk and explanation:** point-in-time customer features, CatBoost scoring, verified reason templates, and SHAP-based analyst explanations; anomaly signals are presented separately.
- **Review and response:** payment scenarios, alert investigation, customer verification, simulated account actions, case management, and an audit trail.
- **Clear interpretation:** synthetic transaction data and simulated outcomes; a flagged score supports review and is not proof of fraud.

**Built with:** React · TypeScript · FastAPI · CatBoost · SHAP · SQLite
''',demo('easata',"EASATA's frontend simulation moves through dashboard, payment scenarios, flagged results, and supporting risk explanations.",'https://easata.onrender.com/'),'''
<p><a href="https://easata.onrender.com/"><strong>OPEN LIVE DEMO ↗</strong></a> &nbsp; · &nbsp; <a href="https://github.com/asuwathkumaresh07-cyber/EASATA">View source ↗</a></p>
<sub>The recording demonstrates the frontend simulation with synthetic payments, rules-based scores, and simulated outcomes. It does not demonstrate backend model inference or real payment processing.</sub>
''',heading('sidequests'),'''
The original plan was to finish one project. The original plan is no longer available for comment.
''',heading('recallmind',3),'''
**A study workflow built around the learner's own material.**

RecallMind turns imported notes into study plans, quizzes, flashcards, summaries, and additional study aids. Learners can move from source material to structured practice, inspect supporting passages, and track progress through a locally stored study library.

- **Import and organize:** paste notes or import TXT, Markdown, and text from Word documents.
- **Practice and verify:** source-linked questions and answers, quiz history, spaced-repetition cards, and study-plan completion.
- **Choose a generation mode:** source extraction works without an API key; optional OpenAI or Gemini generation uses the learner's configured provider and key.

**Built with:** Flutter · Dart · SQLite

<p align="center"><a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.gif" width="850" alt="Actual RecallMind workflow: import notes, request study materials, generate a study set, and take a quiz."></a></p>

[**Open live app ↗**](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [View source ↗](https://github.com/asuwathkumaresh07-cyber/recallmind)
''',heading('cybersentinel',3),'''
**An evidence-focused workspace for brand impersonation and phishing investigations.**

CyberSentinel helps an analyst move from lookalike-domain discovery to investigation, risk assessment, and a reviewable response. It keeps supporting observations alongside findings so the reviewer can understand both the signals that were collected and the evidence that is still missing.

- **Discover:** certificate signals, historical certificate-transparency records, and generated domain variants.
- **Investigate:** DNS, HTTP, TLS, WHOIS/RDAP, page screenshots, credential-form signals, and perceptual image similarity.
- **Review and report:** severity and confidence breakdowns, analyst decisions, PDF evidence reports, and prepared registrar notices.

**Built with:** Python · Streamlit · FastAPI · SQLite

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/CyberSentinel"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.gif" width="1000" alt="Illustrated CyberSentinel workflow: discover domains, investigate evidence, assess risk, and prepare a response with analyst review."></a></p>

<sub>Workflow animation is illustrative, not live monitoring telemetry.</sub>

[**Explore the investigation workflow ↗**](https://github.com/asuwathkumaresh07-cyber/CyberSentinel)
''',heading('daywell',3),'''
**Personal planning and focus support with optional on-device AI.**

Daywell brings tasks, focus sessions, progress tracking, and an animated companion into a Flutter application. An optional downloaded language model generates short task steps locally, allowing the planning flow to run without a cloud API request after the model is installed.

- **Plan and execute:** editable tasks and subtasks, categories, search, focus timers, and short or long breaks.
- **Keep progress visible:** persistent streaks, once-only task rewards, milestone badges, and bonus-break redemptions.
- **Local assistance:** SQLite storage and on-device task suggestions, with an explicitly identified built-in fallback when the model is unavailable or its output is unusable.

**Built with:** Flutter · Dart · SQLite · llama.cpp / llamadart

<p align="center"><a href="https://github.com/asuwathkumaresh07-cyber/FocusFlow"><img src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.gif" width="380" alt="Daywell's recorded dashboard with an animated procedural 3D companion and responsive controls."></a></p>

[**View Daywell source ↗**](https://github.com/asuwathkumaresh07-cyber/FocusFlow)
''',heading('loadout'),'''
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
''',heading('training'),'''
**Currently exploring:** CTFs, reverse engineering, web and network security, computer vision, useful AI, and AWS cloud security.

Also practicing the forbidden technique of reading the error message **before** rewriting half the application. Progress has been inconsistent.

> **99 shadow clones. 99 different theories. One missing semicolon. A leadership crisis.**
''',heading('debug'),'''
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
''',heading('activity'),'''
Because “trust me, I code” apparently isn't an accepted portfolio format.

<a href="https://github.com/asuwathkumaresh07-cyber?tab=overview">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/classic/activity.png">
  <source type="image/webp" srcset="assets/classic/activity.webp">
  <img src="assets/classic/activity.gif" width="1200" alt="Classic Naruto mission archive: a dated GitHub activity snapshot with orange contribution cells, public language shares, and a moving scan highlight.">
</picture>
</a>

<sub>The values are a dated snapshot at the timestamp shown; the scan highlight animates. Language share measures public-repository code bytes. An optional refresh workflow is prepared in <a href="automation/refresh-profile.yml">automation/refresh-profile.yml</a>.</sub>
''','''<details>
<summary><strong>Bonus demos, credits, and how all this motion works ↓</strong></summary>''',heading('previews',3),'''
- [Family Guard companion artwork](https://raw.githubusercontent.com/asuwathkumaresh07-cyber/childguard-ak-/main/artifacts/live-pets-preview.png)
- [EASATA globe animation](https://raw.githubusercontent.com/asuwathkumaresh07-cyber/EASATA/main/docs/easata-globe.gif)
- [How the actual project previews were captured](scripts/PROJECT_PREVIEWS.md)
''',heading('motion',3),'''
Every section heading and project heading uses its own looping GIF with a moving Naruto, Sasuke, or Kakashi character background. Ninja-scroll frames, rotating leaf seals, and typed shinobi status messages carry the classic Naruto theme. Project banners and explanations use factual, professional language; the personal sections contain the sarcasm.

The hero uses full-background Naruto and Sasuke footage with an animated parchment debugging scroll. Authored graphics use orange, ink-black, and parchment; anime footage and genuine app screenshots retain their source colours. Desktop and phone layouts have static alternatives for reduced-motion settings. Animation is decorative, not live project telemetry.

[Classic theme, character GIF credits, and rebuild instructions](scripts/CLASSIC_THEME.md)

</details>
''']

text='\n\n'.join(p.strip() for p in parts).replace('FF9300','FF8A1F').replace('073B2A','14151A').replace('FFF3D6','F4E2B4')+'\n'
def prefer_smaller(match):
    webp=ROOT/match.group(1)
    return match.group(0) if webp.is_file() and webp.stat().st_size<webp.with_suffix('.gif').stat().st_size else ''
text=re.sub(r'^ *<source[^>]*type="image/webp"[^>]*srcset="([^"]+)"[^>]*>\n',prefer_smaller,text,flags=re.MULTILINE)
def best_animation(match):
    gif=ROOT/match.group(1)
    webp=gif.with_suffix('.webp')
    return match.group(0).replace(match.group(1),webp.relative_to(ROOT).as_posix()) if webp.is_file() and webp.stat().st_size<gif.stat().st_size else match.group(0)
text=re.sub(r'(?:src|srcset)="(assets/classic/[^\"]+\.gif)"',best_animation,text)
(ROOT/'README.md').write_text(text,encoding='utf-8')
print(f'Built README with {len(CONFIG)} animated headings and five professional project descriptions.')
