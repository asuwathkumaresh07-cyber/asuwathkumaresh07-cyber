"""Decode the bundled, source-attributed Ultra Instinct clips for Canvas authoring."""
from pathlib import Path
import json
import subprocess
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
metadata=json.loads((ROOT/'scripts/ultra_instinct_sources.json').read_text(encoding='utf-8'))
for slot,item in metadata['clips'].items():
    destination=ROOT/'.preview/ui-frames'/slot
    destination.mkdir(parents=True,exist_ok=True)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-i',str(ROOT/item['mp4']),'-vf','fps=20','-start_number','0',str(destination/'%04d.png')],check=True)
    (destination/'frames.json').write_text(json.dumps([p.name for p in sorted(destination.glob('*.png'))]),encoding='utf-8')
    print(slot,'frames prepared',flush=True)
