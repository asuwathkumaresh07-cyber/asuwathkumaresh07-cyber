"""Render a self-contained snake SVG from the public LeetCode calendar (stdlib only)."""
import argparse
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import time
from urllib.request import Request, urlopen

QUERY = '''query Calendar($username: String!, $year: Int!) {
  matchedUser(username: $username) {
    username
    userCalendar(year: $year) { submissionCalendar }
  }
}'''


def fetch_calendar(username, year):
    payload = json.dumps({'query': QUERY, 'variables': {'username': username, 'year': year}}).encode()
    request = Request('https://leetcode.com/graphql/', data=payload, headers={
        'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0',
        'Referer': 'https://leetcode.com/u/' + username + '/'})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=40) as response:
                result = json.load(response)
            if result.get('errors'):
                raise ValueError('LeetCode GraphQL error: ' + str(result['errors']))
            user = result.get('data', {}).get('matchedUser')
            if not user:
                raise ValueError('LeetCode user not found: ' + username)
            raw = json.loads(user['userCalendar']['submissionCalendar'])
            counts = {}
            for stamp, count in raw.items():
                if not isinstance(count, int) or isinstance(count, bool) or count < 0:
                    raise ValueError('Invalid submission count')
                day = datetime.fromtimestamp(int(stamp), timezone.utc).date().isoformat()
                counts[day] = counts.get(day, 0) + count
            return counts
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def stats(counts, today):
    """Streaks use UTC days; yesterday keeps a current streak alive."""
    start = today - timedelta(days=364)
    window = {k: v for k, v in counts.items() if start.isoformat() <= k <= today.isoformat()}
    current, longest, run = 0, 0, 0
    cursor = today if counts.get(today.isoformat(), 0) else today - timedelta(days=1)
    while counts.get(cursor.isoformat(), 0):
        current += 1
        cursor -= timedelta(days=1)
    for offset in range(365):
        day = start + timedelta(days=offset)
        run = run + 1 if window.get(day.isoformat(), 0) else 0
        longest = max(longest, run)
    return current, longest, sum(v > 0 for v in window.values()), sum(window.values())


def render(username, counts, today, animated=True, fetched_at=None, mobile=False):
    start = today - timedelta(days=364)
    grid_start = start - timedelta(days=(start.weekday() + 1) % 7)
    columns = ((today - grid_start).days + 7) // 7
    route = [(-1, 0)] + [(x, y) for x in range(columns)
                           for y in (range(7) if x % 2 == 0 else range(6, -1, -1))]
    route += [(columns, route[-1][1])] * 12
    steps = len(route)
    current, longest, active, total = stats(counts, today)
    title = 'LEETCODE // EXPEDITION LOG'
    width, height = (700, 430) if mobile else (1200, 358)
    ox, oy, pitch, size = (28, 290, 12, 9) if mobile else (42, 182, 21, 16)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
         f'<title id="title">{title} — {escape(username)}</title>',
         f'<desc id="desc">Snake animation of real LeetCode daily submissions. {current} day current streak, {longest} day longest streak in the last 365 days. Submission counts include repeat attempts. UTC dates.</desc>',
         f'<rect width="{width}" height="{height}" rx="8" fill="#101113"/>',
         f'<path d="M0 0H{width}V3H0Z" fill="#ad3a31"/>',
         f'<text x="36" y="42" fill="#cb8171" font-family="monospace" font-size="15" letter-spacing="3">{title}</text>',
         f'<text x="36" y="74" fill="#ede8d6" font-family="sans-serif" font-size="25" font-weight="700">{escape(username)} / Beyond the next problem.</text>']
    for i, (value, label) in enumerate([(current, 'CURRENT STREAK'), (longest, 'LONGEST / 365D'), (active, 'ACTIVE DAYS / 365D'), (total, 'SUBMISSIONS / 365D')]):
        x = 36 + (i % 2) * 340 if mobile else 36 + i * 285
        y = 128 + (i // 2) * 85 if mobile else 122
        s += [f'<text x="{x}" y="{y}" fill="#e4c99c" font-family="monospace" font-size="{38 if mobile else 29}">{value}</text>',
              f'<text x="{x}" y="{y+24}" fill="#b7a69b" font-family="monospace" font-size="{15 if mobile else 12}">{label}</text>']
    s.append('<g>')
    for x in range(columns):
        for y in range(7):
            day = grid_start + timedelta(days=x * 7 + y)
            count = counts.get(day.isoformat(), 0) if start <= day <= today else 0
            color = '#282327' if start <= day <= today else '#1b191c'
            s.append(f'<rect x="{ox+x*pitch}" y="{oy+y*pitch}" width="{size}" height="{size}" rx="2" fill="{color}"/>')
            if count:
                color = ['#603633', '#93433b', '#c25945', '#f1986c'][min(3, (count - 1) // 3)]
                arrival = route.index((x, y)) / (steps - 1)
                s.append(f'<rect x="{ox+x*pitch}" y="{oy+y*pitch}" width="{size}" height="{size}" rx="2" fill="{color}"><title>{day}: {count} submissions</title>')
                if animated:
                    s.append(f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{arrival:.6f};{min(1, arrival+0.00001):.6f};1" dur="30s" repeatCount="indefinite"/>')
                s.append('</rect>')
    s.append('</g>')
    if animated:
        s.append(f'<svg x="{ox-pitch}" y="{oy-3}" width="{columns*pitch+pitch*2}" height="{pitch*7+6}" viewBox="{-pitch} -3 {columns*pitch+pitch*2} {pitch*7+6}" overflow="hidden">')
        for segment in range(9, -1, -1):
            points = [route[max(0, i-segment)] for i in range(steps)]
            values = ';'.join(f'{x*pitch} {y*pitch}' for x,y in points)
            color = '#f0dfba' if segment == 0 else '#ce7060'
            key_times = ';'.join(f'{i/(steps-1):.6f}' for i in range(steps))
            s.append(f'<g><animateTransform attributeName="transform" type="translate" values="{values}" keyTimes="{key_times}" dur="30s" calcMode="discrete" repeatCount="indefinite"/><rect width="{size}" height="{size}" rx="3" fill="{color}" opacity="{1-segment*0.055:.2f}"/>')
            if segment == 0:
                s.append(f'<circle cx="{size*.3}" cy="{size*.3}" r="{size*.09}" fill="#101113"/><circle cx="{size*.7}" cy="{size*.3}" r="{size*.09}" fill="#101113"/>')
            s.append('</g>')
        s.append('</svg>')
    stamp = escape(fetched_at or today.isoformat())
    if mobile:
        s += [f'<text x="28" y="397" fill="#b7a69b" font-family="monospace" font-size="13">{start} — {today} / UTC / submissions</text>', f'<text x="28" y="418" fill="#b7a69b" font-family="monospace" font-size="12">LAST FETCH: {stamp}</text>']
    else:
        s.append(f'<text x="36" y="344" fill="#b7a69b" font-family="monospace" font-size="11">{start} — {today} · UTC · daily submissions, including repeat attempts · fetched {stamp}</text>')
    s.append('</svg>')
    return ''.join(s)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--username', default='Whatever077')
    parser.add_argument('--output', type=Path, default=Path('assets/aot'))
    parser.add_argument('--fixture', type=Path, help='Use a saved snapshot without network access')
    args = parser.parse_args()
    if args.fixture:
        snapshot = json.loads(args.fixture.read_text(encoding='utf-8'))
        if snapshot['username'].casefold() != args.username.casefold():
            raise ValueError('Snapshot username mismatch')
        counts = snapshot['submissions']
        today = date.fromisoformat(snapshot['date'])
    else:
        today = datetime.now(timezone.utc).date()
        # Fetch all years touching the display window, plus enough for the current streak.
        counts = fetch_calendar(args.username, today.year)
        previous = today.year - 1
        counts.update(fetch_calendar(args.username, previous))
        cursor = date(previous, 1, 1)
        while counts.get(cursor.isoformat(), 0):
            previous -= 1
            counts.update(fetch_calendar(args.username, previous))
            cursor = date(previous, 1, 1)
        snapshot = {'username': args.username, 'date': today.isoformat(),
                    'fetched_at': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
                    'submissions': counts}
    # Do not replace any last successful asset until every network request has succeeded.
    args.output.mkdir(parents=True, exist_ok=True)
    for mobile in [False, True]:
        suffix = '-mobile' if mobile else ''
        for animated, stem in [(True, 'leetcode-snake'), (False, 'leetcode-calendar')]:
            output = render(args.username, counts, today, animated, snapshot.get('fetched_at'), mobile)
            (args.output / (stem + suffix + '.svg')).write_text(output, encoding='utf-8')
    (args.output / 'leetcode.json').write_text(json.dumps(snapshot, indent=2) + '\n', encoding='utf-8')
    print('Rendered real LeetCode calendar:', args.username, stats(counts, today))


if __name__ == '__main__':
    main()
