"""Check all delivered Dragon Ball animation formats and native video containers."""
from pathlib import Path
import json,subprocess
from PIL import Image
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/dragonball/motion'
scenes=['hero','developer-card']+[s['id'] for s in json.loads((ROOT/'scripts/db_scenes.json').read_text(encoding='utf-8'))]
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe();manifest=[]
for scene in scenes:
    for suffix in ['', '-mobile']:
        id=scene+suffix;entry={'id':id,'files':{}}
        for ext in ['gif','webp','mp4']:
            file=OUT/(id+'.'+ext)
            if not file.is_file() or file.stat().st_size<1000:raise ValueError('Missing media: '+str(file))
            entry['files'][ext]={'bytes':file.stat().st_size}
            if ext in ['gif','webp']:
                if file.stat().st_size>=10*1024*1024:raise ValueError('Image exceeds size budget: '+str(file))
                with Image.open(file) as im:
                    if not im.is_animated or im.n_frames<48:raise ValueError('Not enough animation frames: '+str(file))
                    entry['files'][ext].update({'width':im.width,'height':im.height,'frames':im.n_frames})
                    im.seek(im.n_frames-1);im.load()
            else:
                subprocess.run([ffmpeg,'-v','error','-i',str(file),'-frames:v','1','-f','null','-'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        with Image.open(OUT/(id+'-still.png')) as im:
            entry['still']={'width':im.width,'height':im.height};im.verify()
        manifest.append(entry)
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Verified 28 Dragon Ball compositions, 56 animated images, 28 stills, and 28 native MP4 clips.')
