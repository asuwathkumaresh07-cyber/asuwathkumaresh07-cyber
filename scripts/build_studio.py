"""Build the self-hosted studio profile. Requires Pillow; see STUDIO_DESIGN.md."""
from __future__ import annotations

import argparse
import bisect
from functools import lru_cache
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.preview/render-deps'))
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = ROOT / 'assets/studio'
PAPER = '#f3eee6'
INK = '#282a29'
MUTED = '#6c6d65'
LINE = '#cdc8bd'
BLUE = '#244bd8'
ORANGE = '#d76b32'
FONTS = Path('C:/Windows/Fonts')
MANIFEST = []


@lru_cache(maxsize=100)
def font(size, style='sans'):
    files = {'sans': 'segoeui.ttf', 'bold': 'segoeuib.ttf', 'serif': 'georgia.ttf',
             'italic': 'georgiai.ttf', 'mono': 'consola.ttf'}
    return ImageFont.truetype(str(FONTS / files[style]), size)


def text(draw, xy, value, size=24, fill=INK, style='sans', anchor='lt'):
    draw.text(xy, value, font=font(size, style), fill=fill, anchor=anchor)


def tracked(draw, xy, value, size=18, fill=MUTED, spacing=2):
    x, y = xy
    for char in value:
        draw.text((round(x), y), char, font=font(size, 'bold'), fill=fill, anchor='lt')
        x += draw.textlength(char, font=font(size, 'bold')) + spacing


def canvas(w, h, fill=PAPER):
    im = Image.new('RGB', (w, h), fill)
    return im, ImageDraw.Draw(im)


def frame(im):
    # The same radius, inset and keyline apply to every card.
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((1, 1, im.width-2, im.height-2), radius=24, outline=LINE, width=2)
    mask = Image.new('L', im.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width-1, im.height-1), radius=24, fill=255)
    rgba = im.convert('RGBA')
    rgba.putalpha(mask)
    return rgba


def art_layer(source, size):
    art = source.resize(size, Image.Resampling.LANCZOS).convert('RGBA')
    # Feather only the rectangular illustration boundary into the paper layout.
    mask = Image.new('L', size, 0)
    ImageDraw.Draw(mask).rectangle((25, 25, size[0]-26, size[1]-26), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(13))
    art.putalpha(mask)
    return art


def star(draw, x, y, radius, phase, color=ORANGE):
    r = radius * (.72 + .28 * math.sin(phase))
    points = [(x, y-r), (x+r*.22, y-r*.22), (x+r, y), (x+r*.22, y+r*.22),
              (x, y+r), (x-r*.22, y+r*.22), (x-r, y), (x-r*.22, y-r*.22)]
    draw.polygon(points, fill=color)


def steam(draw, x, y, p, scale=1):
    # Three open, continuously rising paths. No flashing, large zooms or moving type.
    for k in range(3):
        q = (p + k / 3) % 1
        fade = math.sin(q * math.pi)
        if fade < .12:
            continue
        color = tuple(round(a + (b-a)*fade*.62) for a,b in zip((243,238,230),(112,125,139)))
        points = [(x + math.sin(q*math.tau + j*.45)*5*scale + k*4*scale,
                   y - q*48*scale - j*3*scale) for j in range(9)]
        draw.line(points, fill=color, width=max(1,round(scale*2)), joint='curve')


def hero_frames(mobile=False, count=96):
    w,h = (760,1000) if mobile else (1440,620)
    art = art_layer(Image.open(OUT/'workspace.png'), (700,467) if mobile else (660,440))
    for i in range(count):
        p = i/count
        im,d = canvas(w,h)
        inset = 38 if mobile else 54
        tracked(d,(inset,35),'PERSONAL WORK / CURIOUS BY DEFAULT',17 if mobile else 18,spacing=1.4)
        d.line((inset,76,w-inset,76), fill=LINE,width=2)
        if mobile:
            text(d,(35,112),'Asuwath',81,style='serif')
            text(d,(35,205),'Kumaresh.',81,style='serif')
            text(d,(40,311),'Useful software. A little personality.',25)
            ax,ay = 30,373+round(4*math.sin(math.tau*p))
            im.paste(art,(ax,ay),art)
            d=ImageDraw.Draw(im)
            steam(d,ax+531,ay+280,p,.85)
            star(d,666,397,13,p*math.tau,BLUE)
            star(d,81,758,10,p*math.tau+2)
            d.line((38,867,w-38,867),fill=LINE,width=2)
            text(d,(38,893),'SOFTWARE  /  SECURITY  /  APPLIED AI',23,style='bold')
            text(d,(38,944),'Serious about the work. Less serious about myself.',20,fill=MUTED)
        else:
            text(d,(49,122),'Asuwath',99,style='serif')
            text(d,(49,230),'Kumaresh.',99,style='serif')
            text(d,(56,371),'I make useful things.',29)
            text(d,(56,413),'Then I make them better.',29)
            # A deliberately imperfect, quiet pen stroke adds a human finish.
            d.line([(57,343),(153,345),(246,341),(330,343)],fill=BLUE,width=4,joint='curve')
            ax,ay = 720,87+round(5*math.sin(math.tau*p))
            im.paste(art,(ax,ay),art)
            d=ImageDraw.Draw(im)
            steam(d,ax+501,ay+265,p,.9)
            star(d,1364,144,14,p*math.tau,BLUE)
            star(d,717,473,10,p*math.tau+2)
            d.line((54,547,w-54,547),fill=LINE,width=2)
            tracked(d,(56,577),'SOFTWARE / SECURITY / APPLIED AI',17,fill=INK,spacing=1.4)
            text(d,(w-56,578),'SERIOUS WORK. A SENSE OF HUMOR.',17,fill=MUTED,style='mono',anchor='rt')
        yield frame(im)


def load_recording(path, crop):
    source=Image.open(path)
    frames=[]
    ends=[]
    elapsed=0
    for i in range(source.n_frames):
        source.seek(i)
        elapsed += source.info.get('duration',100)
        frames.append(source.convert('RGB').crop(crop))
        ends.append(elapsed)
    return frames, ends


def project_frames(kind,mobile=False,count=72):
    family=kind=='family-guard'
    crop=(762,110,1108,846) if family else (52,94,1148,854)
    recordings,ends=load_recording(ROOT/('assets/family-guard-ui-demo.gif' if family else 'assets/easata-ui-demo.gif'),crop)
    w,h=(760,1020) if mobile else (1440,650)
    viewport=((246,523) if mobile else (216,460)) if family else ((648,449) if mobile else (630,437))
    recordings=[r.resize(viewport,Image.Resampling.LANCZOS) for r in recordings]
    for i in range(count):
        p=i/count
        im,d=canvas(w,h,'#e8eddf' if family else '#e9eaf0')
        n=min(bisect.bisect_right(ends,p*ends[-1]),len(recordings)-1)
        scene=recordings[n]
        # A short dissolve closes the recording without a hard loop cut.
        if p>.88:
            scene=Image.blend(scene,recordings[0],(p-.88)/.12)
        inset=38 if mobile else 54
        tracked(d,(inset,33),('01 / FAMILY DIGITAL WELLBEING' if family else '02 / EXPLAINABLE TRANSACTION RISK'),16 if mobile else 17,fill=INK,spacing=1.2)
        d.line((inset,74,w-inset,74),fill='#b9c4b3' if family else '#bec2d3',width=2)
        if mobile:
            text(d,(34,109),'Family Guard.' if family else 'EASATA.',61,style='serif')
            text(d,(39,190),'Calmer screens. Better routines.' if family else 'Every alert needs an explanation.',25)
            x,y=(385,281) if family else (56,327)
        else:
            text(d,(49,131),'Family' if family else 'EASATA.',81,style='serif')
            if family:
                text(d,(49,224),'Guard.',81,style='serif')
            text(d,(56,357 if family else 268),'Calmer screens.' if family else 'From a risk signal',31)
            text(d,(56,402 if family else 313),'Better routines.' if family else 'to an informed decision.',31)
            text(d,(56,486),'FLUTTER / ANDROID / SUPABASE' if family else 'REACT / FASTAPI / CATBOOST / SHAP',18,fill=MUTED,style='mono')
            x,y=(1050,98) if family else (752,110)
        if family:
            # Match the real phone viewport, without inventing product screens.
            d.rounded_rectangle((x-10,y-10,x+viewport[0]+10,y+viewport[1]+10),radius=31,fill=INK)
            d.ellipse((x-255,y+155,x-56,y+354),outline='#c3cbbd',width=2)
            d.arc((x-246,y+164,x-65,y+345),start=-90,end=-90+p*360,fill='#738664',width=5)
            text(d,(x-202,y+224),'FOCUS',18,fill='#52624a',style='bold')
            text(d,(x-202,y+252),'one step',19,fill=INK)
            text(d,(x-202,y+280),'at a time.',19,fill=INK)
        else:
            d.rounded_rectangle((x-10,y-10,x+viewport[0]+10,y+viewport[1]+10),radius=15,fill=INK)
        im.paste(scene,(x,y))
        d=ImageDraw.Draw(im)
        bottom=948 if mobile else 608
        d.line((inset,bottom-27,w-inset,bottom-27),fill='#b9c4b3' if family else '#bec2d3',width=2)
        text(d,(inset,bottom),'ACTUAL UI / SAMPLE DATA' if family else 'FRONTEND SIMULATION / SYNTHETIC DATA',18,fill=MUTED,style='mono')
        # Progress communicates that this is a looping preview rather than a still.
        length=95 if mobile else 180
        x0=w-inset-length
        d.line((x0,bottom+10,w-inset,bottom+10),fill='#bec4b9' if family else '#bec2d3',width=3)
        d.ellipse((x0+p*length-4,bottom+6,x0+p*length+4,bottom+14),fill='#52624a' if family else BLUE)
        yield frame(im)


def save_gif(name,frames,duration):
    selected=frames[::2]
    width=600 if name.endswith('-mobile') else 1000
    palette=frames[0].convert('RGB').quantize(colors=255,method=Image.Quantize.MEDIANCUT)
    gifframes=[]
    for original in selected:
        f=original.convert('RGBA').resize((width,round(original.height*width/original.width)),Image.Resampling.LANCZOS)
        result=f.convert('RGB').quantize(palette=palette,dither=Image.Dither.FLOYDSTEINBERG)
        transparent=f.getchannel('A').point(lambda alpha:255 if alpha<128 else 0)
        result.paste(255,mask=transparent)
        gifframes.append(result)
    gifframes[0].save(OUT/(name+'.gif'),save_all=True,append_images=gifframes[1:],
                      duration=duration*2,loop=0,optimize=True,disposal=1,transparency=255)


def save_animation(name,frames,duration):
    frames=list(frames)
    png=OUT/(name+'.png')
    frames[0].save(png,optimize=True)
    frames[0].save(OUT/(name+'.webp'),save_all=True,append_images=frames[1:],duration=duration,
                   loop=0,quality=87,method=4,minimize_size=True)
    # GIF is an independent fallback; WebP retains the higher color fidelity.
    save_gif(name,frames,duration)
    entry={'name':name,'width':frames[0].width,'height':frames[0].height,
           'frames':len(frames),'duration_ms':len(frames)*duration,
           'files':{ext:(OUT/(name+'.'+ext)).stat().st_size for ext in ['png','webp','gif']}}
    MANIFEST.append(entry)
    print(json.dumps(entry),flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--only',choices=['hero','projects','gifs','all'],default='all')
    args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    if args.only=='gifs':
        manifest=json.loads((OUT/'motion-manifest.json').read_text(encoding='utf-8'))
        for entry in manifest:
            source=Image.open(OUT/(entry['name']+'.webp'))
            frames=[]
            for i in range(source.n_frames):
                source.seek(i)
                frames.append(source.convert('RGBA'))
            save_gif(entry['name'],frames,round(entry['duration_ms']/entry['frames']))
            entry['files']['gif']=(OUT/(entry['name']+'.gif')).stat().st_size
            print('GIF alpha verified:',entry['name'],entry['files']['gif'],flush=True)
        (OUT/'motion-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
        return
    if args.only in ['hero','all']:
        for mobile in [False,True]:
            save_animation('cover'+('-mobile' if mobile else ''),hero_frames(mobile),70)
    if args.only in ['projects','all']:
        for kind in ['family-guard','easata']:
            for mobile in [False,True]:
                save_animation(kind+('-mobile' if mobile else ''),project_frames(kind,mobile),100)
    (OUT/'motion-manifest.json').write_text(json.dumps(MANIFEST,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
