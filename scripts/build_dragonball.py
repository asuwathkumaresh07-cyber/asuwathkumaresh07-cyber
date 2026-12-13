"""Build the Dragon Ball profile with professional project descriptions intact."""
from pathlib import Path
import json,re

ROOT=Path(__file__).resolve().parents[1]
site=json.loads((ROOT/'scripts/dragonball_site.json').read_text(encoding='utf-8'))
URL=site['url']
if not URL.startswith('https://'):raise ValueError('A published HTTPS companion URL is required')
scenes={s['id']:s for s in json.loads((ROOT/'scripts/db_scenes.json').read_text(encoding='utf-8'))}

def motion(id,alt=None):
    base='assets/dragonball/motion/'+id
    h,mh=(480,820) if id=='hero' else (560,830) if id=='developer-card' else (210,240)
    width=1400 if id=='hero' else 1200
    alt=alt or scenes.get(id,{}).get('title',id)
    lazy='' if id=='hero' else ' loading="lazy" decoding="async"'
    if id not in {'hero','github','leetcode','training','debug'}:
        return f'''<picture>
  <source media="(max-width: 600px)" srcset="{base}-mobile-still.png?v=ultra6" width="700" height="{mh}">
  <img src="{base}-still.png?v=ultra6" width="{width}" height="{h}" alt="{alt}"{lazy}>
</picture>

'''
    return f'''<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="{base}-mobile-still.png?v=ultra6" width="700" height="{mh}">
  <source media="(max-width: 600px)" type="image/webp" srcset="{base}-mobile.webp?v=ultra6" width="700" height="{mh}">
  <source media="(max-width: 600px)" srcset="{base}-mobile.gif?v=ultra6" width="700" height="{mh}">
  <source media="(prefers-reduced-motion: reduce)" srcset="{base}-still.png?v=ultra6">
  <source type="image/webp" srcset="{base}.webp?v=ultra6">
  <img src="{base}.gif?v=ultra6" width="{width}" height="{h}" alt="{alt}"{lazy}>
</picture>
<sub><a href="{base}.mp4">Watch motion clip</a> · <a href="{base}.gif?v=ultra6">Open GIF</a></sub>

'''

def heading(id):return f'\n<a name="{id}"></a>\n\n'+motion(id)

def dragon(provider):
    base='assets/aot/live/'+provider
    return f'''<a href="{URL}#dragon" title="Open the mouse-interactive dragon dojo">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="{base}-calendar-mobile.svg?v=focus4">
  <source media="(max-width: 600px)" srcset="{base}-snake-mobile.svg?v=focus4">
  <source media="(prefers-reduced-motion: reduce)" srcset="{base}-calendar.svg?v=focus4">
  <img src="{base}-snake.svg?v=focus4" width="1200" alt="Real {provider} activity and streaks. A horned dragon follows active days, eats them, and grows; empty dates are only transit.">
</picture>
</a>

'''

readme=motion('hero','Asuwath Kumaresh — Dragon Ball developer dojo. Over 9000. Mostly warnings. Ultra Instinct Omen Goku with a bright blue-white aura.')
readme+=f'''<p align="center"><a href="{URL}#dragon"><strong>SUMMON &amp; GUIDE THE DRAGON</strong></a> &nbsp; / &nbsp; <a href="#main-quests"><strong>PROJECTS</strong></a> &nbsp; / &nbsp; <a href="https://leetcode.com/u/Whatever077/"><strong>LEETCODE</strong></a></p>

<p align="center"><strong>Mouse guidance. Growing dragon. Real coding activity.</strong><br><a href="{URL}">Enter the interactive Dev Dojo</a> — move the pointer near an active orb, guide the dragon, switch the cast, or replay the training arc.</p>

'''
readme+=heading('github')+'''My commit history has gaps. I prefer to call them strategically placed training montages.

'''+dragon('github')+'''<sub>Public GitHub activity. Current streak allows today to remain incomplete; longest streak covers the displayed 365 days.</sub>

'''+heading('leetcode')+'''The dragon only eats active days. Finally, a creature with better boundaries than my project scope.

'''+dragon('leetcode')+f'''<p align="center"><a href="{URL}#dragon"><strong>PLAY WITH THE DRAGON — MOUSE &amp; TOUCH CONTROLS</strong></a></p>

<sub>Food is real active-day data. The dragon grows after every meal, takes short safe routes to food, and avoids its body. Empty cells are roads, not food. LeetCode counts are submissions, including repeat attempts. Fetch timestamps are shown on the cards.</sub>

'''

readme+=heading('about')
readme+=motion('developer-card','Asuwath Kumaresh / Whatever077 — fan-made Capsule Corp developer licence. Static Ultra Instinct Goku portrait, debugging division. Approved by absolutely nobody.')
readme+='''I build software for **digital wellbeing, security investigations, explainable AI, and practical learning**. I like making complicated workflows usable.

Goku trains in a gravity chamber. I train in a repository with no README. Similar risk profile.

| The code-review committee | Their contribution |
| :--- | :--- |
| **Goku** | Attempts another power-up instead of reading the error. |
| **Vegeta** | Calls it low-class code. Refuses to approve the pull request. |
| **Piccolo** | Leaves 37 comments. Every single one is correct. Annoying. |
| **Krillin** | The build failed. Somehow it is my fault. |

> **I don't need seven Dragon Balls. I need one reproducible stack trace.**

'''
readme+=heading('main-quests')+'''Applications and investigation tools, with source code, demonstrations, and implementation details.

| Project | Focus | Explore |
| :--- | :--- | :--- |
| **Family Guard** | Connected family digital wellbeing and device controls | [Source](https://github.com/asuwathkumaresh07-cyber/childguard-ak-) |
| **EASATA** | Explainable transaction-risk analysis and review workflows | [Live demo](https://easata.onrender.com/) · [Source](https://github.com/asuwathkumaresh07-cyber/EASATA) |
| **RecallMind** | Source-linked study planning and practice | [Live app](https://asuwathkumaresh07-cyber.github.io/recallmind/) · [Source](https://github.com/asuwathkumaresh07-cyber/recallmind) |
| **CyberSentinel** | Brand impersonation and phishing investigations | [Source](https://github.com/asuwathkumaresh07-cyber/CyberSentinel) |
| **Daywell** | Personal planning with optional on-device AI | [Source](https://github.com/asuwathkumaresh07-cyber/FocusFlow) |

'''
original=(ROOT/'README.original.md').read_text(encoding='utf-8')
for id in ['family-guard','easata','recallmind','cybersentinel','daywell']:
    body=original.split(f'<a name="{id}"></a>',1)[1].split('<a name=',1)[0]
    body=re.sub(r'^\s*<h3>.*?</h3>\s*','',body,flags=re.S).strip()
    # Keep project recordings on demand; selected anime sections have distinct GIFs.
    body=re.sub(r'(src|srcset)="([^"]+)\.gif"',r'\1="\2.png"',body)
    body=body.replace('src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.png"','src="assets/dragonball/project-stills/recallmind.png"')
    readme+=heading(id)+'<details>\n<summary><strong>Overview, implementation details, and demonstration</strong></summary>\n\n'+body+'\n\n'+f'[Open project demonstration video](assets/aot/motion/demos/{id}.mp4)\n\n</details>\n\n'
readme+=heading('loadout')+'''The stack is carefully chosen. The version conflicts are apparently a surprise bonus.

<p align="center">
'''
for i,(name,logo) in enumerate([('Flutter','flutter'),('Dart','dart'),('Python','python'),('TypeScript','typescript'),('JavaScript','javascript'),('React','react'),('FastAPI','fastapi'),('Supabase','supabase'),('SQLite','sqlite')]):
    color,fg=[('3983FF','FFFFFF'),('39D99A','0B1428'),('FFAB3B','0B1428')][i%3]
    readme+=f'<img src="https://img.shields.io/badge/{name}-{color}?style=for-the-badge&amp;logo={logo}&amp;logoColor={fg}" alt="{name}">\n'
readme+='</p>\n\n'+heading('training')+'''**Currently exploring:** CTFs, reverse engineering, web and network security, computer vision, applied AI, and AWS cloud security.

**Current arc:** learning. **Filler arc:** configuring the tooling I installed to help me learn.

'''
readme+=heading('debug')+'''> **“It works on my machine.”** Perfect. Your machine is now production.
>
> **“Just one tiny feature.”** And that's how the repository got a second season.
>
> **“We can fix it after deployment.”** A bold strategy. Vegeta would approve. Piccolo would not.

'''+f'''<p align="center"><a href="{URL}"><strong>VISIT THE DEV DOJO</strong></a> &nbsp; · &nbsp; <a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">Explore all repositories</a></p>

<details>
<summary>Footage, dragon behaviour, and public data</summary>

Distinct Ultra Instinct Goku GIFs play in the hero, activity and personal sections. The ID card uses a still Goku portrait. Live activity remains near the top, and project descriptions stay professional with recordings available on click. Bangers display lettering and Space Grotesk labels carry a navy foundation with electric-blue, emerald, and orange accents; footage retains its original full colour. Project descriptions and demonstration scope notes remain factual and professional.

GitHub READMEs display the animated preview. The linked public Dev Dojo provides mouse/touch controls, pause, replay, stepping, speed controls, and an optional sound button. Sound is off until clicked; it adds synthesized energy ambience and feeding chimes. GitHub READMEs cannot run an audio button.

The dragon seeks the nearest safe reachable active day using breadth-first search. It checks that its tail stays reachable, avoids its body, eats each active day once, and grows by 0.22 tiles per day consumed. The dragon starts beside its first active day, eats immediately, and follows a travelling wave down its shaded emerald body. The completed dragon holds its final pose before replaying. Detailed dragon artwork supplies the scaled head, antlers, and four compact clawed limbs. It can cross empty dates to reach food; it does not sweep the whole board. Playing never changes recorded activity.

The configured Windows PC refreshes the public GitHub and LeetCode data every six hours while its user session is available. The companion page reads those public snapshots and has a dated fallback for network failures. Current streaks use UTC days; longest streaks cover the displayed 365 days. Automatic refresh commits use a separate bot identity.

[Theme, footage credits, and rebuild instructions](scripts/DRAGONBALL_THEME.md)

Fan-made Dragon Ball theme. No affiliation or endorsement.

</details>
'''
(ROOT/'README.md').write_text(readme,encoding='utf-8',newline='\n')
print('Built multi-character Dragon Ball profile with linked interactive dojo.')
