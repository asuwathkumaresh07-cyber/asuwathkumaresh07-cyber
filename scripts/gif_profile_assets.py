"""Resolve every displayed profile visual to a real GIF and GIF motion fallback."""
from pathlib import Path
import json,re
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/naruto/gif'

def mapping(extra_html=''):
    entries=json.loads((OUT/'manifest.json').read_text(encoding='utf-8'))
    maps={};stills={}
    for entry in entries:
        maps[entry['source']]=entry['gif'];stills[entry['source']]=entry['still']
        if entry['source'].endswith('.svg'):maps[entry['source'][:-4]+'-still.svg']=entry['still']
    previews={'assets/family-guard-ui-demo.png':'assets/family-guard-ui-demo.gif','assets/easata-ui-demo.png':'assets/easata-ui-demo.gif','assets/dragonball/project-stills/recallmind.png':'assets/naruto/gif/preview-recallmind.gif','assets/naruto/cybersentinel.png':'assets/naruto/gif/preview-cybersentinel.gif','assets/naruto/daywell.png':'assets/naruto/gif/preview-daywell.gif'}
    maps.update(previews)
    source=(ROOT/'README.md').read_text(encoding='utf-8')+extra_html
    pngs=set(re.findall(r'(?:src|srcset)="(assets/[^"?]+\.png)"',source))|set(previews)
    for filename in pngs:
        target='assets/naruto/gif/'+Path(filename).stem+'-motion-still.gif'
        if not (ROOT/target).exists():Image.open(ROOT/filename).convert('RGB').quantize(colors=192).save(ROOT/target,format='GIF')
        maps.setdefault(filename,target);stills[filename]=target
    for provider in ['github','leetcode']:
        for kind in ['snake','calendar']:
            for suffix in ['','-mobile']:
                old=f'assets/aot/live/{provider}-{kind}{suffix}.svg';maps[old]=old[:-4]+'.gif'
    return maps,stills

def finalize(html):
    maps,stills=mapping(html)
    def picture(m):
        block=m.group(0);image=re.search(r'<img\b[^>]*src="([^"]+)"',block)
        if not image:return block
        original=image.group(1)
        if original in stills and 'prefers-reduced-motion' not in block:
            extra=''
            for candidate in re.findall(r'srcset="([^"]+)"',block):
                if candidate in stills:extra+=f'<source media="(max-width:600px) and (prefers-reduced-motion:reduce)" srcset="{stills[candidate]}">'
            extra+=f'<source media="(prefers-reduced-motion:reduce)" srcset="{stills[original]}">'
            block=block.replace('<picture>','<picture>'+extra,1)
        return block
    html=re.sub(r'<picture>.*?</picture>',picture,html,flags=re.S)
    def badges(m):
        block=m.group(0)
        if 'img.shields.io/' not in block:return block
        names=re.findall(r'alt="([^"]+)"',block)
        return '<p align="center"><strong>'+' / '.join(names)+'</strong></p>'
    html=re.sub(r'<p align="center">.*?</p>',badges,html,flags=re.S)
    def replace(m):
        attr,url=m.group(1),m.group(2)
        return attr+'="'+maps.get(url,url)+'"'
    html=re.sub(r'(src|srcset|href)="([^"]+)"',replace,html)
    images=re.findall(r'<img\b[^>]*src="([^"]+)"',html)
    assert all(p.endswith('.gif') for p in images),[p for p in images if not p.endswith('.gif')]
    assert all(p.endswith('.gif') for p in re.findall(r'srcset="([^"]+)"',html))
    assert len(images)==len(set(images)), 'Repeated GIF embed'
    for file in images:
        im=Image.open(ROOT/file)
        assert getattr(im,'n_frames',1)>1,('Normal profile image must animate',file)
    return html
