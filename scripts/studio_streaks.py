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


if __name__=='__main__':
    output=Path(__file__).resolve().parents[1]/'assets/aot/live'
    snapshots=[json.loads((output/(p+'.json')).read_text(encoding='utf-8')) for p in ['github','leetcode']]
    write_streak_cards(snapshots,output)
    print('Wrote desktop, mobile, animated and reduced-motion streak dashboards.')
