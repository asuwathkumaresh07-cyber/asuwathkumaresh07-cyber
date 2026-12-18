"""Build the Naruto profile with aligned GIFs, an animated ID and activity cards."""
from pathlib import Path
from html import escape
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
    activity+=f'### {name} streak and activity\n\n<a href="{target}">\n<picture>\n  <source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="assets/aot/live/{provider}-calendar-mobile.svg">\n  <source media="(max-width:600px)" srcset="assets/aot/live/{provider}-snake-mobile.svg">\n  <source media="(prefers-reduced-motion:reduce)" srcset="assets/aot/live/{provider}-calendar.svg">\n  <img src="assets/aot/live/{provider}-snake.svg" width="1200" alt="{name} current streak, longest streak and growing Kurama Nine-Tailed Fox. Click to guide with mouse or touch.">\n</picture>\n</a>\n\n[Guide Kurama through {name}]({target}) / Pause, replay, step and change speed. Hover active days for dates and counts.\n\n'
activity+='<sub>Public data refreshes every six hours while the configured Windows PC and user session are available. Fetch times appear on the boards. Streaks use UTC; LeetCode totals count submissions, including repeated attempts. Mouse and touch controls run on the linked public page.</sub>\n\n'
s=s[:start]+activity+s[end:]
start=s.index('Every section heading and project heading uses')
end=s.index('[Classic theme,',start)
s=s[:start]+'Each of the five project frames has its own unique title GIF, with three other GIFs in the personal and activity sections. No clip is repeated. Every displayed visual is a GIF, including the animated cover, ID, icons and streak boards. The activity boards animate as SVGs; their linked page provides mouse and touch guidance. Reduced-motion alternatives are included.\n\nAuthored graphics use orange, ink-black and parchment. Project explanations remain professional; the personal sections contain the sarcasm. The ID is a fan-themed developer card.\n\n'+s[end:]
s=s.replace('(scripts/CLASSIC_THEME.md)','(scripts/NARUTO_LIVE.md)')
s=s.replace('My ninja way is shipping useful things. My compiler has filed a restraining order.', 'Genin skills. Hokage-level browser tabs. My shadow clones also blame the cache.')
s=s.replace('Outside that sentence, my development process involves ambitious ideas, an unreasonable number of browser tabs, and politely asking a stack trace what its problem is.', 'My development process is mostly calling a bug a training arc and hoping the next episode fixes it.')
s=s.replace('Talk-no-jutsu does not work on TypeScript. Apparently it wants actual types. Unreasonable.', 'Talk-no-jutsu failed. TypeScript has chosen violence.')
# Replace first-frame screenshots with completed vector artwork and real phone layouts.
def polished_picture(name,alt,width=1400):
    base='assets/naruto/polished/'+name
    return f'<picture>\n  <source media="(max-width:600px)" srcset="{base}-mobile.svg">\n  <img src="{base}.svg" width="{width}" alt="{alt}">\n</picture>'
entrance='<p align="center"><picture><source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="assets/naruto/gif/classic-entrance-mobile-still.gif"><source media="(prefers-reduced-motion:reduce)" srcset="assets/naruto/gif/classic-entrance-still.gif"><source media="(max-width:600px)" srcset="assets/naruto/gif/classic-entrance-mobile.gif"><img src="assets/naruto/gif/classic-entrance.gif" width="1000" alt="Original Naruto motion cover: Whatever07 / Asuwath Kumaresh. Believe it. The build failed again."></picture></p>'
s=re.sub(r'<picture>.*?</picture>',lambda m:entrance,s,count=1,flags=re.S)
def polished_heading(m):
    block=m.group(0)
    found=re.search(r'assets/classic/headings/([a-z-]+)\.png',block)
    if not found:return block
    alt=re.search(r'alt="([^"]+)"',block).group(1)
    return polished_picture('heading-'+found.group(1),alt)
s=re.sub(r'<picture>.*?</picture>',polished_heading,s,flags=re.S)
s=re.sub(r'<p align="center"><img src="assets/naruto/shinobi-id.svg".*?</p>', '<p align="center"><a href="assets/naruto/polished/shinobi-id.svg">'+polished_picture('shinobi-id','Asuwath Kumaresh: Hidden Leaf developer ID, LeetCode Whatever077, static Naruto fan portrait.',1200)+'</a></p>',s,flags=re.S)
projects=json.loads((ROOT/'scripts/naruto_projects.json').read_text(encoding='utf-8'))
for project in projects:
    marker=f'<a name="{project["id"]}"></a>'
    before,tail=s.split(marker,1)
    block,after=tail.split('<a name=',1)
    gif='assets/naruto/gif/project-'+project['id']+'.gif';base=gif[:-4]
    card='\n'
    icon='assets/naruto/icons/'+project['id']
    card+='<h3>'+polished_picture('heading-'+project['id'],project['title']+' / '+project['category'])+'</h3>\n'
    card+=f'<p align="center"><picture><source media="(prefers-reduced-motion:reduce)" srcset="{base}-still.gif"><img src="{gif}" width="360" height="203" alt="{escape(project["gif_alt"])} / {escape(project["title"])} title animation" loading="lazy"></picture></p>\n'
    card+=f'<p><strong>{escape(project["lead"])}</strong></p>\n'
    card+=f'<p><strong>Built with:</strong> {escape(project["stack"])}</p>\n'
    card+=f'<p><a href="{project["repository"]}"><strong>View source</strong></a>'
    if project['demo']:card+=f' &nbsp; / &nbsp; <a href="{project["demo"]}"><strong>Open live demo</strong></a>'
    card+='</p>\n<details>\n<summary><strong>Full project details, features and preview</strong></summary>\n'
    card+=f'<p>{escape(project["intro"])}</p>\n<ul>\n'
    for feature in project['features']:
        card+=f'<li><strong>{escape(feature["label"])}:</strong> {escape(feature["text"])}</li>\n'
    card+='</ul>\n'
    card+=f'<p align="center"><a href="{project["preview"]}"><img src="{project["preview"]}" width="640" alt="{escape(project["preview_alt"])}" loading="lazy"></a></p>\n'
    card+=f'<p><a href="{project["preview"]}">Open full-resolution project preview</a> &nbsp; / &nbsp; <a href="{project["preview_href"]}">Open project walkthrough</a></p>\n'
    for note in project['notes']:card+=f'<p><sub>{escape(note)}</sub></p>\n'
    card+='</details>\n\n'
    s=before+marker+card+'<a name='+after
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
after_heading('training',live_gif('naruto-rasengan','Naruto forming a spinning Rasengan',300,'Training arc: keep the chakra, read the error.'))
after_heading('activity','<p align="center"><picture><source media="(prefers-reduced-motion:reduce)" srcset="assets/naruto/gif/kurama-showcase-still.gif"><img src="assets/naruto/gif/kurama-showcase.gif" width="640" height="400" alt="Kurama with nine wagging tails, breathing chest, head movement and stepping paws"></picture></p>\n\n')
# Multiple animated clips are intentional. Each file and its content must be unique.
from gif_profile_assets import finalize
s=finalize(s)
# One common content width keeps banners, ID and activity cards on the same edges.
s=re.sub(r'width="(?:1200|1400)"','width="1000"',s)
s=s.replace('The activity boards animate as SVGs;', 'The activity boards animate as GIFs;')
s=s.replace('including the animated cover, ID, icons and streak boards.', 'including the original moving Naruto cover, ID, icons and streak boards.')
gifs=re.findall(r'<img\b[^>]*src="([^"]+\.gif)"',s)
assert len(gifs)==len(set(gifs))
import hashlib
assert len({hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in gifs})==len(gifs)
assert not re.search(r'<img\b[^>]*src="[^"]+\.webp"',s)
for p in re.findall(r'(?:src|srcset)="([^"#]+)"',s):
    if not p.startswith('http'):assert (ROOT/p).is_file(),p
(ROOT/'README.md').write_text(s,encoding='utf-8',newline='\n')
print('Naruto profile built: every displayed visual is a unique animated GIF.')
