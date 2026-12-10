"""Assemble the motion edition, preserving factual project descriptions."""
from pathlib import Path
import json
import re
import runpy

ROOT=Path(__file__).resolve().parents[1]
runpy.run_path(str(ROOT/'scripts/build_aot_v2.py'),run_name='__main__')
readme=(ROOT/'README.md').read_text(encoding='utf-8')
scenes=json.loads((ROOT/'scripts/motion_scenes.json').read_text(encoding='utf-8'))
by_id={s['id']:s for s in scenes}


def motion(id,alt=None):
    alt=alt or by_id.get(id,{}).get('title',id)
    asset={'hero':'hero-transformation','scout-id':'scout-id-video'}.get(id,id)
    base='assets/aot/eren-motion/'+asset
    lazy='' if id=='hero' else ' loading="lazy" decoding="async"'
    height=400 if id=='hero' else 620 if id=='scout-id' else 220
    mobile_height=875 if id=='hero' else 870 if id=='scout-id' else 240
    return f'''<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="{base}-mobile-still.png" width="700" height="{mobile_height}">
  <source media="(max-width: 600px)" type="image/webp" srcset="{base}-mobile.webp" width="700" height="{mobile_height}">
  <source media="(max-width: 600px)" srcset="{base}-mobile.gif" width="700" height="{mobile_height}">
  <source media="(prefers-reduced-motion: reduce)" srcset="{base}-still.png">
  <source type="image/webp" srcset="{base}.webp">
  <img src="{base}.gif" width="1200" height="{height}" alt="{alt}"{lazy}>
</picture>
<sub><a href="{base}.mp4">Open motion clip / MP4 ↗</a> · <a href="{base}.gif">GIF ↗</a></sub>

'''


def heading(id):
    return f'\n<a name="{id}"></a>\n\n'+motion(id)


def replace_heading(text,old,new):
    pattern=r'<a name="'+re.escape(old)+r'"></a>\s*<picture>.*?</picture>'
    return re.sub(pattern,lambda _:heading(new).strip(),text,count=1,flags=re.S)


def card(provider):
    base='assets/aot/live/'+provider
    url='https://leetcode.com/u/Whatever077/' if provider=='leetcode' else 'https://github.com/asuwathkumaresh07-cyber'
    return f'''<a href="{url}">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="{base}-calendar-mobile.svg">
  <source media="(max-width: 600px)" srcset="{base}-snake-mobile.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="{base}-calendar.svg">
  <img src="{base}-snake.svg" width="1200" alt="Real {provider} activity, current and longest streaks, with a smooth shaded snake consuming active days.">
</picture>
</a>

'''


readme=re.sub(r'<picture>.*?</picture>',lambda _:motion('hero','Asuwath Kumaresh — One bug. Full Titan mode. Real Eren transformation and reaction clips.'),readme,count=1,flags=re.S)
readme=replace_heading(readme,'about','about')
readme=readme.replace('I build software for **digital wellbeing',motion('scout-id','Asuwath Kumaresh — animated Survey Corps developer credential featuring a real Eren reaction clip.')+'I build software for **digital wellbeing',1)
readme=replace_heading(readme,'main-quests','main-quests')
start=readme.index('### Family Guard')
end=readme.index('<a name="loadout">')
original=(ROOT/'README.original.md').read_text(encoding='utf-8')
projects=''
for id in ['family-guard','easata','recallmind','cybersentinel','daywell']:
    block=original.split(f'<a name="{id}"></a>',1)[1].split('<a name=',1)[0]
    body=re.sub(r'^\s*<h3>.*?</h3>\s*','',block,flags=re.S).strip()
    projects+=heading(id)+body+'\n\n'+f'<p><a href="assets/aot/motion/demos/{id}.mp4">Open project demonstration / MP4 ↗</a></p>\n\n'
readme=readme[:start]+projects+readme[end:]
readme=replace_heading(readme,'loadout','loadout')
readme=readme.replace('**Currently training:**',heading('training')+'**Currently training:**',1)
start=readme.index('<a name="activity">')
end=readme.index('<br>',start)
readme=readme[:start]+heading('github')+'''My commit history has gaps. I prefer to call them strategically placed plot twists.

'''+card('github')+'''<sub>Public GitHub contributions. Current streak allows today to remain incomplete; longest streak covers the displayed 365 days. The card shows its last successful fetch time.</sub>

'''+heading('leetcode')+'''The snake eats my LeetCode activity. Finally, someone benefits from my questionable sleep schedule.

'''+card('leetcode')+'''<sub>Real public LeetCode submissions, including repeat attempts. UTC dates; longest streak covers the displayed 365 days. Both cards refresh every six hours while the configured Windows PC is available; fetch times remain visible.</sub>

'''+readme[end:]
start=readme.index('<a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">\n<picture>')
end=readme.index('</a>',start)+4
readme=readme[:start]+heading('debug')+'''> **“It works on my machine.”** Excellent. We'll deploy your machine.
>
> **“It's only one small change.”** That's how humanity lost Wall Maria.
>
> **“Have you tried clearing the cache?”** I cleared my schedule. It did not help.

'''+readme[end:]
start=readme.index('<details>\n<summary>Artwork, data, and rebuild notes')
readme=readme[:start]+'''<details>
<summary>Motion sources, real data, and rebuild notes</summary>

The visual system uses **charcoal #101113, warm ivory #EEE5D4, and crimson #BA3A32**, with a 60/30/10 balance across the authored graphics. The hero combines actual Eren reaction and transformation footage with debugging captions. The ID portrait and all section/project headings also use real AoT clips, graded to the same palette. App recordings retain their original colours and factual scope notes. MP4 links accompany every heading and project demonstration. Animated WebP is preferred for image quality and file size, with GIF and reduced-motion still alternatives.

The GitHub and LeetCode cards use real public calendars. A task on the configured Windows PC refreshes them every six hours while that PC is available. These are periodic snapshots, with visible fetch timestamps; the snake motion is decorative. Current streaks use UTC days and allow today to remain incomplete. Longest streaks are bounded to the displayed 365 days.

The ID card is a fan-made Survey Corps developer credential with a moving Eren reaction clip; the footage is a character motif, not a photograph of the developer. This profile is not affiliated with Attack on Titan.

[Motion design, footage credits, and rebuild instructions](scripts/AOT_MOTION.md) · [Footage sources](scripts/eren_sources.json)

</details>
'''
readme=readme.replace('Levi’s code review','Eren’s code review')
readme=readme.replace('“I said clean code. Why is there a `final_final_v3`?”','“I asked for freedom. Why does this pull request have 87 dependencies?”')
readme=readme.replace("I don't fear the Colossal Titan. I fear a green CI pipeline with no tests.","I wanted freedom. The compiler wanted actual types.")
readme=readme.replace('Levi gets two blades and a gas canister. I get nine tools, fourteen version conflicts, and a package manager that needs emotional support.','Eren wanted freedom. I wanted a clean install. Apparently both require three seasons and property damage.')
(ROOT/'README.md').write_text(readme,encoding='utf-8',newline='\n')
print('Built motion profile: animated ID, 12 animated headings, and two real activity cards.')
