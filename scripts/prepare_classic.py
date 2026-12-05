"""Download credited character GIFs and unpack source frames for compositing."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json
import shutil
import urllib.request
from PIL import Image

root=Path(__file__).resolve().parent.parent
out=root/'assets/classic/source';out.mkdir(parents=True,exist_ok=True)
urls={
    'kakashi':'https://media1.tenor.com/m/rcQEXGkkjikAAAAd/kakashi-kakashi-hatake.gif',
    'sasuke':'https://media1.tenor.com/m/jplxEiVfX1UAAAAd/sasuke-naruto.gif',
}
def download(item):
    name,url=item
    if (out/f'{name}.gif').is_file():return
    with urllib.request.urlopen(url,timeout=90) as response:(out/f'{name}.gif').write_bytes(response.read())
with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(download,urls.items()))
shutil.copyfile(root/'assets/naruto-rasengan-source.gif',out/'naruto.gif')
shutil.copyfile(root/'assets/naruto-reaction-v2.gif',out/'naruto-smile.gif')
for name in ['naruto','naruto-smile','kakashi','sasuke']:
    work=root/'.classic-frames/source'/name;work.mkdir(parents=True,exist_ok=True)
    frames=[]
    with Image.open(out/f'{name}.gif') as im:
        for i in range(im.n_frames):
            im.seek(i);file=f'{i:03}.png';im.convert('RGBA').save(work/file)
            frames.append({'file':file,'duration':im.info.get('duration',100)})
        im.seek(im.n_frames//2);im.convert('RGB').save(work/'preview.png')
        print(f'{name}: {im.n_frames} frames, {im.size}',flush=True)
    (work/'frames.json').write_text(json.dumps(frames),encoding='utf-8')
