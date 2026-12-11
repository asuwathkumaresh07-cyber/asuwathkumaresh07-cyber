"""Optimize Dragon Ball GIF fallbacks under GitHub's image-size budget."""
from pathlib import Path
import subprocess
from PIL import Image
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/dragonball/motion'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
for file in OUT.glob('*.gif'):
    if file.stat().st_size<9*1024*1024:continue
    with Image.open(file) as source:old_width=source.width
    frames=ROOT/'.preview/db-motion-frames'/file.stem/'%04d.png'
    choices=[(560,12),(500,10),(440,8)] if '-mobile' in file.stem else [(1000,12),(900,10),(800,8)]
    for width,fps in choices:
        width=min(width,old_width)
        filters=f'[0:v]fps={fps},scale={width}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=224:stats_mode=diff[p];[b][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle'
        subprocess.run([ffmpeg,'-y','-v','error','-framerate','20','-i',str(frames),'-filter_complex',filters,'-loop','0',str(file)],check=True)
        if file.stat().st_size<9*1024*1024:break
    if file.stat().st_size>=10*1024*1024:raise ValueError('GIF exceeds size budget: '+str(file))
    print(file.name,round(file.stat().st_size/1024/1024,2),'MiB',flush=True)
