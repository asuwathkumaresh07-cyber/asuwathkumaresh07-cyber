"""Export lighter animated WebP images while retaining the requested GIF fallbacks."""
from pathlib import Path
import json
import sys
from PIL import Image,features

assert features.check('webp'),'Pillow needs WebP support for optimized animations'
root=Path(__file__).resolve().parent.parent
config=json.loads((root/'scripts/classic_theme.json').read_text(encoding='utf-8'))
jobs=[('hero',120),('hero-mobile',120)]+[(f'headings/{h["id"]}{suffix}',80) for h in config for suffix in ('','-mobile')]+[('activity',80)]
if '--hero-only' in sys.argv:jobs=jobs[:2]
for name,count in jobs:
    files=sorted((root/'.classic-frames/render'/name).glob('*.png'));assert len(files)==count
    frames=[]
    for file in files:
        im=Image.open(file).convert('RGBA');matte=Image.new('RGB',im.size,'#14151A');matte.paste(im,mask=im.getchannel('A'))
        if name=='hero':matte=matte.resize((1024,444),Image.Resampling.LANCZOS)
        elif name=='hero-mobile':matte=matte.resize((640,764),Image.Resampling.LANCZOS)
        frames.append(matte)
    target=root/'assets/classic'/f'{name}.webp'
    frames[0].save(target,save_all=True,append_images=frames[1:],duration=50,loop=0,quality=80 if name.startswith('hero') else 84,method=4 if name.startswith('hero') else 0,allow_mixed=False,minimize_size=name.startswith('hero'))
    print(f'{name}.webp: {target.stat().st_size/1024:.0f} KiB',flush=True)
