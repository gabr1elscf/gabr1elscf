"""Generate self-contained SVG contact buttons."""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTACTS = [
    ('linkedin', 'LinkedIn', 'Perfil profissional', '#1BA9FF'),
    ('email', 'E-mail', 'gabriel.scferreira@hotmail.com', '#00FF66'),
    ('github', 'GitHub', '@gabr1elscf', '#00D9EF'),
]


def render(slug, label, detail, color):
    if slug == 'email':
        icon = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#00FF66" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="4.5" width="19" height="15" rx="3"/><path d="m3.5 6 8.5 7 8.5-7"/></svg>'
    else:
        icon = (ROOT/'assets/icons'/f'{slug}.svg').read_text(encoding='utf-8')
        if slug == 'github':
            icon = icon.replace('#181616', '#d8efff')
    data = b64encode(icon.encode()).decode('ascii')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="264" height="84" viewBox="0 0 264 84" role="img" aria-labelledby="title desc">
  <title id="title">{escape(label)}</title>
  <desc id="desc">{escape(detail)}</desc>
  <rect x=".5" y=".5" width="263" height="83" rx="12" fill="#0c1b2b" stroke="#24455d"/>
  <path d="M17 1H247" stroke="{color}" stroke-width="2" opacity=".75"/>
  <image x="18" y="17" width="25" height="25" href="data:image/svg+xml;base64,{data}"/>
  <g font-family="'Segoe UI',Arial,sans-serif">
    <text x="54" y="35" fill="#edf6ff" font-size="17" font-weight="600">{escape(label)}</text>
    <text x="244" y="34" fill="{color}" font-size="17" text-anchor="end">&#8599;</text>
    <text x="18" y="65" fill="#aec5d8" font-size="12.5">{escape(detail)}</text>
  </g>
</svg>
'''


if __name__ == '__main__':
    target = ROOT/'assets/contact'
    target.mkdir(exist_ok=True)
    for contact in CONTACTS:
        (target/f'{contact[0]}.svg').write_text(render(*contact),encoding='utf-8')
    print('Three local contact buttons generated.')
