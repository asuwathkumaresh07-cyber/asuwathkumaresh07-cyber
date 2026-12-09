"""Build original vector profile artwork and assemble the AoT README."""
from pathlib import Path
import re
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'aot'
OUT.mkdir(parents=True, exist_ok=True)


def svg(width, height, body, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img"><title>{escape(label)}</title>{body}</svg>'


def wings(x, y, scale=1):
    feathers = ''.join(f'<path d="M0 {i*9} L{-55+i*5} {-35+i*12} L{-45+i*5} {-16+i*12} L0 {i*9+10}Z" fill="#b7c5b2" stroke="#101916" stroke-width="2"/>' for i in range(6))
    return f'<g transform="translate({x} {y}) scale({scale})"><path d="M-63 -44H63V38L0 89 -63 38Z" fill="#21382c" stroke="#93a88a" stroke-width="2"/>{feathers}<g transform="scale(-1 1)">{feathers}</g></g>'


def hero(mobile=False):
    w, h = (700, 650) if mobile else (1200, 460)
    # Original symbolic illustration: a titan above the walls, smoke, and scout silhouettes.
    body = f'''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0c1411"/><stop offset="1" stop-color="#344234"/></linearGradient><radialGradient id="sun"><stop stop-color="#bd7351" stop-opacity=".55"/><stop offset="1" stop-color="#bd7351" stop-opacity="0"/></radialGradient><pattern id="stone" width="88" height="36" patternUnits="userSpaceOnUse"><rect width="88" height="36" fill="#3e4639"/><path d="M0 0H88V36H0ZM44 0V18M0 18H88M22 18V36M66 18V36" stroke="#1b2921" stroke-opacity=".65" fill="none"/></pattern></defs>
    <rect width="{w}" height="{h}" fill="url(#sky)"/><circle cx="{w-140}" cy="170" r="270" fill="url(#sun)"/>
    <g opacity=".5" transform="translate({w-270} 34)"><path d="M0 240V125Q-5 5 110 0Q225 6 220 125V240" fill="#642f29"/><path d="M15 96Q62 60 98 101L88 120 30 113ZM123 101Q170 60 206 96L191 113 134 120Z" fill="#151b16"/><path d="M38 100L85 103M140 103L185 99" stroke="#e0c48f" stroke-width="5"/><path d="M104 95L90 169H128L115 95M33 156L74 193M187 156L146 193M45 210H173" stroke="#b3745a" stroke-width="7" fill="none"/><path d="M65 197V229M85 193V234M105 193V237M125 193V234M145 197V229" stroke="#d4b797" stroke-width="9"/></g>
    <path d="M0 {h-150}Q250 {h-195} {w} {h-155}V{h}H0Z" fill="url(#stone)"/>
    <path d="M0 {h-150}Q250 {h-195} {w} {h-155}" stroke="#899079" stroke-width="7" fill="none"/>
    <path d="M0 0H{w}V{h}H0Z" stroke="#789273" stroke-width="2" fill="none"/>
    <path d="M0 0H{w}V7H0Z" fill="#9aaa84"/>
    <rect x="0" y="0" width="{w}" height="{h}" fill="#08100c" opacity=".3"/>
    '''
    if mobile:
        body += wings(590, 490, .65)
        body += '''<text x="38" y="63" fill="#b5c6a4" font-family="monospace" font-size="17" letter-spacing="3">SURVEY CORPS // DEVELOPER FILE</text>
        <text x="38" y="162" fill="#ede8d6" font-family="sans-serif" font-size="71" font-weight="900">ASUWATH</text>
        <text x="38" y="238" fill="#ede8d6" font-family="sans-serif" font-size="71" font-weight="900">KUMARESH</text>
        <text x="42" y="287" fill="#dbbc85" font-family="monospace" font-size="23">WHATEVER077 / ENGINEER</text>
        <path d="M40 324H240" stroke="#b8c89f" stroke-width="3"/>
        <text x="40" y="377" fill="#ede8d6" font-family="sans-serif" font-size="26">Build beyond the walls.</text>
        <text x="40" y="422" fill="#c2cbbb" font-family="monospace" font-size="18">SOFTWARE / SECURITY / APPLIED AI</text>
        <text x="40" y="589" fill="#c5cbbb" font-family="monospace" font-size="16">DEDICATE YOUR HEART. SHIP THE BUILD.</text>'''
    else:
        body += wings(1085, 330, .67)
        body += '''<text x="46" y="58" fill="#b5c6a4" font-family="monospace" font-size="15" letter-spacing="4">SURVEY CORPS // DEVELOPER FILE 077</text>
        <text x="40" y="163" fill="#ede8d6" font-family="sans-serif" font-size="76" font-weight="900" letter-spacing="-2">ASUWATH</text>
        <text x="40" y="243" fill="#ede8d6" font-family="sans-serif" font-size="76" font-weight="900" letter-spacing="-2">KUMARESH</text>
        <text x="46" y="290" fill="#dbbc85" font-family="monospace" font-size="22" letter-spacing="2">Build beyond the walls.</text>
        <path d="M46 319H290" stroke="#a1b78f" stroke-width="2"/>
        <text x="46" y="357" fill="#d5dbca" font-family="monospace" font-size="16">SOFTWARE DEVELOPMENT / CYBERSECURITY / APPLIED AI</text>
        <text x="46" y="424" fill="#b8c4ad" font-family="monospace" font-size="12" letter-spacing="2">WHATEVER077 / DEDICATE YOUR HEART. SHIP THE BUILD.</text>'''
    return svg(w, h, body, 'Asuwath Kumaresh — Attack on Titan inspired developer profile')


for mobile in [False, True]:
    (OUT / ('hero-mobile.svg' if mobile else 'hero.svg')).write_text(hero(mobile), encoding='utf-8', newline='\n')

(OUT / 'salute-still.svg').write_text(svg(700, 220,
    '<rect width="700" height="220" fill="#15231b"/>' + wings(115, 75, .75) +
    '<text x="220" y="105" fill="#ede8d6" font-family="sans-serif" font-size="30" font-weight="800">DEDICATE YOUR HEART.</text><text x="222" y="141" fill="#a7bd91" font-family="monospace" font-size="15">KEEP MOVING FORWARD.</text>',
    'Dedicate your heart — static scout insignia'), encoding='utf-8')

headings = {
    'about': ('01', 'SCOUT PERSONNEL FILE', 'SOFTWARE / SECURITY / APPLIED AI'),
    'main-quests': ('02', 'MISSIONS BEYOND THE WALLS', 'SELECTED PROJECTS'),
    'sidequests': ('03', 'FIELD EXPEDITIONS', 'MORE THINGS I BUILT'),
    'loadout': ('04', 'ODM GEAR / ENGINEERING KIT', 'TOOLS OF THE TRADE'),
    'training': ('05', 'TRAINING REGIMENT', 'LEARNING IN PROGRESS'),
    'activity': ('06', 'THE CONSISTENCY CAMPAIGN', 'LEETCODE / WHATEVER077'),
}
for key, (number, title, subtitle) in headings.items():
    body = f'<rect width="1200" height="100" rx="6" fill="#15231b"/><path d="M0 0H5V100H0Z" fill="#a7bd91"/><text x="26" y="64" fill="#6d8763" font-family="monospace" font-size="43">{number}</text><text x="112" y="47" fill="#ede8d6" font-family="sans-serif" font-size="29" font-weight="800">{escape(title)}</text><text x="114" y="76" fill="#adbe9f" font-family="monospace" font-size="12" letter-spacing="3">{escape(subtitle)}</text>' + wings(1130, 33, .38)
    (OUT / f'{key}.svg').write_text(svg(1200, 100, body, title), encoding='utf-8')


def heading(key):
    return f'\n<a name="{key}"></a>\n\n<p><img src="assets/aot/{key}.svg" width="1200" alt="{headings[key][1]}"></p>\n\n'


original = (ROOT / 'README.original.md').read_text(encoding='utf-8')
projects = {}
for key in ['family-guard', 'easata', 'recallmind', 'cybersentinel', 'daywell']:
    block = original.split(f'<a name="{key}"></a>', 1)[1].split('<a name=', 1)[0]
    projects[key] = re.sub(r'^\s*<h3>.*?</h3>\s*', '', block, flags=re.S).strip()

readme = '''<!-- Original AoT-inspired vector artwork. All project descriptions retain their factual scope. -->
<picture>
  <source media="(max-width: 600px)" srcset="assets/aot/hero-mobile.svg">
  <img src="assets/aot/hero.svg" width="1200" alt="Asuwath Kumaresh — Build beyond the walls. Attack on Titan inspired illustration of the walls, a titan, and a scout insignia.">
</picture>

<p align="center"><strong>Asuwath Kumaresh · Software Development · Cybersecurity · Applied AI</strong><br><em>Dedicate your heart. Then check the build logs.</em></p>

<p align="center">
  <a href="#main-quests"><strong>MISSIONS</strong></a> &nbsp; / &nbsp;
  <a href="https://easata.onrender.com/"><strong>LIVE EASATA ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://asuwathkumaresh07-cyber.github.io/recallmind/"><strong>RECALLMIND ↗</strong></a> &nbsp; / &nbsp;
  <a href="https://leetcode.com/u/Whatever077/"><strong>LEETCODE ↗</strong></a>
</p>

<p align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/salute-still.svg">
  <img src="assets/aot/scouts.gif" width="700" alt="Attack on Titan: a scout dedicates their heart with the Survey Corps salute.">
</picture>
</p>

'''
readme += heading('about') + '''I build software around **digital wellbeing, security investigations, explainable AI, and practical learning tools**. I like turning a complicated workflow into something a person can actually use.

Outside the walls: ambitious ideas, too many browser tabs, and a stack trace that thinks it is the final boss.

> **The Titans are outside. The production bug is already inside.**

'''
readme += heading('main-quests')
for key, title in [('family-guard', 'Family Guard'), ('easata', 'EASATA')]:
    readme += f'### {title}\n\n' + projects[key] + '\n\n'
readme += heading('sidequests')
for key, title in [('recallmind', 'RecallMind'), ('cybersentinel', 'CyberSentinel'), ('daywell', 'Daywell')]:
    readme += f'### {title}\n\n' + projects[key] + '\n\n'
readme += heading('loadout') + '<p align="center">\n'
for i, (name, logo) in enumerate([('Flutter','flutter'),('Dart','dart'),('Python','python'),('TypeScript','typescript'),('JavaScript','javascript'),('React','react'),('FastAPI','fastapi'),('Supabase','supabase'),('SQLite','sqlite')]):
    color, fg = ('718866','F1EAD8') if i % 2 == 0 else ('17231C','BDCCAA')
    readme += f'  <img src="https://img.shields.io/badge/{name}-{color}?style=for-the-badge&amp;logo={logo}&amp;logoColor={fg}" alt="{name}">\n'
readme += '</p>\n\n'
readme += heading('training') + '''**Currently exploring:** CTFs, reverse engineering, web and network security, computer vision, useful AI, and AWS cloud security.

Also training in the advanced technique of reading the error message before launching a full expedition through the codebase.

> **Levi would clean the codebase. I opened another branch.**

'''
readme += heading('activity') + '''<p align="center"><strong>One day. One more attempt. Keep moving forward.</strong></p>

<a href="https://leetcode.com/u/Whatever077/">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/aot/leetcode-calendar.svg">
  <img src="assets/aot/leetcode-snake.svg" width="1200" alt="Whatever077's real LeetCode submission calendar: an animated snake eats the active days. Current streak and longest streak in the last 365 days appear above the grid.">
</picture>
</a>

<sub>Real public LeetCode submission activity, including repeat attempts; dates and streaks use UTC. Current streak allows today to remain incomplete. Longest streak covers the displayed 365 days. The timestamp on the card shows the last successful refresh. <a href="assets/aot/leetcode-calendar.svg">Open the still calendar ↗</a></sub>

---

<p align="center"><strong>THE NEXT WALL IS JUST ANOTHER PROBLEM.</strong><br><a href="https://github.com/asuwathkumaresh07-cyber?tab=repositories">Explore all repositories ↗</a> · <a href="https://leetcode.com/u/Whatever077/">Follow the training arc ↗</a></p>

<details>
<summary><strong>Field notes / artwork, data, and automation</strong></summary>

The AoT-inspired hero and section artwork are original SVG illustrations built by `scripts/build_aot.py`. This fan-made profile is inspired by Attack on Titan; it is not affiliated with its creators. App screenshots and recordings retain their original colours and factual explanations.

The snake is an animated image, generated from LeetCode's public submission calendar by `scripts/leetcode_snake.py`. It travels through the calendar and consumes active cells; GitHub READMEs display the animation without keyboard controls. A static version is available for reduced motion.

See [setup, sources, and rebuild instructions](scripts/AOT_THEME.md).

</details>
'''
(ROOT / 'README.md').write_text(readme, encoding='utf-8', newline='\n')
print('Built AoT artwork and README')
