"""Assemble the cinematic profile; retain factual project descriptions verbatim."""
from pathlib import Path
from html import escape
import re
import textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'aot'


def write(name, content):
    (OUT / name).write_text(content, encoding='utf-8', newline='\n')


def chapter(key, number, title, subtitle):
    # Typography and fine rules are code-native. Character art is generated raster artwork.
    body = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="112" viewBox="0 0 1200 112" role="img"><title>{escape(title)}</title>
    <defs><linearGradient id="fade"><stop stop-color="#a82e29"/><stop offset="1" stop-color="#18181a"/></linearGradient></defs>
    <rect width="1200" height="112" fill="#101113"/>
    <path d="M0 0H1200" stroke="#383034"/><rect x="0" y="0" width="4" height="112" fill="#bd3b32"/>
    <text x="27" y="77" fill="#402d2e" font-family="Impact,Arial Black,sans-serif" font-size="72" font-weight="900">{number}</text>
    <text x="132" y="51" fill="#eee5d4" font-family="Arial,sans-serif" font-size="32" font-weight="900" letter-spacing="1">{escape(title)}</text>
    <text x="135" y="80" fill="#c77c70" font-family="monospace" font-size="13" letter-spacing="3">{escape(subtitle)}</text>
    <rect x="132" y="110" width="1036" height="2" fill="url(#fade)"/></svg>'''
    write(f'{key}-v2.svg', body)
    lines = textwrap.wrap(title, width=32)
    mobile_text = ''.join(f'<text x="92" y="{40+i*34}" fill="#eee5d4" font-family="Arial,sans-serif" font-size="27" font-weight="900">{escape(line)}</text>' for i, line in enumerate(lines))
    mobile = f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="146" viewBox="0 0 700 146" role="img"><title>{escape(title)}</title><rect width="700" height="146" fill="#101113"/><rect width="4" height="146" fill="#bd3b32"/><text x="19" y="66" fill="#74413c" font-family="monospace" font-size="39">{number}</text>{mobile_text}<text x="93" y="126" fill="#c77c70" font-family="monospace" font-size="11">{escape(subtitle)}</text></svg>'
    write(f'{key}-mobile-v2.svg', mobile)
    return f'\n<a name="{key}"></a>\n\n<picture>\n<source media="(max-width: 600px)" srcset="assets/aot/{key}-mobile-v2.svg">\n<img src="assets/aot/{key}-v2.svg" width="1200" alt="{escape(title)}">\n</picture>\n\n'


write('status-v2.svg', '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="52" viewBox="0 0 1200 52" role="img"><title>Current threat level: one small feature.</title><rect width="1200" height="52" fill="#101113"/><circle cx="27" cy="26" r="5" fill="#c14538"><animate attributeName="opacity" values="1;.35;1" dur="2.8s" repeatCount="indefinite"/></circle><text x="47" y="32" fill="#c2b5a7" font-family="monospace" font-size="17" letter-spacing="1">CURRENT THREAT LEVEL: "ONE SMALL FEATURE."</text><text x="1148" y="32" text-anchor="end" fill="#8b5a54" font-family="monospace" font-size="12">SCOUT FILE / 077</text></svg>''')
write('status-still-v2.svg', (OUT / 'status-v2.svg').read_text(encoding='utf-8').replace('<animate attributeName="opacity" values="1;.35;1" dur="2.8s" repeatCount="indefinite"/>', ''))
write('status-mobile-v2.svg', '<svg xmlns="http://www.w3.org/2000/svg" width="700" height="62" viewBox="0 0 700 62" role="img"><title>Threat level: one small feature.</title><rect width="700" height="62" fill="#101113"/><circle cx="23" cy="31" r="5" fill="#c14538"/><text x="43" y="38" fill="#c2b5a7" font-family="monospace" font-size="21">THREAT LEVEL: "ONE SMALL FEATURE."</text></svg>')

write('outro-v2.svg', '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="180" viewBox="0 0 1200 180" role="img"><title>Humanity survived the Titans. This repository will survive my next refactor. Probably.</title><defs><linearGradient id="bg"><stop stop-color="#251819"/><stop offset="1" stop-color="#101113"/></linearGradient></defs><rect width="1200" height="180" fill="url(#bg)"/><path d="M0 1H1200" stroke="#75332f"/><text x="45" y="43" fill="#c4796b" font-family="monospace" font-size="13" letter-spacing="4">END OF EXPEDITION / FOR NOW</text><text x="42" y="93" fill="#eee5d4" font-family="Arial,sans-serif" font-size="32" font-weight="900">HUMANITY SURVIVED THE TITANS.</text><text x="45" y="132" fill="#c2b5a7" font-family="monospace" font-size="19">This repository will survive my next refactor. Probably.</text><path d="M1100 42L1152 90 1100 138M1060 42L1112 90 1060 138" fill="none" stroke="#873d35" stroke-width="5"/></svg>''')
write('outro-mobile-v2.svg', '<svg xmlns="http://www.w3.org/2000/svg" width="700" height="250" viewBox="0 0 700 250" role="img"><title>Humanity survived the Titans. This repository will survive my next refactor. Probably.</title><rect width="700" height="250" fill="#201719"/><path d="M0 1H700" stroke="#75332f"/><text x="30" y="39" fill="#c4796b" font-family="monospace" font-size="14" letter-spacing="2">END OF EXPEDITION / FOR NOW</text><text x="28" y="89" fill="#eee5d4" font-family="Arial,sans-serif" font-size="34" font-weight="900">HUMANITY SURVIVED</text><text x="28" y="128" fill="#eee5d4" font-family="Arial,sans-serif" font-size="34" font-weight="900">THE TITANS.</text><text x="30" y="179" fill="#c2b5a7" font-family="monospace" font-size="21">This repository will survive</text><text x="30" y="212" fill="#c2b5a7" font-family="monospace" font-size="21">my next refactor. Probably.</text></svg>')

original = (ROOT / 'README.original.md').read_text(encoding='utf-8')
projects = {}
for key in ['family-guard', 'easata', 'recallmind', 'cybersentinel', 'daywell']:
    block = original.split(f'<a name="{key}"></a>', 1)[1].split('<a name=', 1)[0]
    projects[key] = re.sub(r'^\s*<h3>.*?</h3>\s*', '', block, flags=re.S).strip()

readme = '''<!-- Cinematic AoT profile. Personal sections contain humour; project descriptions retain their factual scope. -->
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

'''
readme += chapter('about', '01', 'HUMANITY HAS TITANS. I HAVE TYPE ERRORS.', 'PERSONNEL FILE / ASUWATH KUMARESH')
readme += '''I build software for **digital wellbeing, security investigations, explainable AI, and practical learning**. I like taking a complicated workflow and turning it into something a person can actually use.

The Survey Corps goes beyond the walls. I go beyond the documentation. We both return with casualties.

| Field report | Current situation |
| :--- | :--- |
| **Special ability** | Turning “a quick idea” into a repository with its own problems. |
| **Combat strategy** | Read the stack trace. Disagree with it. Read it again. |
| **Relationship with Git** | Committed. Occasionally detached. |
| **Levi’s code review** | “I said clean code. Why is there a `final_final_v3`?” |

> **I don't fear the Colossal Titan. I fear a green CI pipeline with no tests.**

'''
readme += chapter('main-quests', '02', 'SELECTED PROJECTS', 'SOFTWARE DEVELOPMENT / SECURITY / APPLIED AI')
readme += '''A selection of applications and investigation tools, with source code, demonstrations, and implementation details.

| Project | Focus | Explore |
| :--- | :--- | :--- |
| **Family Guard** | Connected family digital wellbeing and device controls | [Source](https://github.com/asuwathkumaresh07-cyber/childguard-ak-) |
| **EASATA** | Explainable transaction-risk analysis and review workflows | [Live demo](https://easata.onrender.com/) · [Source](https://github.com/asuwathkumaresh07-cyber/EASATA) |
| **RecallMind** | Source-linked study planning and practice | [Live app](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [Source](https://github.com/asuwathkumaresh07-cyber/recallmind) |
| **CyberSentinel** | Brand impersonation and phishing investigations | [Source](https://github.com/asuwathkumaresh07-cyber/CyberSentinel) |
| **Daywell** | Personal planning and optional on-device AI | [Source](https://github.com/asuwathkumaresh07-cyber/FocusFlow) |

'''
for key, title in [('family-guard', 'Family Guard'), ('easata', 'EASATA')]:
    readme += f'### {title}\n\n' + projects[key] + '\n\n'
for key, title, label in [('recallmind', 'RecallMind', 'Study planning, quizzes, and spaced repetition'), ('cybersentinel', 'CyberSentinel', 'Evidence-focused phishing investigations'), ('daywell', 'Daywell', 'Personal planning with optional local AI')]:
    readme += f'<details>\n<summary><strong>{title}</strong> — {label}</summary>\n\n' + projects[key] + '\n\n</details>\n\n'
readme += chapter('loadout', '03', 'ODM GEAR, BUT THE DEPENDENCIES ARE WORSE.', 'ENGINEERING KIT / BATTERIES SOMETIMES INCLUDED')
readme += '''Levi gets two blades and a gas canister. I get nine tools, fourteen version conflicts, and a package manager that needs emotional support.

<p align="center">
'''
for i, (name, logo) in enumerate([('Flutter', 'flutter'), ('Dart', 'dart'), ('Python', 'python'), ('TypeScript', 'typescript'), ('JavaScript', 'javascript'), ('React', 'react'), ('FastAPI', 'fastapi'), ('Supabase', 'supabase'), ('SQLite', 'sqlite')]):
    color, fg = ('A8342D', 'F0E5D3') if i % 2 == 0 else ('19191D', 'D5BBA2')
    readme += f'<img src="https://img.shields.io/badge/{name}-{color}?style=for-the-badge&amp;logo={logo}&amp;logoColor={fg}" alt="{name}">\n'
readme += '''</p>

**Currently training:** CTFs, reverse engineering, web and network security, computer vision, applied AI, and AWS cloud security.

**Also training:** reading the error before rewriting the architecture. Results remain classified.

'''
readme += chapter('activity', '04', 'DEDICATE YOUR HEART. THE SNAKE IS HUNGRY.', 'LEETCODE / WHATEVER077 / DAILY SUBMISSION ACTIVITY')
readme += '''The snake eats my LeetCode activity. Finally, someone benefits from my questionable sleep schedule.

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
'''
(ROOT / 'README.md').write_text(readme, encoding='utf-8', newline='\n')
print('Built cinematic AoT profile; five project descriptions preserved.')
