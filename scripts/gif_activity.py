"""Animated GIF activity boards using the same safe route and Kurama geometry."""
from pathlib import Path
from datetime import date
import math
from PIL import Image, ImageDraw, ImageFont
from dragon_path import plan_dragon
from leetcode_snake import stats
from kurama_art import tail_outline, growth, BODY_RECT
from functools import lru_cache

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

MOTION_FRAMES=64
MOTION_RECT=(-62,-29,80,44)

@lru_cache(maxsize=64)
def body_pose(frame):
    """A continuous mesh keeps the coat connected while joints and chest move."""
    source=Image.open(ROOT/'assets/aot/live/kurama-body.png').convert('RGBA').resize((272,136),Image.Resampling.LANCZOS)
    canvas=Image.new('RGBA',(320,176));canvas.alpha_composite(source,(24,20))
    phase=frame/MOTION_FRAMES*math.tau
    def motion(x,y):
        u=(x-24)/272;v=(y-20)/136
        # Head follows a different rhythm from the shoulders; the chest breathes.
        neck=max(0,min(1,(u-.65)/.22))
        dx=math.sin(phase)*1.8*(1-neck)
        dy=math.sin(phase*2)*2 + math.sin(phase)*2.2*(v-.55) + neck*math.sin(phase+.5)*(u-.65)*12
        leg=max(0,min(1,(v-.52)/.45))**1.4
        # Four paw phases alternate diagonally, with lift during the swing phase.
        for center,offset in [(.10,0),(.35,math.pi),(.57,math.pi),(.83,0)]:
            influence=math.exp(-((u-center)/.095)**2)*leg
            stride=phase+offset
            dx+=math.sin(stride)*10*influence
            dy-=max(0,math.cos(stride))*7*influence
        return x-dx,y-dy
    mesh=[]
    for y in range(0,176,8):
        for x in range(0,320,8):
            box=(x,y,x+8,min(176,y+8));a,b,c,d=(motion(x,y),motion(x,box[3]),motion(x+8,box[3]),motion(x+8,y))
            mesh.append((box,(*a,*b,*c,*d)))
    return canvas.transform(canvas.size,Image.Transform.MESH,mesh,Image.Resampling.BICUBIC)

def actor(body,travel,eaten,facing,scale):
    # Render locally at3x, then downsample: smooth thick fur outlines at GIF scale.
    aa=3;tile=Image.new('RGBA',(270*aa,210*aa));d=ImageDraw.Draw(tile);cx,cy=190,105
    for index in range(9):
        points=tail_outline(index,travel)
        pts=[(round((cx+x)*aa),round((cy+y)*aa)) for x,y in points]
        colours=['#fa9d35','#f58b24','#ed8120','#f79526','#ffa83d','#ee8721','#ff9c2c','#e77a1c','#f69b30']
        d.polygon(pts,fill=colours[index],outline='#974617',width=round(.7*aa))
        # Short strokes follow the curved coat, never a full leaf-like centre vein.
        for start in [4,8,12,16]:
            for side,colour in [(-.34,'#b65b1e'),(.30,'#ffc16a')]:
                stroke=[]
                for k in range(start,start+3):
                    a,b=points[k],points[41-k]
                    weight=side*(.4+.6*(k-start)/2)
                    stroke.append((round((cx+(a[0]+b[0])/2+(a[0]-b[0])*weight)*aa),round((cy+(a[1]+b[1])/2+(a[1]-b[1])*weight)*aa)))
                d.line(stroke,fill=colour,width=max(1,round(.5*aa)),joint='curve')
    x,y,w,h=MOTION_RECT
    frame=round((travel*.48/math.tau%1)*MOTION_FRAMES)%MOTION_FRAMES
    patch=body_pose(frame).resize((round(w*aa),round(h*aa)),Image.Resampling.LANCZOS)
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
    # Keep the fox breathing and wagging after the last real active day is eaten.
    # Its head position, recorded count and growth remain fixed during this rest.
    last_pos,last_travel,last_eaten,last_direction=poses[-1]
    poses.extend((last_pos,last_travel+i*.25,last_eaten,last_direction) for i in range(1,53))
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
        durations=[50]*len(frames)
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
