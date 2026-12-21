"""Render local calendar, skyline and stack SVGs; Python standard library only."""
import argparse
import base64
from datetime import datetime, timezone
from html import escape
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/metrics'
GREEN, BLUE, MUTED = '#00FF66', '#1BA9FF', '#a0b8cc'


def text(x, y, value, size=14, color='#e6edf3', extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{escape(str(value))}</text>'


def canvas(title, description, height):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" viewBox="0 0 840 {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
        f'<rect x="1" y="1" width="838" height="{height-2}" rx="16" fill="#071321" stroke="#174764"/>',
        '<g font-family="Segoe UI,Arial,sans-serif">',
        text(26, 38, title, 20, GREEN, 'font-weight="600"'),
    ]


def fetch_calendars(user):
    now = datetime.now(timezone.utc)
    start = now.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
    query = '''query($user:String!,$from:DateTime!,$to:DateTime!){
      user(login:$user){
        rolling:contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}
        annual:contributionsCollection(from:$from,to:$to){contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}}
      }
    }'''
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        raise RuntimeError('GITHUB_TOKEN is required to query the GitHub calendar.')
    request = Request('https://api.github.com/graphql', data=json.dumps({
        'query': query,
        'variables': {'user': user, 'from': start.isoformat(), 'to': now.isoformat()},
    }).encode(), headers={
        'Authorization': f'Bearer {token}', 'User-Agent': 'profile-local-visuals',
        'Content-Type': 'application/json',
    })
    with urlopen(request, timeout=40) as response:
        result = json.load(response)
    if result.get('errors') or not result.get('data', {}).get('user'):
        raise RuntimeError('GitHub did not return a valid contribution calendar.')
    return {'user': user, 'year': now.year, 'collected': now.strftime('%Y-%m-%d %H:%M UTC'),
            **result['data']['user']}


def days(calendar):
    return [(w, day['weekday'], day['date'], day['contributionCount'])
            for w, week in enumerate(calendar['weeks']) for day in week['contributionDays']]


def render_calendar(snapshot, skyline=False):
    calendar = snapshot['annual' if skyline else 'rolling']['contributionCalendar']
    points = days(calendar)
    maximum = max((p[3] for p in points), default=0)
    label = f"SKYLINE / {snapshot['year']}" if skyline else 'CALENDARIO ISOMETRICO / ULTIMOS 12 MESES'
    s = canvas(label, f"Calendario real de {snapshot['user']}. Altura proporcional ao numero de contribuicoes por dia.", 370)
    date_range = f'{points[0][2]} a {points[-1][2]}' if points else 'Sem dados'
    s.append(text(26, 64, f"@{snapshot['user']} / {date_range}", 13, MUTED))
    if skyline:
        s.append('<style>.city{animation:float 7s ease-in-out infinite}@keyframes float{50%{transform:translateY(-3px)}}@media(prefers-reduced-motion:reduce){.city{animation:none}}</style>')
    scale_x, scale_y = (12.5, 3.4) if skyline else (12.7, 2.65)
    height = 105 if skyline else 24
    # Each week is an x coordinate; each weekday is a depth coordinate.
    def project(x, z, h=0):
        return (50 + (x+z)*scale_x, 230 + (z-x*.12)*scale_y-h)
    if not skyline:
        def project(x, z, h=0):
            return (105+(x-z)*scale_x, 110+(x+z)*scale_y-h)
    vertices = []
    for week, weekday, date, count in points:
        h = height * count / maximum if maximum else 0
        x, z, width = week, weekday, .78
        a, b, c, d = [project(xx, zz, h) for xx, zz in
                       [(x,z),(x+width,z),(x+width,z+width),(x,z+width)]]
        ground_b, ground_c, ground_d = [project(xx, zz) for xx, zz in
                                      [(x+width,z),(x+width,z+width),(x,z+width)]]
        level = count / maximum if maximum else 0
        top = GREEN if level > .65 else BLUE if level > .2 else '#0875bb' if count else '#153047'
        vertices.append((week+weekday if not skyline else -week*.12+weekday, date, count,
                         [(a,b,c,d,top),(b,ground_b,ground_c,c,'#075a83'),
                          (d,c,ground_c,ground_d,'#064361')], h))
    s.append('<g class="city">')
    for _, date, count, faces, h in sorted(vertices, key=lambda v:v[0]):
        s.append(f'<g><title>{date}: {count} contribuicoes</title>')
        # Draw the vertical faces first, then the top surface.
        for face in [*faces[1:], faces[0]] if h else [faces[0]]:
            a,b,c,d,color = face
            coords = ' '.join(f'{x:.2f},{y:.2f}' for x,y in [a,b,c,d])
            s.append(f'<polygon points="{coords}" fill="{color}" stroke="#071321" stroke-width=".35"/>')
        s.append('</g>')
    s.append('</g>')
    total = sum(p[3] for p in points)
    active = sum(p[3] > 0 for p in points)
    s += [text(26, 304, f'{total} contribuicoes', 19, GREEN, 'font-weight="600"'),
          text(300, 304, f'{active} dias ativos', 17, BLUE),
          text(560, 304, f'Pico: {maximum} / dia', 17),
          text(26, 336, 'Altura proporcional ao total diario / dados disponibilizados pelo GitHub', 12, MUTED),
          text(26, 356, f"Coleta: {snapshot['collected']}", 11, MUTED), '</g></svg>']
    return '\n'.join(s)+'\n'


def render_stack():
    s = canvas('TECNOLOGIAS E AMBIENTES', 'Stack informada por Gabriel: Backend, Frontend, Dados e Infraestrutura.', 365)
    groups = [
        ('BACKEND', [('java','Java 21'),('spring','Spring Boot'),('php','PHP'),('laravel','Laravel 11')]),
        ('FRONTEND', [('react','React'),('javascript','JavaScript'),('html5','HTML5'),('css3','CSS3')]),
        ('DADOS', [('postgresql','PostgreSQL'),('mysql','MySQL'),('redis','Redis')]),
        ('INFRAESTRUTURA', [('docker','Docker'),('rabbitmq','RabbitMQ'),('git','Git')]),
    ]
    for i, (label, icons) in enumerate(groups):
        x, y = 24+(i%2)*408, 60+(i//2)*133
        s += [f'<rect x="{x}" y="{y}" width="384" height="117" rx="10" fill="#0c1b2b" stroke="#19384e"/>',
              text(x+16,y+24,label,12,GREEN,'letter-spacing="1.5"')]
        for j, (slug, name) in enumerate(icons):
            icon = (ROOT/'assets/icons'/f'{slug}.svg').read_bytes()
            encoded = base64.b64encode(icon).decode('ascii')
            xx = x+16+j*91
            s += [f'<image x="{xx+14}" y="{y+38}" width="32" height="32" href="data:image/svg+xml;base64,{encoded}"/>',
                  text(xx+30,y+92,name,11,extra='text-anchor="middle"')]
    s += [text(26,347,'Gabriel / Backend e Full-Stack / Engenharia de Software na PUC Minas',12,MUTED),'</g></svg>']
    return '\n'.join(s)+'\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--user', default=os.environ.get('GITHUB_REPOSITORY_OWNER', 'gabr1elscf'))
    parser.add_argument('--stack-only', action='store_true')
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    (OUT/'technology-environments.svg').write_text(render_stack(),encoding='utf-8')
    if not args.stack_only:
        snapshot = fetch_calendars(args.user)
        for key in ['rolling','annual']:
            calendar = snapshot[key]['contributionCalendar']
            assert sum(d[3] for d in days(calendar)) == calendar['totalContributions']
        (OUT/'isometric-calendar.svg').write_text(render_calendar(snapshot),encoding='utf-8')
        (OUT/'github-skyline.svg').write_text(render_calendar(snapshot,skyline=True),encoding='utf-8')
        report = {**snapshot}
        (OUT/'contribution-data.json').write_text(json.dumps(report,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
        print(f"Rendered real calendars for {args.user}; year {snapshot['year']}.")
    print('Technology/environment panel generated.')


if __name__ == '__main__':
    main()
