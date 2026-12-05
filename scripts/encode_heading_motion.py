"""Export each code-rendered heading as an independently looping 20-fps GIF."""
from pathlib import Path
from PIL import Image
import json
import sys

root=Path(__file__).resolve().parent.parent
headings=json.loads((root/'scripts/heading_motion.json').read_text(encoding='utf-8'))
names=[h['id']+suffix for h in headings for suffix in ('','-mobile') if '--mobile-only' not in sys.argv or suffix]
for name in names:
    paths=sorted((root/'.heading-frames'/name).glob('*.png'))
    assert len(paths)==80
    palette=Image.open(paths[30]).convert('RGB').quantize(colors=96)
    frames=[]
    for source in paths:
        im=Image.open(source).convert('RGBA')
        matte=Image.new('RGB',im.size,'#073B2A')
        matte.paste(im,mask=im.getchannel('A'))
        frames.append(matte.quantize(palette=palette,dither=Image.Dither.NONE))
    output=root/'assets/headings'/f'{name}.gif'
    frames[0].save(output,save_all=True,append_images=frames[1:],duration=50,loop=0,disposal=1,optimize=True)
    print(f'{name}: {output.stat().st_size:,} bytes',flush=True)
