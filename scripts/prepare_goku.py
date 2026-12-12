"""Download and prepare the selected native-resolution solo Goku loop."""
from pathlib import Path
from urllib.request import Request,urlopen
import hashlib,json,subprocess
import imageio_ffmpeg
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
meta=json.loads((ROOT/'scripts/goku_source.json').read_text(encoding='utf-8'))
cache=ROOT/'.preview/db-source';cache.mkdir(parents=True,exist_ok=True)
source=cache/'goku-original.gif'
if not source.exists():
    source.write_bytes(urlopen(Request(meta['media_url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
if hashlib.sha256(source.read_bytes()).hexdigest()!=meta['source_sha256']:
    raise ValueError('Source changed; inspect it and update the recorded source before rebuilding.')
with Image.open(source) as im:
    if im.size!=(meta['source_width'],meta['source_height']) or im.n_frames!=meta['source_frames']:
        raise ValueError('Unexpected native source dimensions or frame count.')
output=ROOT/'assets/dragonball/goku';output.mkdir(parents=True,exist_ok=True)
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
subprocess.run([ffmpeg,'-y','-v','error','-i',str(source),'-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-an','-movflags','+faststart',str(output/'goku.mp4')],check=True)
subprocess.run([ffmpeg,'-y','-v','error','-ss',str(meta['poster_time_seconds']),'-i',str(source),'-frames:v','1',str(output/'goku-still.png')],check=True)
frames=cache/'goku-frames';frames.mkdir(exist_ok=True)
subprocess.run([ffmpeg,'-y','-v','error','-i',str(source),'-vf','fps=20',str(frames/'%04d.png')],check=True)
(frames/'frames.json').write_text(json.dumps(sorted(p.name for p in frames.glob('*.png'))),encoding='utf-8')
print('Prepared native 889x500 solo Goku source, H.264 MP4, poster, and 73 frames.')
