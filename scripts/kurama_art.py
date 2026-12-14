"""Nine filled chakra tails and an upright Kurama body for activity cards."""
import base64
import math
from functools import lru_cache
from pathlib import Path

TAIL_COUNT = 9
BODY_RECT = (-56, -24, 68, 34)


def growth(eaten):
    return 1 + .55 * eaten / (eaten + 32)


def tail_points(index, travel):
    angle = math.pi - .58 + index * 1.16 / 8
    length = 48 + 5 * math.sin(index / 8 * math.pi)
    dx, dy = math.cos(angle) * length, math.sin(angle) * length
    nx, ny = -math.sin(angle), math.cos(angle)
    swish = math.sin(travel * .68 - index * .47) * 3.2
    bx, by = -44, -12 + (index - 4) * .36
    tx, ty = bx + dx + nx * swish, by + dy + ny * swish
    return [(bx - nx * 1.9, by - ny * 1.9),
            (bx + dx * .4 - nx * 3.8, by + dy * .4 - ny * 3.8),
            (tx - dx * .16 - nx * 3.8, ty - dy * .16 - ny * 3.8), (tx, ty),
            (tx - dx * .12 + nx * 3.2, ty - dy * .12 + ny * 3.2),
            (bx + dx * .35 + nx * 3.4, by + dy * .35 + ny * 3.4),
            (bx + nx * 1.9, by + ny * 1.9)]


def tail_path(index, travel):
    p = tail_points(index, travel)
    point = lambda at: f'{p[at][0]:.2f},{p[at][1]:.2f}'
    return f'M{point(0)}C{point(1)} {point(2)} {point(3)}C{point(4)} {point(5)} {point(6)}Z'


@lru_cache(maxsize=1)
def body_uri():
    path = Path(__file__).resolve().parents[1] / 'assets/aot/live/kurama-body.png'
    return 'data:image/png;base64,' + base64.b64encode(path.read_bytes()).decode('ascii') if path.exists() else None


def fallback_body():
    return '<g stroke="#632b14" stroke-width="1.1" stroke-linejoin="round"><path d="M-43-10Q-33-21-18-13L-9-17 0-14 5-18 5-6 12-1 8 6-3 8-13 3-18 11-27 11-32 4-40 9-48 9-46 1Z" fill="#ff8a1f"/><path d="m-41 1-7 16h8l10-17m9 0 3 17h8l-2-18" fill="#df671c"/><path d="M-6-12-7-23 1-15m1 2 7-9-2 16" fill="#ff8a1f"/><path d="m-5-10 7 5-7 2m1 5 10 1-8 4" fill="#f4e2b4" stroke="none"/><path d="m-1-8 5 1-3 3Z" fill="#251b1a"/><circle cx="10" cy="-1" r="1.6" fill="#251b1a"/></g>'


def render_fox(frames, ox, oy, pitch, size, duration, key_times, animated=True):
    """Keep route logic intact; paint a compact fox and exactly nine tails."""
    source_frames = frames if animated else frames[:1]
    def animation(attribute, values, mode='linear'):
        if not animated:return ''
        return f'<animate attributeName="{attribute}" values="{";".join(values)}" keyTimes="{key_times}" dur="{duration}s" calcMode="{mode}" repeatCount="indefinite"/>'
    def transform(kind, values, mode='linear'):
        if not animated:return ''
        return f'<animateTransform attributeName="transform" type="{kind}" values="{";".join(values)}" keyTimes="{key_times}" dur="{duration}s" calcMode="{mode}" repeatCount="indefinite"/>'
    positions=[f'{ox+f["head"][0]*pitch+size/2:.2f} {oy+f["head"][1]*pitch+size/2:.2f}' for f in source_frames]
    facings=[];facing=1
    for i, frame in enumerate(source_frames):
        target=source_frames[min(i+1,len(source_frames)-1)]['head']
        dx=target[0]-frame['head'][0]
        if dx:facing=1 if dx>0 else -1
        facings.append(f'{facing} 1')
    scales=[f'{.63*pitch/21*growth(f["eaten"]):.4f}' for f in source_frames]
    s=['<defs><linearGradient id="kurama-tail" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffc369"/><stop offset=".45" stop-color="#ff8a1f"/><stop offset="1" stop-color="#b84e15"/></linearGradient></defs>']
    # A faint chakra trace explains the route's logical occupied cells.
    if animated:
        count=max(len(f['body']) for f in source_frames)
        traces=[]
        for f in source_frames:
            body=f['body']+[f['body'][-1]]*(count-len(f['body']))
            traces.append('M'+'L'.join(f'{ox+p[0]*pitch+size/2:.2f},{oy+p[1]*pitch+size/2:.2f}' for p in body))
        s.append(f'<path class="kurama-chakra-trail" d="{traces[0]}" fill="none" stroke="#ff8a1f" stroke-opacity=".17" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2 4">'+animation('d',traces)+'</path>')
    s.append(f'<g class="kurama-fox" data-tail-count="9" transform="translate({positions[0]})">'+transform('translate',positions))
    s.append(f'<g transform="scale({facings[0]})">'+transform('scale',facings,'discrete'))
    s.append(f'<g transform="scale({scales[0]})">'+transform('scale',scales))
    for index in range(TAIL_COUNT):
        paths=[tail_path(index, f.get('travel',i)) for i,f in enumerate(source_frames)]
        s.append(f'<path class="kurama-tail" data-tail="{index+1}" d="{paths[0]}" fill="url(#kurama-tail)" stroke="#632b14" stroke-width="1.15" stroke-linejoin="round">'+animation('d',paths)+'</path>')
    uri=body_uri()
    if uri:
        s.append(f'<image class="kurama-body" href="{uri}" x="{BODY_RECT[0]}" y="{BODY_RECT[1]}" width="{BODY_RECT[2]}" height="{BODY_RECT[3]}" preserveAspectRatio="xMidYMid meet"/>')
    else:s.append(fallback_body())
    s.append('</g></g></g>')
    return ''.join(s)
