"""Encode genuinely moving GIF artwork from the profile's code-native SVG assets.

Run with --rasterize to use local Chrome once for the editable vector sources.
No source images or vectors are modified. GIF stills are reduced-motion variants.
"""
from pathlib import Path
import argparse, hashlib, json, math, subprocess
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/naruto/gif'
CACHE=ROOT/'.preview/gif-source-renders'

def jobs():
    result=[]
    for path in sorted((ROOT/'assets/naruto/polished').glob('*.svg')):
        name=path.stem
        width=560 if name.endswith('-mobile') else 900 if name=='hero' else 800 if name=='shinobi-id' else 850
        result.append(dict(source=path.relative_to(ROOT).as_posix(),name=name,width=width,kind='hero' if name.startswith('hero') else 'id' if name.startswith('shinobi') else 'heading'))
    for path in sorted((ROOT/'assets/naruto/icons').glob('*.svg')):
        if '-still' not in path.stem:result.append(dict(source=path.relative_to(ROOT).as_posix(),name='icon-'+path.stem,width=96,kind='icon'))
    result.append(dict(source='assets/naruto/polished/cover-art.png',name='cover-art',width=1100,kind='hero'))
    return result

def motion(base,kind,phase,seed):
    w,h=base.size
    layer=Image.new('RGBA',base.size)
    d=ImageDraw.Draw(layer)
    orange=(255,138,31)
    if kind in ('hero','id'):
        # Warm moving leaf embers leave the typography steady and readable.
        for n in range(20 if kind=='hero' else 12):
            x=w*.45+(n*73+seed*11)%(w*.49)+math.sin(phase*math.tau+n)*9
            y=12+(n*49)%(h-24)+math.cos(phase*math.tau+n*.7)*12
            radius=2+(n%3)
            alpha=int(145+55*math.sin(phase*math.tau+n*.7))
            dx=radius*2.5
            d.polygon([(x-dx,y),(x,y-radius),(x+dx,y-3),(x+radius,y+radius)],fill=(*orange,alpha))
        # A moving seal and rim glint make the loop visible without shaking text.
        cx,cy=w-26,h-25
        if kind=='id':cx,cy=w-26,h-26
        radius=13
        d.arc((cx-radius,cy-radius,cx+radius,cy+radius),phase*360,phase*360+210,fill=(*orange,230),width=2)
        x=10+phase*(w-40)
        d.line([(x,h-3),(min(w-6,x+32),h-3)],fill=(244,226,180,int(230*math.sin(phase*math.pi))),width=2)
    elif kind=='heading':
        x=22+phase*(w-72)
        d.line([(x,h-4),(min(w-18,x+48),h-4)],fill=(*orange,245),width=3)
        for n in range(4):
            a=phase*math.tau+n*math.pi/2
            x=w-20+8*math.cos(a);y=h/2+12*math.sin(a)
            d.ellipse((x-1.6,y-1.6,x+1.6,y+1.6),fill=(*orange,210))
    else:
        cx,cy=48,48;r=34
        angle=phase*math.tau
        accent=[(103,216,191),(103,182,255),(177,154,255),(255,125,143),(255,181,67)][seed%5]
        d.arc((cx-r,cy-r,cx+r,cy+r),phase*360,phase*360+105,fill=(*accent,225),width=2)
        x=cx+math.cos(angle)*r;y=cy+math.sin(angle)*r
        d.ellipse((x-3,y-3,x+3,y+3),fill=(*accent,255))
        if seed%5 in (1,3):d.line([(cx,cy),(cx+math.cos(angle)*25,cy+math.sin(angle)*25)],fill=(*accent,140),width=2)
    return Image.alpha_composite(base.convert('RGBA'),layer).convert('RGB')

def encode(job,seed):
    source=CACHE/(job['name']+'.png')
    base=Image.open(source).convert('RGB')
    frames=[motion(base,job['kind'],i/48,seed) for i in range(48)]
    contact=Image.new('RGB',(min(400,base.width)*4,min(220,base.height)*2),'#14151a')
    for n,frame in enumerate(frames[::6]):
        thumb=frame.copy();thumb.thumbnail((min(400,base.width),min(220,base.height)))
        contact.paste(thumb,((n%4)*min(400,base.width),(n//4)*min(220,base.height)))
    palette=contact.quantize(colors=256 if job['kind'] in ('hero','id') else 192)
    encoded=[im.quantize(palette=palette,dither=Image.Dither.NONE) for im in frames]
    target=OUT/(job['name']+'.gif')
    encoded[0].save(target,save_all=True,append_images=encoded[1:],duration=[60,60,60,70]*12,loop=0,optimize=True,disposal=1)
    still=OUT/(job['name']+'-still.gif');encoded[0].save(still)
    if job['name'] in ('hero','shinobi-id','icon-family-guard'):contact.save(CACHE/(job['name']+'-contact.png'))
    check=Image.open(target)
    assert check.n_frames>1,job['name']
    hashes=set()
    for n in range(check.n_frames):check.seek(n);hashes.add(hashlib.sha256(check.convert('RGB').tobytes()).hexdigest())
    assert len(hashes)>10,job['name']
    return dict(source=job['source'],gif=target.relative_to(ROOT).as_posix(),still=still.relative_to(ROOT).as_posix(),width=base.width,height=base.height,frames=check.n_frames,distinct_frames=len(hashes),bytes=target.stat().st_size,sha256=hashlib.sha256(target.read_bytes()).hexdigest())

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--rasterize',action='store_true');args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True);CACHE.mkdir(parents=True,exist_ok=True)
    todo=jobs();(CACHE/'jobs.json').write_text(json.dumps([j for j in todo if j['source'].endswith('.svg')]),encoding='utf-8')
    if args.rasterize:subprocess.run(['node',str(ROOT/'scripts/raster_gif_sources.cjs')],cwd=ROOT,check=True)
    manifest=[]
    for i,job in enumerate(todo):
        if job['source'].endswith('.png'):
            im=Image.open(ROOT/job['source']).convert('RGB')
            im.resize((job['width'],round(job['width']*im.height/im.width)),Image.Resampling.LANCZOS).save(CACHE/(job['name']+'.png'))
        result=encode(job,i);manifest.append(result);print(job['name'],result['frames'],result['bytes'],flush=True)
    (OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()
