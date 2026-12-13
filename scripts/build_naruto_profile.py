"""Build the Naruto profile with distinct GIFs, a static ID and live activity cards."""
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
s=s[:start]+'Five different GIFs add motion throughout the profile, with each clip used once. The cover and ID remain static. The activity boards animate as SVGs; their linked page provides mouse and touch guidance. Reduced-motion alternatives are included.\n\nAuthored graphics use orange, ink-black and parchment. Project explanations remain professional; the personal sections contain the sarcasm. The ID is a fan-themed developer card.\n\n'+s[end:]
s=s.replace('(scripts/CLASSIC_THEME.md)','(scripts/NARUTO_LIVE.md)')
# Replace first-frame screenshots with completed vector artwork and real phone layouts.
def polished_picture(name,alt,width=1400):
    base='assets/naruto/polished/'+name
    return f'<picture>\n  <source media="(max-width:600px)" srcset="{base}-mobile.svg">\n  <img src="{base}.svg" width="{width}" alt="{alt}">\n</picture>'
s=re.sub(r'<picture>.*?</picture>',lambda m:polished_picture('hero','Asuwath Kumaresh: software, security and applied AI. Static Naruto, Sasuke and Kakashi fan artwork.'),s,count=1,flags=re.S)
def polished_heading(m):
    block=m.group(0)
    found=re.search(r'assets/classic/headings/([a-z-]+)\.png',block)
    if not found:return block
    alt=re.search(r'alt="([^"]+)"',block).group(1)
    return polished_picture('heading-'+found.group(1),alt)
s=re.sub(r'<picture>.*?</picture>',polished_heading,s,flags=re.S)
s=re.sub(r'<p align="center"><img src="assets/naruto/shinobi-id.svg".*?</p>', '<p align="center"><a href="assets/naruto/polished/shinobi-id.svg">'+polished_picture('shinobi-id','Asuwath Kumaresh: Hidden Leaf developer ID, LeetCode Whatever077, static Naruto fan portrait.',1200)+'</a></p>',s,flags=re.S)
projects=[('family-guard','childguard-ak-',None),('easata','EASATA','https://easata.onrender.com/'),('recallmind','recallmind','https://asuwathkumaresh07-cyber.github.io/recallmind/'),('cybersentinel','CyberSentinel',None),('daywell','FocusFlow',None)]
for name,repo,demo in projects:
    marker=f'<a name="{name}"></a>'
    before,tail=s.split(marker,1)
    block,after=tail.split('<a name=',1)
    first_bullet=block.index('\n- **')
    intro,details=block[:first_bullet].rstrip(),block[first_bullet:].strip()
    links=f'[View source](https://github.com/asuwathkumaresh07-cyber/{repo})'
    if demo:links+=f' / [Open live demo]({demo})'
    revised=intro+'\n\n'+links+'\n\n<details>\n<summary>Features, technology and project preview</summary>\n\n'+details+'\n\n</details>\n\n'
    s=before+marker+revised+'<a name='+after
s=s.replace('Because trust me, I code apparently', 'Because "trust me, I code" apparently')
def live_gif(name,alt,width,caption):
    base='assets/naruto/live/'+name
    data=json.loads((ROOT/(base+'.json')).read_text(encoding='utf-8'))
    native_width,native_height=data['delivered_dimensions']
    height=round(width*native_height/native_width)
    return f'<p align="center"><picture><source media="(prefers-reduced-motion:reduce)" srcset="{base}.png"><img src="{base}.gif" width="{width}" height="{height}" alt="{alt}" loading="lazy"></picture><br><sub>{caption}</sub></p>\n\n'
def after_heading(key,content):
    global s
    start=s.index(f'<a name="{key}"></a>')
    end=s.index('</h2>',start)+len('</h2>')
    s=s[:end]+'\n\n'+content+s[end:]
after_heading('about',live_gif('shikamaru-reaction','Shikamaru scratching his head with a confused sweat-drop reaction',130,'Me, reviewing code I wrote yesterday.'))
after_heading('loadout',live_gif('sasuke-chidori','Sasuke activating Chidori',270,'Dependency installation: forbidden technique unlocked.'))
after_heading('training',live_gif('kakashi-reading','Kakashi reading his book',300,'Training arc: actually reading the documentation.'))
after_heading('activity',live_gif('naruto-rasengan','Naruto forming a spinning Rasengan',300,'Charging chakra. The contribution graph calls it consistency.'))
# Multiple animated clips are intentional. Each file and its content must be unique.
gifs=re.findall(r'<img\b[^>]*src="([^"]+\.gif)"',s)
assert len(gifs)==5 and len(set(gifs))==5
import hashlib
assert len({hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in gifs})==len(gifs)
assert not re.search(r'<img\b[^>]*src="[^"]+\.webp"',s)
for p in re.findall(r'(?:src|srcset)="([^"#]+)"',s):
    if not p.startswith('http'):assert (ROOT/p).is_file(),p
(ROOT/'README.md').write_text(s,encoding='utf-8',newline='\n')
print('Naruto profile built: five distinct GIFs, each used once, plus both boards and static ID.')
