"""Package the rendered motion design into responsive GitHub GIFs."""
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent
for name in ['hero-motion-v2', 'hero-mobile-v2']:
    sources = sorted((root / '.motion-v2' / name).glob('*.png'))
    assert len(sources) == 120
    # Sample a shared palette across the full loop to prevent flickering colours.
    thumbs=[]
    for source in sources[::10]:
        im=Image.open(source).convert('RGB')
        im.thumbnail((240,164))
        thumbs.append(im)
    board=Image.new('RGB',(240*4,164*3),'#073B2A')
    for i,thumb in enumerate(thumbs):
        board.paste(thumb,((i%4)*240,(i//4)*164))
    palette=board.quantize(colors=192)
    frames=[]
    for source in sources:
        image=Image.open(source).convert('RGBA')
        matte=Image.new('RGB',image.size,'#073B2A')
        matte.paste(image,mask=image.getchannel('A'))
        frames.append(matte.quantize(palette=palette,dither=Image.Dither.NONE))
    target=root/'assets'/f'{name}.gif'
    frames[0].save(target,save_all=True,append_images=frames[1:],duration=50,loop=0,optimize=True,disposal=1)
    print(f'{target.name}: {target.stat().st_size/1024/1024:.2f} MiB / 120 frames / 20 fps',flush=True)
