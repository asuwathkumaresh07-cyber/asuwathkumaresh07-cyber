"""Three-colour contribution cards with a smooth, shaded snake."""
from datetime import timedelta
from html import escape
import math

INK, IVORY, RED = '#101113', '#EEE5D4', '#BA3A32'


def render_activity(username, counts, today, metrics, animated=True, fetched_at=None, mobile=False, provider='LEETCODE'):
    start = today - timedelta(days=364)
    grid_start = start - timedelta(days=(start.weekday()+1)%7)
    columns = ((today-grid_start).days+7)//7
    width, height = (700, 464) if mobile else (1200, 390)
    ox, oy, pitch, size = (30, 300, 12, 9) if mobile else (40, 201, 21, 16)
    route = [(-2, 0), (-1, 0)] + [(x,y) for x in range(columns) for y in (range(7) if x%2==0 else range(6,-1,-1))]
    route += [(columns+i, route[-1][1]) for i in range(14)]
    steps = len(route)
    current, longest, active, total = metrics
    key_times = ';'.join(f'{i/(steps-1):.6f}' for i in range(steps))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
         f'<title id="title">{provider} streaks and animated contribution snake — {escape(username)}</title>',
         f'<desc id="desc">Real {provider} activity. Current streak {current}, longest streak {longest} in the last 365 days. UTC dates. The shaded snake consumes active calendar cells. Fetched {escape(fetched_at or str(today))}.</desc>',
         '<defs><radialGradient id="skin" cx=".34" cy=".23" r=".84"><stop stop-color="#EEE5D4"/><stop offset=".25" stop-color="#BA3A32"/><stop offset=".7" stop-color="#752D29"/><stop offset="1" stop-color="#101113"/></radialGradient><linearGradient id="head" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#EEE5D4"/><stop offset=".5" stop-color="#C7AE99"/><stop offset="1" stop-color="#BA3A32"/></linearGradient></defs>',
         f'<rect width="{width}" height="{height}" rx="12" fill="{INK}"/><path d="M0 2H{width}" stroke="{RED}" stroke-width="3"/>',
         f'<text x="32" y="39" fill="{RED}" font-family="monospace" font-size="15" letter-spacing="3">{provider} / EXPEDITION TELEMETRY</text>',
         f'<text x="32" y="76" fill="{IVORY}" font-family="Arial,sans-serif" font-size="{25 if mobile else 29}" font-weight="700">{escape(username)}</text>']
    for i,(value,label) in enumerate([(current,'CURRENT STREAK'),(longest,'LONGEST / 365D'),(active,'ACTIVE DAYS / 365D'),(total,'SUBMISSIONS / 365D' if provider=='LEETCODE' else 'CONTRIBUTIONS / 365D')]):
        x = 34+(i%2)*340 if mobile else 34+i*287
        y = 131+(i//2)*85 if mobile else 133
        s += [f'<text x="{x}" y="{y}" fill="{IVORY}" font-family="Arial,sans-serif" font-size="38" font-weight="700">{value}</text>',f'<text x="{x}" y="{y+25}" fill="{IVORY}" opacity=".55" font-family="monospace" font-size="{14 if mobile else 12}">{label}</text>']
    s.append(f'<path d="M32 {oy-20}H{width-32}" stroke="{IVORY}" opacity=".1"/>')
    for x in range(columns):
        for y in range(7):
            day = grid_start+timedelta(days=x*7+y)
            count = counts.get(str(day),0) if start<=day<=today else 0
            s.append(f'<rect x="{ox+x*pitch}" y="{oy+y*pitch}" width="{size}" height="{size}" rx="2" fill="{IVORY}" opacity=".075"/>')
            if count:
                opacity = min(1,.3+math.log2(count+1)*.16)
                arrival = route.index((x,y))/(steps-1)
                s.append(f'<rect x="{ox+x*pitch}" y="{oy+y*pitch}" width="{size}" height="{size}" rx="2" fill="{RED}" opacity="{opacity:.2f}"><title>{day}: {count}</title>')
                if animated:
                    s.append(f'<animate attributeName="opacity" values="{opacity};{opacity};0;0" keyTimes="0;{arrival:.6f};{arrival+.000001:.6f};1" dur="32s" repeatCount="indefinite"/>')
                s.append('</rect>')
    if animated:
        s.append(f'<svg x="{ox-23}" y="{oy-6}" width="{columns*pitch+46}" height="{pitch*7+12}" viewBox="-23 -6 {columns*pitch+46} {pitch*7+12}" overflow="hidden">')
        # Overlapping, tapered cross-sections form a continuous tube with scale highlights.
        for segment in range(79,-1,-1):
            lag=segment*.11
            points=[]
            for i in range(steps):
                p=max(0,i-lag); a=int(p); b=min(steps-1,a+1); f=p-a
                points.append(((route[a][0]*(1-f)+route[b][0]*f)*pitch,(route[a][1]*(1-f)+route[b][1]*f)*pitch))
            values=';'.join(f'{x:.2f} {y:.2f}' for x,y in points)
            radius=size*(.35 if segment<50 else .35*(80-segment)/30)
            s.append(f'<g transform="translate({points[0][0]} {points[0][1]})"><animateTransform attributeName="transform" type="translate" values="{values}" keyTimes="{key_times}" dur="32s" calcMode="linear" repeatCount="indefinite"/>')
            if segment:
                s.append(f'<circle cx="{size/2}" cy="{size/2}" r="{max(size*.09,radius):.2f}" fill="url(#skin)"/><path d="M{size*.35} {size*.33}l{size*.15} {size*.14} {size*.15} {-size*.14}" stroke="{IVORY}" stroke-width=".55" opacity=".25" fill="none"/>')
            else:
                angles=[]
                for i in range(steps):
                    a=route[max(0,i-1)]; b=route[min(steps-1,i+1)]
                    angles.append(str(round(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),2)))
                s.append(f'<g transform="translate({size/2} {size/2})"><g><animateTransform attributeName="transform" type="rotate" values="{";".join(angles)}" keyTimes="{key_times}" dur="32s" calcMode="discrete" repeatCount="indefinite"/>')
                s.append(f'<path d="M{-size*.48} {-size*.25}Q{size*.7} {-size*.62} {size*.64} 0Q{size*.7} {size*.62} {-size*.48} {size*.25}Z" fill="url(#head)" stroke="{INK}" stroke-width=".7"/>')
                for ey in [-.23,.23]:
                    s.append(f'<circle cx="{size*.2}" cy="{size*ey}" r="{size*.115}" fill="{INK}"/><circle cx="{size*.23}" cy="{size*(ey-.03)}" r="{size*.035}" fill="{IVORY}"/>')
                s.append(f'<path d="M{size*.6} 0H{size*.95}l{size*.18} {-size*.12}m{-size*.18} {size*.12}l{size*.18} {size*.12}" stroke="{RED}" stroke-width=".8" fill="none"><animate attributeName="opacity" values="0;0;1;0" dur="1.6s" repeatCount="indefinite"/></path></g></g>')
            s.append('</g>')
        s.append('</svg>')
    stamp=escape(fetched_at or str(today))
    if mobile:
        s += [f'<text x="30" y="416" fill="{IVORY}" opacity=".55" font-family="monospace" font-size="13">{start} — {today} / UTC</text>',f'<text x="30" y="441" fill="{IVORY}" opacity=".45" font-family="monospace" font-size="12">LAST FETCH: {stamp}</text>']
    else:
        s.append(f'<text x="32" y="369" fill="{IVORY}" opacity=".5" font-family="monospace" font-size="12">{start} — {today} / UTC / LAST FETCH: {stamp}</text>')
    s.append('</svg>')
    return ''.join(s)
