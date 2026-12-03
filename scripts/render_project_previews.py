"""Export the original recorded UI into readable, animated project showcases."""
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


def export(frames, scenes, name, poster=0):
    # Brief transitions between scenes, with the original recorded UI held in view.
    sequence, durations = [], []
    for i, image in enumerate(frames):
        if i and scenes[i] != scenes[i-1]:
            for alpha in (.25, .5, .75):
                sequence.append(Image.blend(frames[i-1], image, alpha))
                durations.append(70)
        sequence.append(image)
        durations.append(170)
    thumb_height = round(frames[0].height*600/frames[0].width)
    palette_source = Image.new('RGB', (600, thumb_height*3))
    for row, index in enumerate([0, len(frames)//2, len(frames)-1]):
        palette_source.paste(frames[index].resize((600,thumb_height)), (0,row*thumb_height))
    palette = palette_source.quantize(colors=256)
    indexed = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in sequence]
    indexed[0].save(OUT/f'{name}.gif', save_all=True, append_images=indexed[1:], duration=durations,
                    loop=0, disposal=1, optimize=True)
    frames[poster].save(OUT/f'{name}.png')
    print(name, len(sequence), 'export frames', (OUT/f'{name}.gif').stat().st_size, 'bytes')


def canvas(accent):
    image = Image.new('RGB', (1200,900), BG)
    d = ImageDraw.Draw(image)
    for x in range(0,1200,60):
        d.line((x,0,x,900),fill='#15101f')
    for y in range(0,900,60):
        d.line((0,y,1200,y),fill='#15101f')
    d.rounded_rectangle((2,2,1197,897),radius=24,outline='#473254',width=2)
    d.line((40,77,1160,77),fill=accent,width=2)
    return image


def family():
    paths = sorted((ROOT/'captures/family').glob('*.png'))
    frames, scenes = [], []
    stage_names = ['companion','learning','focus','activity','hourly']
    rows = [('YOUR EVERYDAY BUDDY','A companion with actual things to do.'),
            ('A LITTLE CURIOSITY','Learning quests, one question at a time.'),
            ('ROOM TO FOCUS','A timer for calmer, smaller sessions.'),
            ('THE BIGGER PICTURE','Daily and hourly screen-time views.')]
    captions = {'companion':'Pip, tasks and everyday actions', 'learning':'Learning quest / original app dialog',
                'focus':'Focus timer / original app dialog', 'activity':'Daily activity / sample usage records',
                'hourly':'Hourly activity / sample usage records'}
    for path in paths:
        scene = path.stem.split('-',1)[1]
        active = min(stage_names.index(scene),3)
        image = canvas(LIME)
        d = ImageDraw.Draw(image)
        d.text((42,27),'01 / FAMILY GUARD',font=font(24,bold=True),fill=LIME)
        d.text((824,33),'FLUTTER / ANDROID / SUPABASE',font=font(14,mono=True),fill=MUTED)
        d.text((48,122),'Calmer screens.\nHappier routines.',font=font(48,bold=True),fill=WHITE,spacing=4)
        d.text((50,259),'A little structure for the family group chat.',font=font(21),fill=MUTED)
        for i,(title,description) in enumerate(rows):
            y = 352+i*102
            if i==active:
                d.rounded_rectangle((38,y-15,663,y+68),radius=14,fill='#1e2720',outline='#4b6342',width=2)
            d.ellipse((54,y+2,80,y+28),fill=LIME if i==active else '#30233e')
            d.text((62,y+4),str(i+1),font=font(13,bold=True),fill=BG if i==active else MUTED)
            d.text((98,y),title,font=font(20,bold=True),fill=LIME if i==active else WHITE)
            d.text((98,y+32),description,font=font(17),fill=MUTED)
        d.text((50,810),'ACTUAL WIDGETS. SAMPLE DATA.',font=font(15,mono=True),fill=PINK)
        screenshot=ImageOps.contain(Image.open(path).convert('RGB'),(350,736),Image.Resampling.LANCZOS)
        x,y=761,109
        d.rounded_rectangle((x-9,y-9,x+screenshot.width+9,y+screenshot.height+9),radius=22,fill='#2d233a',outline='#786287',width=3)
        image.paste(screenshot,(x,y))
        d.text((42,869),captions[scene]+'  /  Android device services are not exercised in this UI preview.',font=font(13),fill=MUTED)
        frames.append(image)
        scenes.append(scene)
    export(frames,scenes,'family-guard-ui-demo',poster=8)


def easata():
    paths = sorted((ROOT/'captures/easata-v2').glob('*.png'))
    frames, scenes = [], []
    stage_map = {'dashboard':0,'scenario':1,'risk-result':2,'evidence':3,'updated-dashboard':0}
    for path in paths:
        scene = path.stem.split('-',1)[1]
        image=canvas(PINK)
        d=ImageDraw.Draw(image)
        d.text((42,25),'02 / EASATA',font=font(26,bold=True),fill=PINK)
        for i,label in enumerate(['DASHBOARD','SIMULATE','RESULTS','EXPLAIN']):
            x=504+i*167
            active=stage_map[scene]==i
            d.rounded_rectangle((x,24,x+152,58),radius=12,fill=PINK if active else '#21162e')
            d.text((x+13,34),label,font=font(13,bold=True),fill=BG if active else MUTED)
        screenshot=ImageOps.contain(Image.open(path).convert('RGB'),(1120,762),Image.Resampling.LANCZOS)
        image.paste(screenshot,((1200-screenshot.width)//2,94))
        d.text((42,869),'Recorded from the running frontend / synthetic payments / rules-based simulation / no real payment or email.',font=font(13),fill=MUTED)
        frames.append(image)
        scenes.append(scene)
    export(frames,scenes,'easata-ui-demo')


def mobile(source, name, title, accent):
    paths = sorted((ROOT/source).glob('*.png'))
    if not paths:
        return
    frames,scenes=[],[]
    for path in paths:
        screen=ImageOps.contain(Image.open(path).convert('RGB'),(568,1295),Image.Resampling.LANCZOS)
        image=Image.new('RGB',(600,screen.height+109),BG)
        d=ImageDraw.Draw(image)
        d.text((18,13),title,font=font(22,bold=True),fill=accent)
        scene=path.stem.split('-',1)[1]
        d.text((18,44),scene.replace('-',' ').upper(),font=font(14,mono=True),fill=MUTED)
        image.paste(screen,((600-screen.width)//2,73))
        d.text((18,image.height-25),'Actual UI / sample data',font=font(14),fill=MUTED)
        frames.append(image)
        scenes.append(scene)
    export(frames,scenes,name,poster=0)


if __name__=='__main__':
    family()
    easata()
    mobile('captures/family','family-guard-ui-mobile','FAMILY GUARD / UI PREVIEW',LIME)
    mobile('captures/easata-mobile','easata-ui-mobile','EASATA / FRONTEND SIMULATION',PINK)
