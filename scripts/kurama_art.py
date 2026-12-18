"""Nine filled chakra tails and an upright Kurama body for activity cards."""
import base64
import math
from functools import lru_cache
from pathlib import Path

TAIL_COUNT = 9
BODY_RECT = (-56, -24, 68, 34)


def growth(eaten):
    return 1 + .55 * eaten / (eaten + 32)


def tail_center(index, travel, t):
    """A curved centreline with a wave that grows from the hip to the tip."""
    wag = math.sin(travel * .48) * .14
    angle = math.pi - 1.03 + index * 2.06 / 8 + wag
    length = 48 + 11 * math.sin(index / 8 * math.pi) + (index % 3) * 2
    bx, by = -44, -12 + (index - 4) * .32 + math.sin(travel * .96) * .6
    dx, dy = math.cos(angle) * length, math.sin(angle) * length
    nx, ny = -math.sin(angle), math.cos(angle)
    phase = travel * .48 - index * .63
    bend = (9 + (index % 2) * 3) * math.sin(index * 1.08 + .7)
    p0 = (bx, by)
    p1 = (bx - 15, by + (index - 4) * .8)
    p2 = (bx + dx * .68 + nx * bend, by + dy * .68 + ny * bend)
    p3 = (bx + dx, by + dy)
    u = 1 - t
    x = u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0]
    y = u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]
    wave = math.sin(t * math.pi * 1.8 - phase) * 9 * math.sin(t*math.pi*.8) * t**.7 + math.sin(phase)*3.5*t**3
    return x + nx * wave, y + ny * wave


def tail_outline(index, travel):
    """Closed, sampled fur-tail outline shared by SVG and raster GIF renderers."""
    left, right = [], []
    for step in range(21):
        t = step / 20
        x, y = tail_center(index, travel, t)
        a = tail_center(index, travel, max(0, t-.008))
        b = tail_center(index, travel, min(1, t+.008))
        dx, dy = b[0]-a[0], b[1]-a[1]
        magnitude = math.hypot(dx, dy) or 1
        nx, ny = -dy/magnitude, dx/magnitude
        # A narrow root, plush middle and soft rounded pointed tip.
        radius = .22 + 2.5*(1-t) + 3.6*math.sin(math.pi*t)**.8
        radius *= 1 + .035*math.sin(t*math.pi*8 + index)
        left.append((x+nx*radius, y+ny*radius))
        right.append((x-nx*radius, y-ny*radius))
    return left + list(reversed(right))


def tail_points(index, travel):
    """Compatibility alias; returns the complete sampled outline."""
    return tail_outline(index, travel)


def tail_path(index, travel):
    points = tail_outline(index, travel)
    # Smooth periodic Catmull-Rom outline converted to cubic Bezier segments.
    path = f'M{points[0][0]:.2f},{points[0][1]:.2f}'
    n = len(points)
    for i in range(n):
        a,b,c,d = points[(i-1)%n],points[i],points[(i+1)%n],points[(i+2)%n]
        c1 = (b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6)
        c2 = (c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6)
        path += f'C{c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {c[0]:.2f},{c[1]:.2f}'
    return path+'Z'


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
    scales=[f'{.70*pitch/21*growth(f["eaten"]):.4f}' for f in source_frames]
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
