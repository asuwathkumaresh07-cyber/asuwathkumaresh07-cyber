"""Build the Naruto profile with one GIF, static ID and two live activity cards."""
from pathlib import Path
import re,json
ROOT=Path(__file__).resolve().parents[1]
URL=json.loads((ROOT/'scripts/dragonball_site.json').read_text(encoding='utf-8'))['url']
s=(ROOT/'README.original.md').read_text(encoding='utf-8')
s=re.sub(r'\s*<source\b[^>]*>', '', s)
def still(m):
    tag=m.group(0)
    if 'assets/naruto-reaction-v2.gif' not in tag:
        tag=re.sub(r'\.(?:gif|webp)(?=["?])','.png',tag)
        for remote,local in [('https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.png','assets/dragonball/project-stills/recallmind.png'),('https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.png','assets/naruto/cybersentinel.png'),('https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.png','assets/naruto/daywell.png')]:tag=tag.replace(remote,local)
    return tag
s=re.sub(r'<img\b[^>]*>',still,s)
s=s.replace('Classic Naruto and Sasuke move across an ink-black background','Classic Naruto and Sasuke on an ink-black background')
s=s.replace('<img src="assets/naruto-reaction-v2.gif"','<source media="(prefers-reduced-motion: reduce)" srcset="assets/naruto-reaction-v2.png">\n  <img src="assets/naruto-reaction-v2.gif"')
s=s.replace('<a name="main-quests"></a>','<p align="center"><img src="assets/naruto/shinobi-id.svg" width="1000" alt="Asuwath Kumaresh Hidden Leaf developer ID, LeetCode Whatever077, with a still Naruto portrait"></p>\n\n<a name="main-quests"></a>',1)
start=s.index('Because ')
end=s.index('<details>',start)
activity='Because trust me, I code apparently isn\'t an accepted portfolio format.\n\n'
for provider,name in [('github','GitHub'),('leetcode','LeetCode')]:
    target=URL+'?provider='+provider+'#dragon'
    activity+=f'### {name} streak and activity\n\n<a href="{target}">\n<picture>\n  <source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="assets/aot/live/{provider}-calendar-mobile.svg">\n  <source media="(max-width:600px)" srcset="assets/aot/live/{provider}-snake-mobile.svg">\n  <source media="(prefers-reduced-motion:reduce)" srcset="assets/aot/live/{provider}-calendar.svg">\n  <img src="assets/aot/live/{provider}-snake.svg" width="1200" alt="{name} current streak, longest streak and growing activity summon. Click to guide with mouse or touch.">\n</picture>\n</a>\n\n[Guide the {name} summon]({target}) / Pause, replay, step and change speed. Hover active days for dates and counts.\n\n'
activity+='<sub>Public data refreshes every six hours while the configured Windows PC and user session are available. Fetch times appear on the boards. Streaks use UTC; LeetCode totals count submissions, including repeated attempts. Mouse and touch controls run on the linked public page.</sub>\n\n'
s=s[:start]+activity+s[end:]
start=s.index('Every section heading and project heading uses')
end=s.index('[Classic theme,',start)
s=s[:start]+'The profile contains exactly one GIF: the Naruto reaction, shown once. All heading, hero, ID and project artwork is static. The activity boards animate as SVGs; their linked page provides mouse and touch guidance. Reduced-motion alternatives are included.\n\nAuthored graphics use orange, ink-black and parchment. Project explanations remain professional; the personal sections contain the sarcasm. The ID is a fan-themed developer card.\n\n'+s[end:]
s=s.replace('(scripts/CLASSIC_THEME.md)','(scripts/NARUTO_LIVE.md)')
# Links to recordings remain on demand; only one GIF is embedded.
assert len(re.findall(r'<img\b[^>]*src="[^"]+\.gif"',s))==1
assert not re.search(r'<img\b[^>]*src="[^"]+\.webp"',s)
for p in re.findall(r'(?:src|srcset)="([^"#]+)"',s):
    if not p.startswith('http'):assert (ROOT/p).is_file(),p
(ROOT/'README.md').write_text(s,encoding='utf-8',newline='\n')
print('Naruto profile built: one GIF, two activity boards, static shinobi ID.')
