"""Shinobi mission cards with public activity, targeted food and real growth."""
from html import escape
import math
from dragon_path import plan_dragon

INK,PAPER,KI='#14151A','#F4E2B4','#FF8A1F'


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
    source=provider.upper()
    def text(x,y,content,size=16,fill=PAPER,weight=400,extra=''):
        return f'<text x="{x}" y="{y}" fill="{fill}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(content))}</text>'
    grid_width=(plan['columns']-1)*pitch+size
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
       f'<title id="title">{source} shinobi mission log - Kurama Nine-Tailed Fox activity</title>',
       f'<desc id="desc">{escape(username)}. Current streak {current} days; longest {longest} in 365 days. {active} active days and {total} {"submissions" if source=="LEETCODE" else "contributions"}. Kurama, the Nine-Tailed Fox, follows safe routes to active days. Exactly nine tails sway as he moves; his size grows with every active day eaten. The faint chakra trail marks occupied cells. Empty dates are never eaten.</desc>',
       f'<defs><radialGradient id="scales" cx=".8" cy="0" r="1"><stop stop-color="{KI}" stop-opacity=".1"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient><linearGradient id="mission-accent"><stop stop-color="{KI}"/><stop offset="1" stop-color="{KI}" stop-opacity=".1"/></linearGradient></defs>',
       f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="{INK}" stroke="{PAPER}" stroke-opacity=".2" stroke-width="2"/>',
       f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="19" fill="url(#scales)"/>',
       f'<path d="M25 1H{w-25}" stroke="url(#mission-accent)" stroke-width="3"/>',
       f'<g transform="translate(33 21)" fill="none" stroke="{KI}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18C1 18 0 7 7 4C14 1 20 7 17 12C15 16 9 15 8 12C7 9 10 7 12 9"/><path d="M17 5L24 1M5 19L0 23H11M20 8L23 14"/></g>',
       text(70,39,f'{source} / SHINOBI MISSION LOG',14,KI,700,'letter-spacing="1.8"'),
       text(32,79,username,26 if mobile else 30,PAPER,700,'letter-spacing="-.5"'),
       f'<rect x="{w-142}" y="23" width="110" height="26" rx="13" fill="{PAPER}" fill-opacity=".06" stroke="{PAPER}" stroke-opacity=".2"/>',
       text(w-87,41,'365 DAYS / UTC',12,PAPER,400,'text-anchor="middle" letter-spacing=".5"')]
    for i,(value,label) in enumerate([(current,'CURRENT STREAK'),(longest,'LONGEST / 365 DAYS'),(active,'ACTIVE DAYS'),(total,'SUBMISSIONS' if source=='LEETCODE' else 'CONTRIBUTIONS')]):
        x=30+(i%2)*326 if mobile else 32+i*286
        y=100+(i//2)*88 if mobile else 102
        tile_width=314 if mobile else 272
        s += [f'<rect x="{x}" y="{y}" width="{tile_width}" height="78" rx="9" fill="{KI if i==0 else PAPER}" fill-opacity="{.09 if i==0 else .035}" stroke="{KI if i==0 else PAPER}" stroke-opacity="{.5 if i==0 else .12}"/>',
              text(x+18,y+42,f'{value:,}',39,KI if i==0 else PAPER,700,'letter-spacing="-1.2"'),
              text(x+18,y+64,label,16 if mobile else 14,PAPER,400,'letter-spacing="1"')]
    from kurama_art import growth,render_fox
    note=f'{len(plan["foods"])} active days / Kurama grows 1.00 to {growth(frames[-1]["eaten"]):.2f}x'
    s.append(text(32,oy-(38 if mobile else 40),note,15,KI,400))
    if not mobile:
        s.append(text(w-32,oy-40,'NINE TAILS / REAL ACTIVE DAYS',12,PAPER,400,'text-anchor="end" opacity=".65" letter-spacing="1"'))
    s.append(f'<rect x="{ox-14}" y="{oy-13}" width="{grid_width+28}" height="{6*pitch+size+26}" rx="9" fill="{PAPER}" fill-opacity=".025" stroke="{PAPER}" stroke-opacity=".12"/>')
    for x in range(plan['columns']):
        for y in range(7):s.append(f'<rect x="{ox+x*pitch}" y="{oy+y*pitch}" width="{size}" height="{size}" rx="2" fill="{PAPER}" opacity=".085"/>')
    arrival={f['ate']:timing[i] for i,f in enumerate(frames) if f['ate']}
    for food in plan['foods']:
        x=ox+food['x']*pitch+size/2;y=oy+food['y']*pitch+size/2
        s.append(f'<g><title>{food["date"]}: {food["count"]}</title><circle cx="{x}" cy="{y}" r="{size*.42}" fill="{KI}"/><path d="M{x-size*.2} {y}h{size*.4}M{x} {y-size*.2}v{size*.4}" stroke="{INK}" stroke-width="1.2"/>')
        if animated:
            at=arrival[food['date']]
            s.append(f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{max(0,at-.00001):.6f};{at:.6f};1" dur="{duration}s" repeatCount="indefinite"/>')
        s.append('</g>')
    s.append(render_fox(frames,ox,oy,pitch,size,duration,times,animated))
    stamp=fetched_at or str(today)
    s.append(f'<path d="M32 {h-60}H{w-32}" stroke="{PAPER}" stroke-opacity=".13"/>')
    s.append(text(32,h-36,f'{plan["from"]} to {today} / UTC',13,PAPER,400,'opacity=".7"'))
    s.append(text(32,h-15,f'FETCHED {stamp}',12,PAPER,400,'opacity=".65"'))
    if not mobile:
        s.append(text(w-32,h-20,'REAL DAYS. REAL GROWTH.',13,KI,700,'text-anchor="end" letter-spacing="1.4"'))
    s.append('</svg>');return ''.join(s)
