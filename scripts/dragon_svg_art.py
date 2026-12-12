"""Continuous emerald dragon with raster creature art and compact paired limbs."""
import base64
import math
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=2)
def sprite(kind):
    path=Path(__file__).resolve().parents[1]/'assets/dragonball/dragon'/f'{kind}-v3.png'
    return 'data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode('ascii')


def render_dragon(frames,ox,oy,pitch,size,duration,wave_point,key_times=None):
    heads=[f['head'] for f in frames if not f.get('hold')];n=len(frames)
    times=key_times or ';'.join(f'{i/(n-1):.6f}' for i in range(n))
    def animation(attribute,values,mode='linear'):
        return f'<animate attributeName="{attribute}" values="{";".join(values)}" keyTimes="{times}" dur="{duration}s" calcMode="{mode}" repeatCount="indefinite"/>'
    def transform(kind,values):
        return f'<animateTransform attributeName="transform" type="{kind}" values="{";".join(values)}" keyTimes="{times}" dur="{duration}s" repeatCount="indefinite"/>'
    def pose(i,lag):
        i=frames[i].get('travel',i)
        x,y=wave_point(heads,i,lag)
        a=wave_point(heads,i,max(0,lag-.08));b=wave_point(heads,i,lag+.08)
        dx,dy=a[0]-b[0],a[1]-b[1];m=math.hypot(dx,dy) or 1
        return (ox+x*pitch+size/2,oy+y*pitch+size/2),(-dy/m,dx/m),math.degrees(math.atan2(dy,dx))
    def positioned(lags,content,opacity=None):
        poses=[pose(i,lag) for i,lag in enumerate(lags)];angles=[]
        for _,_,a in poses:
            if angles:
                while a-angles[-1]>180:a-=360
                while a-angles[-1]<-180:a+=360
            angles.append(a)
        translations=[f'{p[0]:.2f} {p[1]:.2f}' for p,_,_ in poses]
        out=f'<g transform="translate({translations[0]})">'+transform('translate',translations)
        if opacity:out+=animation('opacity',opacity,'discrete')
        out+='<g>'+transform('rotate',[f'{a:.2f}' for a in angles])+content+'</g></g>'
        return out
    s=[f'<defs><linearGradient id="jade" x1="0" y1="0" x2=".6" y2="1"><stop stop-color="#65d49a"/><stop offset=".3" stop-color="#289864"/><stop offset=".7" stop-color="#117652"/><stop offset="1" stop-color="#063c31"/></linearGradient><image id="dragon-head" width="{pitch*2.45}" height="{pitch*1.225}" href="{sprite("head")}"/><image id="dragon-limb" width="{pitch*1.1}" height="{pitch*1.1*2/3}" href="{sprite("limb")}"/></defs>']
    # One pair at the shoulders and one at the hips; far limbs sit behind the torso.
    def limbs(side):
        out=[]
        for rear in (False,True):
            lags=[max(2.45,f['length']*.68) if rear else 1.55 for f in frames]
            scales=[min(1,.72+(f['length']-3)*.055)*(.91 if rear else 1) for f in frames]
            art=f'<g opacity="{.68 if side<0 else 1}" transform="scale(1 {side})"><g transform="scale({scales[0]})">'+transform('scale',[f'{scale:.3f}' for scale in scales])+f'<use href="#dragon-limb" x="{-pitch*.15}" y="{pitch*.075}"/></g></g>'
            out.append(positioned(lags,art,['1' if lag<f['length']-.3 else '0' for lag,f in zip(lags,frames)]))
        return ''.join(out)
    s.append(limbs(-1))
    count=math.ceil(frames[-1]['length']/.22)
    outlines=[];bellies=[]
    for i,f in enumerate(frames):
        sections=[]
        for j in range(count+1):
            lag=min(f['length'],j*.22)
            p,normal,_=pose(i,lag)
            r=size*.4*min(1,max(0,(f['length']-lag)/.85))
            sections.append((p,normal,r))
        left=[(p[0]+normal[0]*r,p[1]+normal[1]*r) for p,normal,r in sections]
        right=[(p[0]-normal[0]*r,p[1]-normal[1]*r) for p,normal,r in reversed(sections)]
        outlines.append('M'+'L'.join(f'{x:.2f},{y:.2f}' for x,y in left+right)+'Z')
        bellies.append('M'+'L'.join(f'{p[0]+normal[0]*r*.48:.2f},{p[1]+normal[1]*r*.48:.2f}' for p,normal,r in sections))
    s.append(f'<path d="{outlines[0]}" fill="url(#jade)" stroke="#063c31" stroke-width=".8">'+animation('d',outlines)+'</path>')
    s.append(f'<path d="{bellies[0]}" fill="none" stroke="#d3b77b" stroke-width="{size*.15}" stroke-linecap="round">'+animation('d',bellies)+'</path>')
    for j in range(2,math.ceil(frames[-1]['length']/.42)):
        lag=j*.42
        visible=['1' if lag<f['length']-.35 else '0' for f in frames]
        mark=f'<path d="M{-size*.12} {-size*.14}q{size*.12} {size*.2} {size*.24} 0" fill="none" stroke="#b4d59a" stroke-opacity=".65" stroke-width=".65"/>'
        s.append(positioned([lag]*n,mark,visible))
    s.append(limbs(1))
    s.append(positioned([0]*n,f'<use href="#dragon-head" x="{-pitch*2.15}" y="{-pitch*.83}"/>'))
    return ''.join(s)
