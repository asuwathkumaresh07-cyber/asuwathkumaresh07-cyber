"""Animated GIF activity boards using the same safe route and Kurama geometry."""
from pathlib import Path
from datetime import date
import math
from PIL import Image, ImageDraw, ImageFont
from dragon_path import plan_dragon
from leetcode_snake import stats
from kurama_art import tail_outline, growth, BODY_RECT

ROOT=Path(__file__).resolve().parents[1]
INK='#14151a'; PAPER='#f4e2b4'; ORANGE='#ff8a1f'

def font(size,bold=False):
    for file in [Path('C:/Windows/Fonts')/('arialbd.ttf' if bold else 'arial.ttf'),Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]:
        if file.exists():return ImageFont.truetype(str(file),size)
    return ImageFont.load_default(size=size)

def background(snapshot,plan,mobile):
    w,h=(700,500) if mobile else (1200,450)
    im=Image.new('RGB',(w*2,h*2),INK);d=ImageDraw.Draw(im)
    def rect(box,fill,outline=None,r=0):d.rounded_rectangle(tuple(round(v*2) for v in box),radius=r*2,fill=fill,outline=outline,width=2)
    def text(x,y,s,size=16,fill=PAPER,bold=False):d.text((x*2,y*2),str(s),font=font(size*2,bold),fill=fill)
    rect((1,1,w-2,h-2),INK,'#665238',18)
    rect((25,1,w-25,4),ORANGE,r=1)
    text(30,22,snapshot['provider'].upper()+' / KURAMA TRAINING LOG',14,ORANGE,True)
    text(30,52,snapshot['username'],25 if mobile else 30,bold=True)
    metrics=stats(snapshot['submissions'],date.fromisoformat(snapshot['date']))
    labels=['CURRENT STREAK','LONGEST / 365 DAYS','ACTIVE DAYS','SUBMISSIONS' if snapshot['provider'].upper()=='LEETCODE' else 'CONTRIBUTIONS']
    for i,(value,label) in enumerate(zip(metrics,labels)):
        x=30+(i%2)*326 if mobile else 32+i*286;y=100+(i//2)*88 if mobile else 102;tw=314 if mobile else 272
        rect((x,y,x+tw,y+78),'#27221d' if i==0 else '#202024','#835323' if i==0 else '#393533',8)
        text(x+17,y+9,f'{value:,}',38,ORANGE if i==0 else PAPER,True);text(x+17,y+53,label,14)
    ox,oy,pitch,size=(40,320,12,9) if mobile else (64,230,21,16)
    text(30,oy-43,f'{len(plan["foods"])} active days / Kurama grows {growth(0):.2f} to {growth(len(plan["foods"])):.2f}x',14,ORANGE)
    rect((ox-14,oy-13,ox+(plan['columns']-1)*pitch+size+14,oy+6*pitch+size+13),'#191a1e','#3b3430',9)
    for x in range(plan['columns']):
        for y in range(7):rect((ox+x*pitch,oy+y*pitch,ox+x*pitch+size,oy+y*pitch+size),'#2a2929',r=2)
    text(30,h-45,f'{plan["from"]} to {snapshot["date"]} / UTC',13)
    stamp=snapshot['fetched_at']+(' / SAVED SNAPSHOT' if snapshot.get('verification_status')=='retained_snapshot' else '')
    text(30,h-23,'FETCHED '+stamp,11)
    return im.resize((w,h),Image.Resampling.LANCZOS),(ox,oy,pitch,size)

def actor(body,travel,eaten,facing,scale):
    # Render locally at3x, then downsample: smooth thick fur outlines at GIF scale.
    aa=3;tile=Image.new('RGBA',(270*aa,210*aa));d=ImageDraw.Draw(tile);cx,cy=190,105
    for index in range(9):
        points=tail_outline(index,travel)
        pts=[(round((cx+x)*aa),round((cy+y)*aa)) for x,y in points]
        colours=['#ffb64d','#fa9b29','#ed8120','#f79526','#ffc467','#ee8721','#ffac3b','#e77a1c','#f69b30']
        d.polygon(pts,fill=colours[index],outline='#71330f',width=2*aa)
    x,y,w,h=BODY_RECT
    patch=body.resize((round(w*aa),round(h*aa)),Image.Resampling.LANCZOS)
    tile.alpha_composite(patch,(round((cx+x)*aa),round((cy+y)*aa)))
    # Small body bob follows forward distance and freezes with the fox.
    tile=tile.resize((max(1,round(270*scale)),max(1,round(210*scale))),Image.Resampling.LANCZOS)
    anchor=(round(cx*scale),round(cy*scale))
    if facing<0:tile=tile.transpose(Image.Transpose.FLIP_LEFT_RIGHT);anchor=(tile.width-anchor[0],anchor[1])
    return tile,anchor

def write_activity_gifs(snapshot,output_dir):
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    plan=plan_dragon(snapshot['submissions'],date.fromisoformat(snapshot['date']))
    body=Image.open(ROOT/'assets/aot/live/kurama-body.png').convert('RGBA')
    source=plan['frames'];provider=snapshot['provider'].lower()
    # Interpolate three samples per safe move. Counts change only on actual arrival.
    poses=[];facing=1
    for i,f in enumerate(source):
        end=source[min(i+1,len(source)-1)]
        dx=end['head'][0]-f['head'][0]
        if dx:facing=1 if dx>0 else -1
        for sub in range(3 if i<len(source)-1 else 1):
            t=sub/3;pos=[f['head'][a]*(1-t)+end['head'][a]*t for a in (0,1)]
            poses.append((pos,i+t,f['eaten'],facing))
    if len(poses)<2:
        poses=[(source[0]['head'],i*.08,0,1) for i in range(36)]
    foods=plan['foods'];arrival={f['ate']:f['eaten'] for f in source if f['ate']}
    jobs=[]
    for mobile in [False,True]:
        base,(ox,oy,pitch,size)=background(snapshot,plan,mobile)
        target_width=650 if mobile else 850;ratio=target_width/base.width
        sample=base.copy();sample.paste(body.resize((200,100)),(base.width-220,5),body.resize((200,100)))
        palette=sample.quantize(colors=192)
        frames=[]
        for pos,travel,eaten,direction in poses:
            image=base.copy().convert('RGBA');draw=ImageDraw.Draw(image)
            for food in foods:
                if eaten>=arrival.get(food['date'],10**9):continue
                x=ox+food['x']*pitch+size/2;y=oy+food['y']*pitch+size/2;r=size*.42
                draw.ellipse((x-r,y-r,x+r,y+r),fill=ORANGE)
                draw.line((x-r*.45,y,x+r*.45,y),fill=INK,width=1);draw.line((x,y-r*.45,x,y+r*.45),fill=INK,width=1)
            scale=.70*pitch/21*growth(eaten);fox,anchor=actor(body,travel,eaten,direction,scale)
            image.alpha_composite(fox,(round(ox+pos[0]*pitch+size/2-anchor[0]),round(oy+pos[1]*pitch+size/2-anchor[1])))
            frame=image.convert('RGB').resize((target_width,round(base.height*ratio)),Image.Resampling.LANCZOS).quantize(palette=palette,dither=Image.Dither.NONE)
            frames.append(frame)
        durations=[50]*len(frames);durations[-1]=2600
        suffix='-mobile' if mobile else ''
        normal=output_dir/(provider+'-snake'+suffix+'.gif');still=output_dir/(provider+'-calendar'+suffix+'.gif')
        temp=normal.with_suffix('.tmp');frames[0].save(temp,format='GIF',save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=1);temp.replace(normal)
        frames[0].save(still,format='GIF',optimize=True)
        jobs.append(normal)
        print(normal.name,len(frames),'frames',normal.stat().st_size,'bytes',flush=True)
    return jobs

if __name__=='__main__':
    import json
    for name in ['github','leetcode']:
        p=ROOT/'assets/aot/live'/(name+'.json')
        write_activity_gifs(json.loads(p.read_text(encoding='utf-8')),p.parent)
