"""Encode the code-rendered Naruto vector animation. Requires Pillow."""
from pathlib import Path
from PIL import Image
import os

root = Path(os.environ.get('PROFILE_ROOT', Path(__file__).resolve().parent.parent))
frames = []
palette = None
for source in sorted((root / '.naruto-frames').glob('*.png')):
    image = Image.open(source).convert('RGBA')
    matte = Image.new('RGB', image.size, '#073B2A')
    matte.paste(image, mask=image.getchannel('A'))
    if palette is None:
        palette = matte.quantize(colors=128)
    frames.append(matte.quantize(palette=palette, dither=Image.Dither.NONE))
assert len(frames) == 72
target = root / 'assets/naruto-debug-jutsu.gif'
frames[0].save(target, save_all=True, append_images=frames[1:], duration=[170,160,170]*24,
               loop=0, optimize=True, disposal=1)
print(f'GIF saved: {target.stat().st_size:,} bytes; {len(frames)} frames; 12 seconds')
