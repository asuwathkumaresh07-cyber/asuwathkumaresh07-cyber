"""Self-hosted streak dashboard using the existing verified activity snapshots."""
from datetime import date, timedelta
from html import escape
import json
from pathlib import Path

from leetcode_snake import stats

PAPER = '#f3eee6'
INK = '#282a29'
MUTED = '#6c6d65'
LINE = '#cdc8bd'


def render_streaks(snapshots, today=None, mobile=False, animated=True):
    today = today or date.today()
    by_provider = {s['provider'].upper(): s for s in snapshots}
    width, height = (760, 960) if mobile else (1440, 480)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
             '<title id="title">GitHub and LeetCode streaks</title>',
             '<desc id="desc">Current or explicitly dated recorded streaks, longest streaks, active days and daily activity. Numbers are taken from the last verified snapshots. Animation only highlights recorded activity.</desc>',
             f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="24" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>']

    def text(x, y, value, size=18, color=INK, family='Arial,sans-serif', extra=''):
        return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-family="{family}" {extra}>{escape(str(value))}</text>'

    if mobile:
        parts.append(f'<path d="M38 480H722" stroke="{LINE}" stroke-width="2"/>')
    else:
        parts.append(f'<path d="M720 28V452" stroke="{LINE}" stroke-width="2"/>')
    for index, provider in enumerate(['GITHUB', 'LEETCODE']):
        snapshot = by_provider[provider]
        counts = snapshot['submissions']
        as_of = date.fromisoformat(snapshot['date'])
        current, longest, active, total = stats(counts, as_of)
        stale = as_of != today or snapshot.get('verification_status') == 'retained_snapshot'
        x, y = (38, index*480) if mobile else (54+index*720, 0)
        panel_width = 684 if mobile else 612
        accent = '#244bd8' if provider == 'GITHUB' else '#b95725'
        parts += [text(x, y+44, provider, 20, accent, extra='font-weight="700" letter-spacing="2"'),
                  text(x, y+73, snapshot['username'], 18, MUTED),
                  f'<path d="M{x} {y+94}h{panel_width}" stroke="{LINE}" stroke-width="2"/>',
                  text(x, y+127, 'RECORDED STREAK' if stale else 'CURRENT STREAK', 17, MUTED, extra='letter-spacing="1"'),
                  text(x, y+216, current, 88, accent, 'Georgia,serif'),
                  text(x+148, y+211, 'days', 24, MUTED),
                  text(x+panel_width-205, y+127, 'LONGEST / 365 DAYS', 16, MUTED, extra='letter-spacing=".5"'),
                  text(x+panel_width-205, y+210, longest, 66, INK, 'Georgia,serif'),
                  text(x+panel_width-80, y+210, 'days', 22, MUTED)]
        start = as_of-timedelta(days=364)
        grid_start = start-timedelta(days=(start.weekday()+1)%7)
        columns = ((as_of-grid_start).days+7)//7
        pitch = 12 if mobile else 11
        size = pitch-3
        ox, oy = x, y+258
        latest_active = max((day for day,value in counts.items() if value and start.isoformat()<=day<=as_of.isoformat()), default=None)
        for col in range(columns):
            for row in range(7):
                day = grid_start+timedelta(days=col*7+row)
                if day<start or day>as_of:
                    continue
                count = counts.get(day.isoformat(), 0)
                levels = ['#d5ddfa','#a5b8f3','#6c8be8','#244bd8'] if provider=='GITHUB' else ['#efdbc9','#e7b897','#d98c5f','#b95725']
                color = levels[min(3,(count-1)//3)] if count else '#e1dcd3'
                cx, cy = ox+col*pitch, oy+row*pitch
                parts.append(f'<rect x="{cx}" y="{cy}" width="{size}" height="{size}" rx="2" fill="{color}"><title>{day}: {count} {"submissions" if provider=="LEETCODE" else "contributions"}</title></rect>')
                if animated and day.isoformat()==latest_active:
                    parts.append(f'<rect x="{cx-2}" y="{cy-2}" width="{size+4}" height="{size+4}" rx="3" fill="none" stroke="{accent}" stroke-width="1.5"><animate attributeName="opacity" values=".2;1;.2" dur="3.6s" repeatCount="indefinite"/></rect>')
        unit = 'submissions' if provider=='LEETCODE' else 'contributions'
        parts += [text(x, y+371, f'{active:,} active days  /  {total:,} {unit}', 19),
                  f'<path d="M{x} {y+395}h{panel_width}" stroke="{LINE}" stroke-width="2"/>',
                  text(x,y+424,f'{start} — {as_of} / UTC',16,MUTED),
                  text(x,y+452,('LAST VERIFIED ' if stale else 'UPDATED ')+snapshot['fetched_at'],15,accent if stale else MUTED)]
    parts.append('</svg>')
    return '\n'.join(parts)+'\n'


def write_streak_cards(snapshots, output, today=None):
    output=Path(output)
    output.mkdir(parents=True,exist_ok=True)
    for mobile in [False,True]:
        for animated in [False,True]:
            name='studio-streaks'+('-mobile' if mobile else '')+('' if animated else '-still')+'.svg'
            (output/name).write_text(render_streaks(snapshots,today,mobile,animated),encoding='utf-8',newline='\n')
    write_visible_cards(snapshots,output,today)


def write_visible_cards(snapshots, output, today=None):
    """Ordinary PNG/GIF cards also work in readers that do not display SVG/picture."""
    import math
    import sys
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'.preview/render-deps'))
        from PIL import Image, ImageDraw, ImageFont
    today=today or date.today()

    def font(size,bold=False,serif=False):
        candidates=[Path('C:/Windows/Fonts')/('georgia.ttf' if serif else 'segoeuib.ttf' if bold else 'segoeui.ttf'),
                    Path('/usr/share/fonts/truetype/dejavu')/('DejaVuSerif.ttf' if serif else 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')]
        return next((ImageFont.truetype(str(p),size) for p in candidates if p.exists()),ImageFont.load_default(size=size))

    for snapshot in snapshots:
        provider=snapshot['provider'].upper()
        as_of=date.fromisoformat(snapshot['date'])
        counts=snapshot['submissions']
        current,longest,active,total=stats(counts,as_of)
        stale=as_of!=today or snapshot.get('verification_status')=='retained_snapshot'
        accent='#244bd8' if provider=='GITHUB' else '#b95725'
        levels=['#d5ddfa','#a5b8f3','#6c8be8','#244bd8'] if provider=='GITHUB' else ['#efdbc9','#e7b897','#d98c5f','#b95725']
        start=as_of-timedelta(days=364)
        grid_start=start-timedelta(days=(start.weekday()+1)%7)
        latest=max((k for k,v in counts.items() if v and str(start)<=k<=str(as_of)),default=None)
        base=Image.new('RGB',(1000,410),PAPER)
        draw=ImageDraw.Draw(base)
        draw.rounded_rectangle((1,1,998,408),radius=17,outline=LINE,width=2)
        def text(x,y,value,size=20,color=INK,bold=False,serif=False,anchor='lt'):
            draw.text((x,y),str(value),font=font(size,bold,serif),fill=color,anchor=anchor)
        text(38,25,provider,24,accent,True)
        text(235,29,snapshot['username'],18,MUTED)
        draw.line((38,65,962,65),fill=LINE,width=2)
        text(38,85,'RECORDED STREAK' if stale else 'CURRENT STREAK',19,MUTED,True)
        text(38,114,current,90,accent,serif=True)
        text(190,168,'days',24,MUTED)
        text(399,85,'LONGEST / 365 DAYS',19,MUTED,True)
        text(399,126,longest,72,serif=True)
        text(540,168,'days',24,MUTED)
        text(752,112,f'{active:,} active days',20)
        text(752,148,f'{total:,} '+('submissions' if provider=='LEETCODE' else 'contributions'),20)
        draw.line((38,221,962,221),fill=LINE,width=2)
        last_box=None
        for offset in range((as_of-grid_start).days+1):
            day=grid_start+timedelta(days=offset)
            if day<start:continue
            col,row=divmod(offset,7)
            x,y=38+col*17.5,243+row*12
            count=counts.get(str(day),0)
            draw.rounded_rectangle((x,y,x+11,y+8),radius=2,fill=levels[min(3,(count-1)//3)] if count else '#e1dcd3')
            if str(day)==latest:last_box=(x-3,y-3,x+14,y+11)
        draw.line((38,343,962,343),fill=LINE,width=2)
        text(38,359,f'{start} — {as_of} / UTC',16,MUTED)
        text(962,359,('LAST VERIFIED ' if stale else 'UPDATED ')+snapshot['fetched_at'],15,accent if stale else MUTED,anchor='rt')
        text(38,385,'Consecutive active days. Counts stay real; only the highlight moves.',14,MUTED)
        mask=Image.new('L',base.size)
        ImageDraw.Draw(mask).rounded_rectangle((0,0,999,409),radius=18,fill=255)
        still=base.convert('RGBA');still.putalpha(mask)
        name=provider.lower()+'-streak-visible'
        still.save(Path(output)/(name+'.png'),optimize=True)
        palette=base.quantize(colors=255,method=Image.Quantize.MEDIANCUT)
        frames=[]
        for i in range(24):
            image=base.copy()
            if last_box:
                pulse=.25+.75*(.5-.5*math.cos(i/24*math.tau))
                a=tuple(int(accent[j:j+2],16) for j in (1,3,5))
                color=tuple(round(225+(v-225)*pulse) for v in a)
                ImageDraw.Draw(image).rounded_rectangle(last_box,radius=3,outline=color,width=2)
            frame=image.quantize(palette=palette,dither=Image.Dither.NONE)
            frame.paste(255,mask=mask.point(lambda a:255 if a<128 else 0))
            frames.append(frame)
        frames[0].save(Path(output)/(name+'.gif'),save_all=True,append_images=frames[1:],duration=150,loop=0,optimize=True,disposal=1,transparency=255)


if __name__=='__main__':
    output=Path(__file__).resolve().parents[1]/'assets/aot/live'
    snapshots=[json.loads((output/(p+'.json')).read_text(encoding='utf-8')) for p in ['github','leetcode']]
    write_streak_cards(snapshots,output)
    print('Wrote desktop, mobile, animated and reduced-motion streak dashboards.')
