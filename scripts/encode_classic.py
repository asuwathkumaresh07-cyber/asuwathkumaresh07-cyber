"""Package the classic Naruto hero and character-background heading GIFs."""
from pathlib import Path
import json
import sys
from PIL import Image

root=Path(__file__).resolve().parent.parent
config=json.loads((root/'scripts/classic_theme.json').read_text(encoding='utf-8'))
jobs=[('hero',120),('hero-mobile',120)]+[(f'headings/{h["id"]}{suffix}',80) for h in config for suffix in ('','-mobile')]+[('activity',80)]
if '--hero-only' in sys.argv:jobs=jobs[:2]
for name,count in jobs:
    files=sorted((root/'.classic-frames/render'/name).glob('*.png'));assert len(files)==count
    board=Image.new('RGB',(240*4,180*3),'#14151A')
    for i,file in enumerate(files[::max(1,count//12)][:12]):
        im=Image.open(file).convert('RGB');im.thumbnail((240,180));board.paste(im,((i%4)*240,(i//4)*180))
    palette=board.quantize(colors=96 if count==120 else 128)
    frames=[]
    for file in files:
        im=Image.open(file).convert('RGBA');matte=Image.new('RGB',im.size,'#14151A');matte.paste(im,mask=im.getchannel('A'))
        frames.append(matte.quantize(palette=palette,dither=Image.Dither.NONE))
    target=root/'assets/classic'/f'{name}.gif';target.parent.mkdir(parents=True,exist_ok=True)
    frames[0].save(target,save_all=True,append_images=frames[1:],duration=50,loop=0,optimize=True,disposal=1)
    print(f'{name}: {target.stat().st_size/1024:.0f} KiB',flush=True)
