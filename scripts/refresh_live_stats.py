"""Fetch public activity and publish-ready SVGs, without external card services."""
import argparse
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

from leetcode_snake import fetch_calendar, stats
from motion_activity import render_activity
from dragon_path import plan_dragon,public_plan

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/aot/live'


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.dates={}; self.tips={}; self.tip=None; self.text=[]

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='td' and a.get('data-date'):
            self.dates[a['id']]=a['data-date']
        if tag=='tool-tip' and a.get('for'):
            self.tip=a['for']; self.text=[]

    def handle_data(self,text):
        if self.tip:
            self.text.append(text)

    def handle_endtag(self,tag):
        if tag=='tool-tip' and self.tip:
            self.tips[self.tip]=''.join(self.text); self.tip=None

    def counts(self):
        result={}
        for id,day in self.dates.items():
            label=self.tips.get(id,'')
            match=re.search(r'([\d,]+) contributions? on ',label)
            if match:
                result[day]=int(match.group(1).replace(',',''))
            elif 'No contributions on ' in label:
                result[day]=0
            else:
                raise ValueError('Unrecognized GitHub calendar tooltip: '+label)
        if len(result)<300:
            raise ValueError('Incomplete GitHub contribution calendar')
        return result


def fetch_github(username,today):
    result={}
    for year in [today.year-1,today.year]:
        url=f'https://github.com/users/{username}/contributions?from={year}-01-01&to={year}-12-31'
        request=Request(url,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US'})
        with urlopen(request,timeout=45) as response:
            html=response.read().decode('utf-8')
        parser=CalendarParser(); parser.feed(html); result.update(parser.counts())
    # Do not silently render a graph with missing dates after an upstream markup change.
    for offset in range(365):
        day=str(today-timedelta(days=offset))
        if day not in result:
            raise ValueError('GitHub response omitted '+day)
    return result


def validate_github_refresh(counts, previous, today):
    """Retain a verified snapshot when an upstream response erases recent history."""
    start=today-timedelta(days=364)
    recent=lambda day: str(start)<=day<=str(today)
    if any(value>0 for day,value in counts.items() if recent(day)):
        return
    if any(value>0 for day,value in previous.get('submissions',{}).items() if recent(day)):
        raise ValueError('GitHub returned an unexpected all-zero calendar; the previous verified snapshot was retained.')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--fixture',action='store_true')
    args=parser.parse_args()
    today=datetime.now(timezone.utc).date()
    fetched=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    snapshots=[]
    for provider,user in [('LEETCODE','Whatever077'),('GITHUB','asuwathkumaresh07-cyber')]:
        dest=OUT/(provider.lower()+'.json')
        if args.fixture:
            snapshot=json.loads(dest.read_text(encoding='utf-8'))
        else:
            if provider=='GITHUB':
                counts=fetch_github(user,today)
                if dest.exists():
                    previous=json.loads(dest.read_text(encoding='utf-8'))
                    try:
                        validate_github_refresh(counts,previous,today)
                    except ValueError:
                        previous['verification_status']='retained_snapshot'
                        previous['upstream_checked_at']=fetched
                        previous['upstream_note']='GitHub returned an empty calendar; showing the last recorded snapshot with its original timestamp.'
                        snapshots.append(previous)
                        continue
            else:
                counts=fetch_calendar(user,today.year-1)
                counts.update(fetch_calendar(user,today.year))
            snapshot={'provider':provider,'username':user,'date':str(today),'fetched_at':fetched,'submissions':counts}
        snapshots.append(snapshot)
    # Validate both routes before replacing any of the last successful cards.
    from datetime import date
    for snapshot in snapshots:
        snapshot['dragon']=public_plan(plan_dragon(snapshot['submissions'],date.fromisoformat(snapshot['date'])))
    OUT.mkdir(parents=True,exist_ok=True)
    from studio_streaks import write_streak_cards
    write_streak_cards(snapshots,OUT,today)
    for snapshot in snapshots:
        day=date.fromisoformat(snapshot['date']); counts=snapshot['submissions']
        provider=snapshot['provider']; user=snapshot['username']
        metrics=stats(counts,day)
        for mobile in [False,True]:
            for animated in [False,True]:
                name=provider.lower()+('-snake' if animated else '-calendar')+('-mobile' if mobile else '')+'.svg'
                svg=render_activity(user,counts,day,metrics,animated,snapshot['fetched_at'],mobile,provider)
                (OUT/name).write_text(svg,encoding='utf-8',newline='\n')
        (OUT/(provider.lower()+'.json')).write_text(json.dumps(snapshot,indent=2)+'\n',encoding='utf-8',newline='\n')
        from gif_activity import write_activity_gifs
        write_activity_gifs(snapshot,OUT)
        print(provider,user,metrics,flush=True)


if __name__=='__main__':
    main()
