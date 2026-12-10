"""Verify every delivered motion variant, its fallback and its video container."""
from pathlib import Path
import json
import re
import subprocess
from PIL import Image
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/aot/eren-motion'
scenes=['hero-transformation','scout-id-video']+[s['id'] for s in json.loads((ROOT/'scripts/motion_scenes.json').read_text(encoding='utf-8'))]
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
manifest=[]
for scene in scenes:
    for suffix in ['', '-mobile']:
        id=scene+suffix
        entry={'id':id,'files':{}}
        for ext in ['gif','webp','mp4']:
            file=OUT/(id+'.'+ext)
            assert file.is_file() and file.stat().st_size>1000,file
            entry['files'][ext]={'bytes':file.stat().st_size}
            if ext in ['gif','webp']:
                assert file.stat().st_size<10*1024*1024,file
                with Image.open(file) as im:
                    assert im.is_animated and im.n_frames>=48,file
                    entry['files'][ext].update({'frames':im.n_frames,'width':im.width,'height':im.height})
                    im.seek(im.n_frames-1);im.load()
            else:
                subprocess.run([ffmpeg,'-v','error','-i',str(file),'-frames:v','1','-f','null','-'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        with Image.open(OUT/(id+'-still.png')) as im:im.verify()
        manifest.append(entry)
for id in ['family-guard','easata','recallmind','cybersentinel','daywell']:
    file=ROOT/'assets/aot/motion/demos'/(id+'.mp4')
    assert file.is_file() and file.stat().st_size>1000,file
    subprocess.run([ffmpeg,'-v','error','-i',str(file),'-frames:v','1','-f','null','-'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
readme=(ROOT/'README.md').read_text(encoding='utf-8')
for href in re.findall(r'href="(assets/[^"]+)"',readme):
    assert (ROOT/href).is_file(),href
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Verified 28 motion compositions, 56 animated images, 28 stills, 33 MP4 files, and all local media links.')
