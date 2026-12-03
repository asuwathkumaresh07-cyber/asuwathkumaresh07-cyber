"""Export recorded project UI frames into profile-ready GIFs, without inventing UI."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
from render_profile import font

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
BG = '#0b0813'
WHITE = '#fff6df'
MUTED = '#bba4cd'
LIME = '#d7ff3f'
PINK = '#ff69c7'


def export(frames, name, poster=0):
    # A shared palette across representative screens keeps UI colors stable.
    palette_source = Image.new('RGB', (600, 440*3))
    for row, index in enumerate([0, len(frames)//2, len(frames)-1]):
        palette_source.paste(frames[index].resize((600,440)), (0,row*440))
    palette = palette_source.quantize(colors=256)
    indexed = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    indexed[0].save(OUT/f'{name}.gif', save_all=True, append_images=indexed[1:], duration=170,
                    loop=0, disposal=1, optimize=True)
    frames[poster].save(OUT/f'{name}.png')
    print(name, len(frames), 'captured frames', (OUT/f'{name}.gif').stat().st_size, 'bytes')


def canvas(title, subtitle, accent):
    image = Image.new('RGB', (1200,880), BG)
    d = ImageDraw.Draw(image)
    d.rounded_rectangle((1,1,1198,878),radius=20,outline='#49345b',width=2)
    d.text((28,18), title, font=font(18,bold=True),fill=accent)
    d.text((28,850),subtitle,font=font(14),fill=MUTED)
    return image


def phone(image, screen, x, y):
    d = ImageDraw.Draw(image)
    shot = ImageOps.contain(screen,(320,674),Image.Resampling.LANCZOS)
    d.rounded_rectangle((x-7,y-8,x+shot.width+7,y+shot.height+8),radius=19,fill='#2f2340',outline='#655270',width=2)
    image.paste(shot,(x,y))


def family():
    paths = sorted((ROOT/'captures/family').glob('*.png'))
    home = Image.open(next(p for p in paths if 'companion' in p.name)).convert('RGB')
    frames = []
    names = {'companion': ('A buddy.\nA little structure.', 'Animated companion + daily actions'),
             'learning': ('Curiosity,\nwith a purpose.', 'Learning quest / real app dialog'),
             'focus': ('One task.\nA calmer pace.', 'Focus timer / real app dialog'),
             'activity': ('Screen time,\nmade visible.', 'Daily activity / sample usage data'),
             'hourly': ('A closer look\nat the day.', 'Hourly activity / sample usage data')}
    for path in paths:
        scene = path.stem.split('-',1)[1]
        title, caption = names[scene]
        image = canvas('FAMILY GUARD / ORIGINAL FLUTTER UI', 'Rendered from the project\'s actual widgets with sample data. Android services are not exercised in this preview.',LIME)
        d = ImageDraw.Draw(image)
        d.text((38,135),'FAMILY\nGUARD',font=font(58,bold=True),fill=WHITE,spacing=0)
        d.text((40,330),title,font=font(25,bold=True),fill=LIME,spacing=8)
        d.text((40,455),'Companion.\nLearning.\nFocus.\nActivity.',font=font(22),fill=MUTED,spacing=15)
        d.text((40,739),'ACTUAL UI.\nA LITTLE MORE PERSONALITY.',font=font(12,mono=True),fill=PINK,spacing=9)
        phone(image,home,430,130)
        phone(image,Image.open(path).convert('RGB'),818,130)
        d.text((430,90),'CHILD COMPANION',font=font(14,mono=True),fill=MUTED)
        d.text((818,90),scene.upper(),font=font(14,mono=True),fill=LIME)
        d.text((430,824),caption,font=font(15),fill=WHITE)
        frames.append(image)
    export(frames,'family-guard-ui-demo',poster=54)


def easata():
    paths = sorted((ROOT/'captures/easata-v2').glob('*.png'))
    frames = []
    labels = {'dashboard':'Dashboard / sample transaction activity',
              'scenario':'Choose a high-risk payment scenario',
              'risk-result':'Simulation result / flagged payments',
              'evidence':'Explanation / why the payment was flagged',
              'updated-dashboard':'Updated dashboard / simulated payments included'}
    for path in paths:
        scene = path.stem.split('-',1)[1]
        image=canvas('EASATA / THE RUNNING APPLICATION', 'Local frontend simulation. Synthetic payments, rules-based scores and simulated outcomes; no real payment or email.',PINK)
        screenshot=ImageOps.contain(Image.open(path).convert('RGB'),(1152,786),Image.Resampling.LANCZOS)
        image.paste(screenshot,((1200-screenshot.width)//2,55))
        d=ImageDraw.Draw(image)
        d.text((650,20),labels.get(scene,scene),font=font(13),fill=WHITE)
        frames.append(image)
    export(frames,'easata-ui-demo')


if __name__=='__main__':
    family()
    easata()
