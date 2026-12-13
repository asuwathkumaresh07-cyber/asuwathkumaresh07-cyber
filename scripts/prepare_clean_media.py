"""Small direct-footage GIF accents and a quiet static portrait ID."""
from pathlib import Path
import base64,json,shutil,subprocess
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/profile';OUT.mkdir(parents=True,exist_ok=True)
metadata=json.loads((ROOT/'scripts/ultra_instinct_sources.json').read_text(encoding='utf-8'))
for slot,item in metadata['clips'].items():
    width={'hero':320,'training':240}.get(slot,192)
    filters=f'[0:v]fps=15,scale={width}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=sierra2_4a'
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-i',str(ROOT/item['mp4']),'-filter_complex',filters,'-loop','0',str(OUT/f'ui-{slot}.gif')],check=True)
    shutil.copy2(ROOT/item['poster'],OUT/f'ui-{slot}.png')
photo=base64.b64encode((ROOT/'assets/dragonball/ultra-instinct/portrait.png').read_bytes()).decode()
card=f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="280" viewBox="0 0 900 280" role="img" aria-label="Asuwath Kumaresh developer profile ID"><rect x="1" y="1" width="898" height="278" rx="12" fill="#161b22" stroke="#30363d"/><image href="data:image/png;base64,{photo}" x="20" y="20" width="240" height="240" preserveAspectRatio="xMidYMid meet"/><g font-family="Arial,sans-serif"><text x="292" y="58" font-size="19" fill="#8b949e">DEVELOPER PROFILE</text><text x="290" y="113" font-size="42" font-weight="700" fill="#f0f6fc">Asuwath Kumaresh</text><text x="292" y="153" font-size="23" fill="#c9d1d9">Software · Security · Applied AI</text><text x="292" y="203" font-size="23" fill="#79b8ff">Whatever077</text><text x="292" y="239" font-size="17" fill="#8b949e">Personal profile · Dragon Ball fan</text></g></svg>'''
(OUT/'developer-id.svg').write_text(card,encoding='utf-8',newline='\n')
print('Created five small GIF accents and static portrait ID.')
