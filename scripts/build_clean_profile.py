"""Projects-first profile, with compact anime accents and preserved project notes."""
from pathlib import Path
import json,re

ROOT=Path(__file__).resolve().parents[1]
URL=json.loads((ROOT/'scripts/dragonball_site.json').read_text(encoding='utf-8'))['url']
def clip(slot,width,align=''):
    base='assets/profile/ui-'+slot
    return f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{base}.png"><img src="{base}.gif" width="{width}" alt="Ultra Instinct Goku / {slot}" loading="lazy"'+(f' align="{align}"' if align else '')+'></picture>'

projects=[
 ('family-guard','Family Guard','Connected family digital-wellbeing and Android device controls.','childguard-ak-',None),
 ('easata','EASATA','Explainable transaction-risk analysis and analyst review.','EASATA','https://easata.onrender.com/'),
 ('recallmind','RecallMind','Source-linked study plans, quizzes and spaced repetition.','recallmind','https://asuwathkumaresh07-cyber.github.io/recallmind/'),
 ('cybersentinel','CyberSentinel','Evidence-focused phishing and brand-impersonation investigations.','CyberSentinel',None),
 ('daywell','Daywell','Personal planning, focus sessions and optional on-device AI.','FocusFlow',None),
]
readme=clip('hero',184,'right')+f'''

# Asuwath Kumaresh

Software development · Security · Applied AI

I build practical tools for digital wellbeing, security investigations and learning.

[LeetCode](https://leetcode.com/u/Whatever077/) · [Interactive activity]({URL}#dragon)

<br clear="right">

## Selected projects

'''
for id,name,description,repo,demo in projects:
    links=f'[Source](https://github.com/asuwathkumaresh07-cyber/{repo})'
    if demo:links+=f' · [Live demo]({demo})'
    readme+=f'**{name}** — {description}<br>\n{links}\n\n'

readme+='<details>\n<summary>Project details and demonstrations</summary>\n\n'
original=(ROOT/'README.original.md').read_text(encoding='utf-8')
for id,name,_,_,_ in projects:
    body=original.split(f'<a name="{id}"></a>',1)[1].split('<a name=',1)[0]
    body=re.sub(r'^\s*<h3>.*?</h3>\s*','',body,flags=re.S).strip()
    body=re.sub(r'(src|srcset)="([^"]+)\.gif"',r'\1="\2.png"',body)
    body=body.replace('src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.png"','src="assets/dragonball/project-stills/recallmind.png"')
    readme+=f'<a name="{id}"></a>\n\n### {name}\n\n'+body+'\n\n'
readme+='</details>\n\n## About\n\n'
readme+='I work with Flutter, Dart, Python, TypeScript, React, FastAPI, SQLite and Supabase.\n\n'
readme+='My estimates are optimistic. My stack traces are very specific.\n\n'
readme+='<img src="assets/profile/developer-id.svg" width="560" alt="Asuwath Kumaresh developer ID with a still silver-haired Goku portrait">\n\n'
readme+='<p>'+ ' &nbsp; '.join(clip(slot,96) for slot in ['github','leetcode','debug'])+'</p>\n\n'
readme+='## Coding activity\n\n'
for provider in ['github','leetcode']:
    name='GitHub' if provider=='github' else 'LeetCode'
    base='assets/aot/live/'+provider
    readme+=f'''<picture>
  <source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="{base}-calendar-mobile.svg">
  <source media="(max-width:600px)" srcset="{base}-snake-mobile.svg">
  <source media="(prefers-reduced-motion:reduce)" srcset="{base}-calendar.svg">
  <img src="{base}-snake.svg" width="850" alt="{name} coding activity, streak and growing dragon">
</picture>

'''
readme+=f'[Open interactive activity and optional sound]({URL}#dragon)\n\n'
readme+='<sub>Public snapshots refresh every six hours while the configured PC and user session are available. Fetch times appear on the cards. LeetCode totals count submissions, including repeated attempts.</sub>\n\n'
readme+=clip('training',144,'right')+'\n\n### Currently learning\n\nCTFs, reverse engineering, web security, computer vision and applied AI.\n\nRead the error. Disagree with it. Read it again.\n\n<br clear="right">\n\n'
readme+='[All repositories](https://github.com/asuwathkumaresh07-cyber?tab=repositories) · [Media credits and data notes](scripts/DRAGONBALL_THEME.md)\n'
(ROOT/'README.md').write_text(readme,encoding='utf-8',newline='\n')
print('Built clean projects-first profile.')
