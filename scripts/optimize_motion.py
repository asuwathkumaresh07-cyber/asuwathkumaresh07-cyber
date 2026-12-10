"""Keep GIF fallbacks below GitHub image limits; MP4s retain full resolution."""
from pathlib import Path
import subprocess
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/aot/eren-motion'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
for file in OUT.glob('*.gif'):
    if file.stat().st_size<9*1024*1024:continue
    frames=ROOT/'.preview/eren-motion-frames'/file.stem/'%04d.png'
    settings=[(480,12),(440,10),(400,8)] if '-mobile' in file.stem else [(1000,12),(900,10),(800,8)]
    for width,fps in settings:
        filters=f'[0:v]fps={fps},scale={width}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=224:stats_mode=diff[p];[b][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle'
        subprocess.run([ffmpeg,'-y','-v','error','-framerate','20','-i',str(frames),'-filter_complex',filters,'-loop','0',str(file)],check=True)
        if file.stat().st_size<9*1024*1024:break
    assert file.stat().st_size<10*1024*1024,file
    print(file.name,'optimized to',round(file.stat().st_size/1024/1024,2),'MiB',flush=True)
