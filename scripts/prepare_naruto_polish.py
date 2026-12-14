"""Create sharp static profile graphics from the credited Naruto cover artwork."""
from pathlib import Path
import base64
import json
from html import escape
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/naruto/polished'
OUT.mkdir(parents=True, exist_ok=True)
Image.open(OUT/'cover-art.png').convert('RGB').save(OUT/'cover-art.jpg', quality=94, optimize=True)
ART = 'data:image/jpeg;base64,' + base64.b64encode((OUT/'cover-art.jpg').read_bytes()).decode('ascii')
INK, PAPER, ORANGE = '#14151a', '#f4e2b4', '#ff8a1f'

def start(w,h,extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{extra}</defs><rect width="{w}" height="{h}" rx="18" fill="{INK}"/>'

def text(x,y,value,size=24,fill=PAPER,weight=400,extra=''):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" {extra}>{escape(value)}</text>'

def seal(x,y,size=72,color=ORANGE):
    return f'<g transform="translate({x} {y}) scale({size/72})" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="36" cy="36" r="31" opacity=".35"/><path d="M18 42c-9-13 2-29 16-25 19 5 14 29-2 27-10-1-10-14-2-17 10-3 16 8 11 18L26 56H11l8-14m24-23 12-8m-6 39 9 8"/></g>'

def save(name,body):
    (OUT/name).write_text(body+'</svg>',encoding='utf-8',newline='\n')

for mobile in [False,True]:
    w,h=(700,650) if mobile else (1400,570)
    grad='<linearGradient id="shade"><stop stop-color="#14151a"/><stop offset=".32" stop-color="#14151a" stop-opacity=".97"/><stop offset=".64" stop-color="#14151a" stop-opacity="0"/></linearGradient>'
    s=start(w,h,grad)
    if mobile:
        s+=f'<image href="{ART}" x="0" y="246" width="700" height="394"/>'
        s+=text(34,49,'HIDDEN LEAF / DEVELOPER DOSSIER',15,ORANGE,700, 'letter-spacing="2"')
        s+=text(34,118,'ASUWATH KUMARESH',43,PAPER,800)
        s+=text(34,165,'Software / Security / Applied AI',23,PAPER)
        s+=text(34,210,'Genin skills. Hokage-level browser tabs.',21,ORANGE)
    else:
        s+=f'<image href="{ART}" width="1400" height="788" y="-98"/><rect width="1400" height="570" rx="18" fill="url(#shade)"/>'
        s+=text(48,61,'HIDDEN LEAF / DEVELOPER DOSSIER',17,ORANGE,700,'letter-spacing="3"')
        s+=text(46,177,'ASUWATH',73,PAPER,800)
        s+=text(46,257,'KUMARESH',73,PAPER,800)
        s+=text(48,310,'Software / Security / Applied AI',24,PAPER)
        s+='<rect x="48" y="366" width="502" height="125" rx="10" fill="#f4e2b4"/>'
        s+=text(72,397,'GENIN / PRODUCTION ACCESS',14,INK,700,'letter-spacing="2"')
        s+=text(72,436,'Trust me. I read the docs.',26,INK,700)
        s+=text(72,470,'Once. In a flashback.',24,INK)
        s+=text(48,535,'WHATEVER07 / STILL BLAMING THE CACHE',15,ORANGE,700,'letter-spacing="2"')
    s+=f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="17" fill="none" stroke="{ORANGE}" stroke-opacity=".5" stroke-width="3"/>'
    save('hero'+('-mobile' if mobile else '')+'.svg',s)

headings=json.loads((ROOT/'scripts/classic_theme.json').read_text(encoding='utf-8'))
for heading in headings:
    for mobile in [False,True]:
        w,h=(700,174) if mobile else (1400,146)
        paper=heading['professional']
        bg,fg=(PAPER,INK) if paper else (INK,PAPER)
        s=start(w,h)
        s+=f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="{bg}" stroke="{ORANGE}" stroke-opacity=".5"/>'
        s+=f'<path d="M26 30v{h-60}" stroke="{ORANGE}" stroke-width="5"/>'
        title=heading['title'].replace('SIDE QUESTS. THE FILLER ARC.','SIDE QUESTS').replace('MISSION SCROLLS: ACTUAL PROJECTS','MISSION SCROLLS').replace('HIDDEN LEAF DEVELOPER FILE','THE DEVELOPER FILE').replace('TALK-NO-JUTSU VS THE COMPILER','THE COMPILER HAS OPINIONS').replace('THE VILLAGE DEMANDS RECEIPTS','THE VILLAGE DEMANDS RECEIPTS')
        fs=(30 if len(title)>26 else 36) if mobile else 40
        s+=text(51,65,title,fs,fg,800)
        subtitle=heading['subtitle']
        if mobile:
            import textwrap
            for n,line in enumerate(textwrap.wrap(subtitle,width=53)):
                s+=text(51,106+n*28,line,21,fg)
        else:
            s+=text(51,108,subtitle,22,fg)
            s+=seal(w-112,37,72,ORANGE)
        save('heading-'+heading['id']+('-mobile' if mobile else '')+'.svg',s)

for mobile in [False,True]:
    w,h=(700,650) if mobile else (1200,440)
    px,py,pw,ph=(32,104,218,230) if mobile else (32,105,278,286)
    clip=f'<clipPath id="photo"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10"/></clipPath>'
    s=start(w,h,clip)
    s+=f'<path d="M18 0h{w-36}q18 0 18 18v49H0V18Q0 0 18 0" fill="{PAPER}"/>'
    s+=text(32,43,'HIDDEN LEAF / PERSONAL FILE',22 if mobile else 24,INK,800,'letter-spacing="2"')
    # Place Naruto's face from the full-resolution composition inside the portrait window.
    scale=.76 if mobile else .97
    s+=f'<image href="{ART}" x="{px+pw/2-1200*scale}" y="{py+ph/2-515*scale}" width="{1672*scale}" height="{941*scale}" clip-path="url(#photo)"/>'
    s+=f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="none" stroke="{ORANGE}" stroke-width="2"/>'
    x=282 if mobile else 354
    s+=text(x,128,'DEVELOPER ID',16,ORANGE,700,'letter-spacing="3"')
    if mobile:
        s+=text(x,190,'Asuwath',43,PAPER,800)+text(x,244,'Kumaresh',43,PAPER,800)
        s+=text(32,387,'SOFTWARE / SECURITY / APPLIED AI',24,PAPER,700)
        s+=text(32,448,'LEETCODE',17,ORANGE,700,'letter-spacing="2"')+text(32,482,'Whatever077',29,PAPER,700)
        s+=text(354,448,'AFFILIATION',17,ORANGE,700,'letter-spacing="2"')+text(354,482,'Hidden Leaf*',27,PAPER,700)
        s+='<path d="M32 520H668" stroke="#f4e2b4" stroke-opacity=".2"/>'
        s+=text(32,566,'NINJA WAY',17,ORANGE,700,'letter-spacing="2"')+text(32,603,'Ship useful things. Blame the cache.',25,PAPER)
        s+=text(32,632,'*Fan profile. Compiler diplomacy pending.',16,PAPER)
    else:
        s+=text(x,191,'Asuwath Kumaresh',48,PAPER,800)
        s+=text(x,232,'Software Development / Security / Applied AI',23,PAPER)
        s+='<path d="M354 260H1162" stroke="#f4e2b4" stroke-opacity=".2"/>'
        s+=text(x,300,'LEETCODE',16,ORANGE,700,'letter-spacing="2"')+text(x,334,'Whatever077',28,PAPER,700)
        s+=text(744,300,'NINJA WAY',16,ORANGE,700,'letter-spacing="2"')+text(744,334,'Ship. Debug. Repeat.',27,PAPER,700)
        s+=text(x,390,'Talk-no-jutsu does not work on the compiler.',20,PAPER)
        s+=seal(1087,87,65)
        s+=text(32,424,'FAN PROFILE / NO ACTUAL NINJA CLEARANCE',14,ORANGE,700,'letter-spacing="2"')
    s+=f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="17" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
    save('shinobi-id'+('-mobile' if mobile else '')+'.svg',s)

print('Created static hero, mobile ID and complete vector heading set.')
