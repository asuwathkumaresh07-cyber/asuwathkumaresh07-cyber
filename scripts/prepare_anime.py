"""Unpack the source GIF for the animation compositor; keep its original timing."""
from pathlib import Path
from PIL import Image
import json

root = Path(__file__).resolve().parent.parent
source = root / 'assets/naruto-rasengan-source.gif'
folder = root / '.motion-v2/source'
folder.mkdir(parents=True, exist_ok=True)
frames = []
with Image.open(source) as gif:
    for i in range(gif.n_frames):
        gif.seek(i)
        name = f'{i:03}.png'
        gif.convert('RGBA').save(folder/name)
        frames.append({'file': name, 'duration': gif.info.get('duration',100)})
(folder/'frames.json').write_text(json.dumps(frames), encoding='utf-8')
print(f'Prepared {len(frames)} anime frames; {sum(x["duration"] for x in frames)} ms loop')
