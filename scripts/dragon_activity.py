"""Dragon Ball inspired cards: targeted food, real growth, no sweeping route."""
from html import escape
import math
from dragon_path import plan_dragon

INK,PAPER,KI='#101827','#FFF1D6','#FF9F1C'


def route_point(heads,index):
    def at(i):
        if i<0:return (-1+i,3)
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
    if len(frames)==1:frames=frames*2
    n=len(frames);times=';'.join(f'{i/(n-1):.6f}' for i in range(n));duration=max(18,min(65,n*.13))
    heads=[f['head'] for f in frames]
    w,h=(700,500) if mobile else (1200,450)
    ox,oy,pitch,size=(32,320,12,9) if mobile else (42,230,21,16)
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
    arrival={f['ate']:i/(n-1) for i,f in enumerate(frames) if f['ate']}
    for food in plan['foods']:
        x=ox+food['x']*pitch+size/2;y=oy+food['y']*pitch+size/2
        s.append(f'<g><title>{food["date"]}: {food["count"]}</title><circle cx="{x}" cy="{y}" r="{size*.42}" fill="{KI}"/><path d="M{x-size*.2} {y}h{size*.4}M{x} {y-size*.2}v{size*.4}" stroke="{INK}" stroke-width="1.2"/>')
        if animated:
            at=arrival[food['date']]
            s.append(f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{max(0,at-.00001):.6f};{at:.6f};1" dur="{duration}s" repeatCount="indefinite"/>')
        s.append('</g>')
    if animated and plan['foods']:
        samples=math.ceil(frames[-1]['length']/.18)+1
        for seg in range(samples,-1,-1):
            lag=seg*.18;points=[];radii=[];visible=[]
            for i,f in enumerate(frames):
                x,y=wave_point(heads,i,lag)
                points.append((ox+x*pitch+size/2,oy+y*pitch+size/2))
                remaining=f['length']-lag
                radii.append(f'{max(0,size*.35*min(1,remaining/1.1)):.2f}')
                visible.append('1' if remaining>0 else '0')
            vals=';'.join(f'{x:.2f} {y:.2f}' for x,y in points)
            s.append(f'<g transform="translate({points[0][0]} {points[0][1]})"><animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{times}" dur="{duration}s" repeatCount="indefinite" calcMode="linear"/><animate attributeName="opacity" values="{";".join(visible)}" keyTimes="{times}" dur="{duration}s" calcMode="discrete" repeatCount="indefinite"/>')
            if seg:
                s.append(f'<circle r="{radii[0]}" fill="{KI}"><animate attributeName="r" values="{";".join(radii)}" keyTimes="{times}" dur="{duration}s" repeatCount="indefinite"/></circle>')
                if seg%3==0 or seg in [9,22]:
                    s.append(f'<g><animateTransform attributeName="transform" type="rotate" values="{wave_angles(heads,n,lag)}" keyTimes="{times}" dur="{duration}s" repeatCount="indefinite"/>')
                    if seg%3==0:s.append(f'<path d="M{-size*.15} {-size*.22}l{size*.18} {-size*.3} {size*.15} {size*.3}M{-size*.15} {size*.1}q{size*.2} {size*.22} {size*.33} 0" fill="{PAPER}" stroke="{INK}" stroke-width=".5"/>')
                    if seg in [9,22]:s.append(f'<path d="M0 0q{-size*.7} {size*.5} {-size*.4} {size*.95}m0 0l{-size*.25} {size*.15}m{size*.25} {-size*.15}l{size*.15} {size*.25}M0 0q{-size*.7} {-size*.5} {-size*.4} {-size*.95}m0 0l{-size*.25} {-size*.15}m{size*.25} {size*.15}l{size*.15} {-size*.25}" stroke="{KI}" stroke-width="{size*.13}" fill="none"/>')
                    s.append('</g>')
            else:
                s.append(f'<g><animateTransform attributeName="transform" type="rotate" values="{wave_angles(heads,n,0)}" keyTimes="{times}" dur="{duration}s" repeatCount="indefinite"/>')
                s.append(f'<path d="M{-size*.6} {-size*.45}l{-size*.5} {-size*.3} {size*.1} {size*.6} {-size*.25} {size*.35} {size*.65} {size*.25}Z" fill="{KI}"/><path d="M{-size*.3} {-size*.55}q{size*.65} {-size*.35} {size*.65} {size*.12}l{size*.5} {size*.12}q{size*.35} {size*.35} {size*.05} {size*.56}l{-size*.6} {size*.07}q{-size*.7} {size*.3} {-size*.7} {-size*.25}Z" fill="url(#face)" stroke="{INK}" stroke-width="1"/>')
                s.append(f'<path d="M{-size*.2} {-size*.4}l{-size*.3} {-size*.85} {size*.35} {size*.2}m{-size*.1} {size*.15}l{size*.3} {-size*.25}M{-size*.1} {size*.4}l{-size*.4} {size*.75} {size*.35} {-size*.15}" stroke="{PAPER}" stroke-width="{size*.1}" fill="none" stroke-linejoin="round"/>')
                s.append(f'<path d="M{size*.6} {-size*.15}Q{size*1.7} {-size*1.2} {size*2} {-size*.4}M{size*.6} {size*.2}Q{size*1.8} {size*1.3} {size*2} {size*.65}" stroke="{PAPER}" stroke-width="{size*.055}" fill="none"/><path d="M0 {-size*.28}l{size*.28} {size*.07}" stroke="{INK}" stroke-width="{size*.12}"/><circle cx="{size*.16}" cy="{-size*.17}" r="{size*.085}" fill="{INK}"/></g>')
            s.append('</g>')
    stamp=escape(fetched_at or str(today))
    for j,line in enumerate([f'{plan["from"]} — {today} / UTC',f'LAST FETCH: {stamp}']):
        s.append(f'<text x="30" y="{h-40+j*22}" fill="{PAPER}" opacity=".55" font-family="Arial,sans-serif" font-size="13">{line}</text>')
    s.append('</svg>');return ''.join(s)
