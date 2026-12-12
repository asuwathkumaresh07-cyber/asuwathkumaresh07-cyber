"""Check generated SVGs and all relative README assets before publication."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
for path in (root / 'assets' / 'aot').glob('*.svg'):
    ET.parse(path)
readme = (root / 'README.md').read_text(encoding='utf-8')
for path in re.findall(r'(?:src|srcset)="([^"#]+)"', readme):
    if not path.startswith(('https://', 'http://')):
        assert (root / path.split('?', 1)[0]).is_file(), path
for name in ['family-guard', 'easata', 'recallmind', 'cybersentinel', 'daywell']:
    original = (root / 'README.original.md').read_text(encoding='utf-8')
    block = original.split(f'<a name="{name}"></a>', 1)[1].split('<a name=', 1)[0]
    content = re.sub(r'^\s*<h3>.*?</h3>\s*', '', block, flags=re.S).strip()
    content = re.sub(r'(src|srcset)="([^"]+)\.gif"', r'\1="\2.png"', content)
    content = content.replace('src="https://raw.githubusercontent.com/asuwathkumaresh07-cyber/recallmind/main/docs/images/recallmind-demo.png"','src="assets/dragonball/project-stills/recallmind.png"')
    assert content in readme, f'Project section changed: {name}'
assert 'assets/classic/' not in readme
print('SVG XML, local assets, and five preserved project sections verified.')
