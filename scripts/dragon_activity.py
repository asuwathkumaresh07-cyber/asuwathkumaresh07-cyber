"""Dragon Ball inspired cards: targeted food, real growth, no sweeping route."""
from html import escape
import math
from dragon_path import plan_dragon

INK,PAPER,KI='#0B1428','#F5F8FF','#FFAB3B'


def route_point(heads,index):
    def at(i):
        if i<0:return (heads[0][0]+i,heads[0][1])
        if i<len(heads):return heads[i]
        end=heads[-1];before=heads[-2] if len(heads)>1 else (end[0]-1,end[1])
        return tuple(end[a]+(end[a]-before[a])*(i-len(heads)+1) for a in (0,1))
    i=math.floor(index);t=index-i;p=[at(i-1),at(i),at(i+1),at(i+2)]
    return tuple(.5*(2*p[1][a]+(-p[0][a]+p[2][a])*t+(2*p[0][a]-5*p[1][a]+4*p[2][a]-p[3][a])*t*t+(-p[0][a]+3*p[1][a]-3*p[2][a]+p[3][a])*t*t*t) for a in (0,1))


def wave_point(heads,travel,lag):
    p=route_point(heads,travel-lag)
    a=route_point(heads,travel-lag+.12);b=route_point(heads,travel-lag-.12)
    dx,dy=a[0]-b[0],a[1]-b[1];m=math.hypot(dx,dy) or 1
    wave=.24*min(1,lag/1.15)*math.sin(math.tau*(lag/3.4-travel/4.8))
    return p[0]-dy/m*wave,p[1]+dx/m*wave


def wave_angles(heads,n,lag):
    angles=[]
    for i in range(n):
        a=wave_point(heads,i,max(0,lag-.12));b=wave_point(heads,i,lag+.12)
        angle=math.degrees(math.atan2(a[1]-b[1],a[0]-b[0]))
        if angles:
            while angle-angles[-1]>180:angle-=360
            while angle-angles[-1]<-180:angle+=360
        angles.append(angle)
    return ';'.join(f'{a:.2f}' for a in angles)


def render_activity(username,counts,today,metrics,animated=True,fetched_at=None,mobile=False,provider='LEETCODE'):
    plan=plan_dragon(counts,today);frames=plan['frames']
    movement=min(55,(len(frames)-1)*.14);duration=movement+3.2
    timing=[(i/(len(frames)-1)*movement/duration) if len(frames)>1 else 0 for i in range(len(frames))]+[1]
    frames=frames+[{**frames[-1],'ate':None,'hold':True,'travel':len(frames)-1}]
    times=';'.join(f'{t:.6f}' for t in timing)
    w,h=(700,500) if mobile else (1200,450)
    ox,oy,pitch,size=(40,320,12,9) if mobile else (64,230,21,16)
    current,longest,active,total=metrics
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
       f'<title id="title">{provider} training log — growing food-seeking dragon</title>',
       f'<desc id="desc">{escape(username)}. Current streak {current}; longest {longest} in 365 days. The dragon follows shortest reachable paths to active days, avoids its body, and grows by 0.22 tiles for every day eaten. It does not eat empty dates.</desc>',
       '<defs><radialGradient id="scales" cx=".32" cy=".2" r=".9"><stop stop-color="#FFF1D6"/><stop offset=".28" stop-color="#FF9F1C"/><stop offset="1" stop-color="#101827"/></radialGradient><linearGradient id="face" x2="0" y2="1"><stop stop-color="#FFF1D6"/><stop offset=".5" stop-color="#FF9F1C"/><stop offset="1" stop-color="#8B5A1A"/></linearGradient></defs>',
       f'<rect width="{w}" height="{h}" rx="16" fill="{INK}"/><rect x="0" y="0" width="{w}" height="4" fill="{KI}"/>',
       f'<text x="30" y="39" fill="{KI}" font-family="Arial,sans-serif" font-size="15" font-weight="700" letter-spacing="2">{provider} / DRAGON TRAINING LOG</text>',
       f'<text x="30" y="79" fill="{PAPER}" font-family="Arial,sans-serif" font-size="{26 if mobile else 30}" font-weight="700">{escape(username)}</text>']
    for i,(value,label) in enumerate([(current,'CURRENT STREAK'),(longest,'LONGEST / 365D'),(active,'ACTIVE DAYS'),(total,'SUBMISSIONS' if provider=='LEETCODE' else 'CONTRIBUTIONS')]):
        x=30+(i%2)*340 if mobile else 30+i*288;y=132+(i//2)*82 if mobile else 140
        s += [f'<text x="{x}" y="{y}" fill="{PAPER}" font-family="Arial,sans-serif" font-size="38" font-weight="700">{value}</text>',f'<text x="{x}" y="{y+25}" fill="{PAPER}" opacity=".65" font-family="Arial,sans-serif" font-size="14">{label}</text>']
    note=f'{len(plan["foods"])} active days to eat · grows {3:.1f} → {frames[-1]["length"]:.1f} tiles'
    s.append(f'<text x="30" y="{oy-27}" fill="{KI}" font-family="Arial,sans-serif" font-size="{14 if mobile else 16}">{note}</text>')
    for x in range(plan['columns']):
        for y in range(7):s.append(f'<rect x="{ox+x*pitch}" y="{oy+y*pitch}" width="{size}" height="{size}" rx="2" fill="{PAPER}" opacity=".06"/>')
    arrival={f['ate']:timing[i] for i,f in enumerate(frames) if f['ate']}
    for food in plan['foods']:
        x=ox+food['x']*pitch+size/2;y=oy+food['y']*pitch+size/2
        s.append(f'<g><title>{food["date"]}: {food["count"]}</title><circle cx="{x}" cy="{y}" r="{size*.42}" fill="{KI}"/><path d="M{x-size*.2} {y}h{size*.4}M{x} {y-size*.2}v{size*.4}" stroke="{INK}" stroke-width="1.2"/>')
        if animated:
            at=arrival[food['date']]
            s.append(f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{max(0,at-.00001):.6f};{at:.6f};1" dur="{duration}s" repeatCount="indefinite"/>')
        s.append('</g>')
    if animated and plan['foods']:
        from dragon_svg_art import render_dragon
        s.append(render_dragon(frames,ox,oy,pitch,size,duration,wave_point,times))
    stamp=escape(fetched_at or str(today))
    for j,line in enumerate([f'{plan["from"]} — {today} / UTC',f'LAST FETCH: {stamp}']):
        s.append(f'<text x="30" y="{h-40+j*22}" fill="{PAPER}" opacity=".55" font-family="Arial,sans-serif" font-size="13">{line}</text>')
    s.append('</svg>');return ''.join(s)
