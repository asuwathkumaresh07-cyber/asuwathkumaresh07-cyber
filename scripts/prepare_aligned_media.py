"""Restore the original moving Naruto cover and align project clips in GIF frames."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageOps

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/naruto/gif'

def encode(source,target,frame_size=None):
    frames=[];durations=[]
    with Image.open(source) as clip:
        for n in range(clip.n_frames):
            clip.seek(n);im=clip.convert('RGB')
            if frame_size:
                canvas=Image.new('RGB',frame_size,'#14151a')
                fitted=ImageOps.contain(im,(frame_size[0]-12,frame_size[1]-12),Image.Resampling.LANCZOS)
                canvas.paste(fitted,((canvas.width-fitted.width)//2,(canvas.height-fitted.height)//2))
                draw=ImageDraw.Draw(canvas)
                draw.rounded_rectangle((0,0,canvas.width-1,canvas.height-1),radius=10,outline='#79502f',width=2)
                for x,y,sx,sy in [(1,1,1,1),(canvas.width-2,1,-1,1),(1,canvas.height-2,1,-1),(canvas.width-2,canvas.height-2,-1,-1)]:
                    draw.line((x,y,x+sx*23,y),fill='#ff8a1f',width=3)
                    draw.line((x,y,x,y+sy*16),fill='#ff8a1f',width=3)
                im=canvas
            frames.append(im);durations.append(clip.info.get('duration',50))
    samples=[frames[n] for n in range(0,len(frames),max(1,len(frames)//12))][:12]
    atlas=Image.new('RGB',(160*len(samples),100))
    for i,sample in enumerate(samples):atlas.paste(ImageOps.fit(sample,(160,100)),(160*i,0))
    palette=atlas.quantize(colors=256)
    # Reserve the three authored colours so fine orange frame edges stay orange.
    palette.putpalette(palette.getpalette()[:253*3]+[255,138,31,20,21,26,244,226,180])
    encoded=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
    target.parent.mkdir(parents=True,exist_ok=True)
    encoded[0].save(target,save_all=True,append_images=encoded[1:],duration=durations,loop=0,optimize=True,disposal=1)
    encoded[0].save(target.with_name(target.stem+'-still.gif'))
    print(target.name,len(frames),'frames',target.stat().st_size,'bytes',flush=True)

if __name__=='__main__':
    for suffix in ['','-mobile']:
        encode(ROOT/f'assets/classic/hero{suffix}.webp',OUT/f'classic-entrance{suffix}.gif')
    for project in json.loads((ROOT/'scripts/naruto_projects.json').read_text(encoding='utf-8')):
        encode(ROOT/project['gif'],OUT/('project-'+project['id']+'.gif'),(480,270))
