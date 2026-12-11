from pathlib import Path
from urllib.request import urlopen
import json,re,shutil,subprocess,time
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'.preview/db-source';OUT.mkdir(parents=True,exist_ok=True)
PAGES={
 'duo':'https://tenor.com/view/broken-goku-vegeta-the-table-funny-memes-gif-6621589094510262030',
 'squad':'https://tenor.com/view/gohan-krillin-piccolo-anime-dbz-gif-17826400',
 'training':'https://tenor.com/en-GB/view/gohan-piccolo-clothes-beam-super-hero-dragon-ball-gif-25846968',
 'dance':'https://tenor.com/view/dancing-goku-dragon-ball-vegeta-lol-gif-16699723',
}
manifest={}
for name,page in PAGES.items():
    path=OUT/(name+'.mp4')
    for attempt in range(3):
        try:
            with urlopen(page,timeout=45) as response:html=response.read().decode()
            urls=re.findall(r'https://media.tenor.com/[^\s<>"\\]+?\.mp4',html)
            if not urls:raise ValueError('No MP4 source: '+page)
            manifest[name]={'page':page,'url':urls[0]}
            if not path.exists():
                with urlopen(urls[0],timeout=60) as response,path.open('wb') as stream:shutil.copyfileobj(response,stream)
            break
        except OSError:
            if attempt==2:raise
            time.sleep(2**attempt)
    frames=OUT/(name+'-frames');frames.mkdir(exist_ok=True)
    if not (frames/'frames.json').exists():
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-i',str(path),'-t','6','-vf','fps=20',str(frames/'%04d.png')],check=True)
        (frames/'frames.json').write_text(json.dumps(sorted(p.name for p in frames.glob('*.png'))),encoding='utf-8')
    print(name,'Dragon Ball footage ready',flush=True)
(ROOT/'scripts/dragonball_sources.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
