"""Download credited animation sources and encode genuine project demos."""
from pathlib import Path
from urllib.request import urlopen
import json
import subprocess
import shutil
import time
import sys
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'.preview/aot-source'
SOURCE.mkdir(parents=True,exist_ok=True)
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
def download(url,dest):
    for attempt in range(3):
        try:
            temp=dest.with_suffix(dest.suffix+'.part')
            with urlopen(url,timeout=90) as response,temp.open('wb') as stream:
                shutil.copyfileobj(response,stream)
            temp.replace(dest)
            return
        except OSError:
            if attempt==2:raise
            time.sleep(2**attempt)
sources={name:entry['url'] for name,entry in json.loads((ROOT/'scripts/eren_sources.json').read_text(encoding='utf-8')).items()}
for name,url in sources.items():
    if not (SOURCE/name).exists():
        download(url,SOURCE/name)
if not (SOURCE/'scouts.mp4').exists():
    subprocess.run([ffmpeg,'-y','-v','error','-i',str(ROOT/'assets/aot/scouts.gif'),'-an','-c:v','libx264','-pix_fmt','yuv420p',str(SOURCE/'scouts.mp4')],check=True)
for name in ['eren','eren-titan','eren-forward']:
    frames=SOURCE/(name+'-frames');frames.mkdir(exist_ok=True)
    if not (frames/'frames.json').exists():
        subprocess.run([ffmpeg,'-y','-v','error','-i',str(SOURCE/(name+'.mp4')),'-t','6','-vf','fps=20',str(frames/'%04d.png')],check=True)
        files=sorted(p.name for p in frames.glob('*.png'))
        if not files:raise ValueError('No decoded frames for '+name)
        (frames/'frames.json').write_text(json.dumps(files),encoding='utf-8')
    print(name,'decoded source frames ready',flush=True)
if '--sources-only' in sys.argv:sys.exit(0)
demos={
    'family-guard':ROOT/'assets/family-guard-ui-demo.gif',
    'easata':ROOT/'assets/easata-ui-demo.gif',
    'recallmind':'https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.gif',
    'cybersentinel':'https://raw.githubusercontent.com/asuwathkumaresh07-cyber/CyberSentinel/main/docs/assets/detection-workflow.gif',
    'daywell':'https://raw.githubusercontent.com/asuwathkumaresh07-cyber/FocusFlow/main/docs/assets/daywell-motion.gif',
}
dest=ROOT/'assets/aot/motion/demos';dest.mkdir(parents=True,exist_ok=True)
for id,source in demos.items():
    if isinstance(source,str):
        file=SOURCE/(id+'.gif')
        valid=False
        if file.exists():
            try:
                from PIL import Image
                with Image.open(file) as im:
                    im.seek(im.n_frames-1);im.load()
                valid=True
            except (OSError,EOFError):pass
        if not valid:
            download(source,file)
    else:
        file=source
    subprocess.run([ffmpeg,'-y','-v','error','-i',str(file),'-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-an','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(dest/(id+'.mp4'))],check=True)
    print(id,'project video ready',flush=True)
