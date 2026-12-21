"""Generate GitHub-compatible project cards with embedded original logos."""
from base64 import b64encode
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = [
    ('portal-prefeitura', 'Portal Prefeitura', '#1BA9FF',
     ['Portal para editais, programas de governo',
      'e comunicados oficiais, com foco em',
      'usabilidade e acesso por dispositivos móveis.'],
     ['PHP', 'Laravel', 'MySQL'], 'Acesso restrito'),
    ('infrasports', 'InfraSports', '#00FF66',
     ['Descoberta de espaços esportivos em BH.',
      'Mapa interativo, avaliações, favoritos',
      'e organização de treinos.'],
     ['JavaScript', 'Node.js', 'Leaflet'], 'Abrir repositório'),
    ('hotel-descanso-garantido', 'Hotel Descanso Garantido', '#00D9EF',
     ['Gestão hoteleira pelo terminal: clientes,',
      'quartos, estadias e controle de conflitos',
      'de hospedagem, com persistência local.'],
     ['C++17', 'CMake', 'Arquivos'], 'Abrir repositório'),
    ('frametech', 'FrameTech', '#FF7139',
     ['Solicitação e acompanhamento de serviços.',
      'Propostas e comunicação entre clientes',
      'e prestadores em uma única plataforma.'],
     ['React', 'Spring Boot', 'PostgreSQL'], 'Abrir repositório'),
]


def generate(slug, title, color, lines, technologies, link_label):
    logo = b64encode((ROOT / 'assets/projects' / f'{slug}.png').read_bytes()).decode('ascii')
    is_portal = slug == 'portal-prefeitura'
    logo_box = 'x="347" y="10" width="54" height="54"' if is_portal else 'x="309" y="12" width="92" height="48"'
    logo_clip = ' clip-path="url(#portal-logo)"' if is_portal else ''
    framed_logos = {
        'frametech': ('220 260 1080 420', 1536, 1024),
        'infrasports': ('100 390 1020 480', 1254, 1254),
    }
    if slug in framed_logos:
        viewbox, source_width, source_height = framed_logos[slug]
        logo_element = (f'<svg {logo_box} viewBox="{viewbox}" preserveAspectRatio="xMidYMid meet" overflow="hidden">'
                        f'<image width="{source_width}" height="{source_height}" href="data:image/png;base64,{logo}"/></svg>')
    else:
        logo_element = f'<image {logo_box}{logo_clip} preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{logo}"/>'
    result = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="420" height="204" viewBox="0 0 420 204" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)} - projeto em equipe</title>',
        f'<desc id="desc">{escape(" ".join(lines))} Tecnologias: {escape(", ".join(technologies))}.</desc>',
        '<defs><clipPath id="card"><rect width="420" height="204" rx="14"/></clipPath></defs>',
        '<defs><clipPath id="portal-logo"><rect x="347" y="10" width="54" height="54" rx="13.5"/></clipPath></defs>' if is_portal else '',
        '<style>text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}.bg{fill:#0d1117;stroke:#30363d}.title{fill:#f0f6fc}.body{fill:#b6c2cf}.chip{fill:#1c2330}.tag{fill:#d0d9e3}@media(prefers-color-scheme:light){.bg{fill:#fff;stroke:#d0d7de}.title{fill:#1f2328}.body{fill:#4e5d6c}.chip{fill:#eef1f5}.tag{fill:#334155}}</style>',
        '<rect class="bg" x=".5" y=".5" width="419" height="203" rx="14"/>',
        f'<g clip-path="url(#card)"><rect width="6" height="204" fill="{color}"/></g>',
        f'<text class="title" x="24" y="34" font-size="18" font-weight="700">{escape(title)}</text>',
        f'<text x="24" y="56" fill="{color}" font-size="11" font-weight="600" letter-spacing=".5">PROJETO ACADÊMICO / EM EQUIPE</text>',
        logo_element,
    ]
    for i, line in enumerate(lines):
        result.append(f'<text class="body" x="24" y="{91+i*19}" font-size="13">{escape(line)}</text>')
    x = 24
    for label in technologies:
        width = round(len(label)*6.1+18)
        result += [f'<rect class="chip" x="{x}" y="157" width="{width}" height="23" rx="11.5"/>',
                   f'<text class="tag" x="{x+width/2}" y="172" text-anchor="middle" font-size="10.5">{escape(label)}</text>']
        x += width + 7
    result.append(f'<text x="398" y="195" fill="{color}" text-anchor="end" font-size="11" font-weight="600">{escape(link_label)} &#8594;</text>')
    result.append('</svg>')
    return '\n'.join(result)+'\n'


if __name__ == '__main__':
    target = ROOT / 'assets/projects/cards'
    target.mkdir(exist_ok=True)
    for project in PROJECTS:
        dest = target / f'{project[0]}.svg'
        dest.write_text(generate(*project), encoding='utf-8')
        print(f'Generated {dest.relative_to(ROOT)}')
