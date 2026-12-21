"""Generate local terminal-style README section headings."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADINGS = [
    ('sobre-mim', '01', 'sobre_mim', 'Sobre mim'),
    ('tecnologias-e-ferramentas', '02', 'tecnologias_e_ferramentas', 'Tecnologias e ferramentas'),
    ('tecnologias-e-ambientes', '02.1', 'tecnologias_e_ambientes', 'Tecnologias e ambientes'),
    ('mapa-da-minha-stack', '02.2', 'mapa_da_minha_stack', 'Mapa da minha stack'),
    ('projetos-academicos', '03', 'projetos_academicos', 'Projetos acadêmicos'),
    ('desenvolvimento-em-terminal', '04', 'desenvolvimento_em_terminal', 'Desenvolvimento em terminal'),
    ('estatisticas-do-github', '05', 'estatisticas_do_github', 'Estatísticas do GitHub'),
    ('calendario-isometrico', '05.1', 'calendario_isometrico', 'Calendário isométrico'),
    ('git-skyline', '05.2', 'git_skyline', 'Git Skyline'),
    ('contato', '06', 'contato', 'Contato'),
    ('minhas-contribuicoes', '07', 'minhas_contribuicoes', 'Minhas contribuições'),
]


def render(number, function, title):
    label = f'{number}. // {function}()'
    width = len(label)*15
    cursor = 22+width+19
    line = cursor+24
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="70" viewBox="0 0 1000 70" role="img" aria-labelledby="title">
  <title id="title">{escape(number+'. '+title)}</title>
  <style>@media(prefers-reduced-motion:reduce){{.motion{{display:none}}}}</style>
  <rect width="1000" height="70" rx="10" fill="#101C2B"/>
  <rect width="4" height="70" rx="2" fill="#1BA9FF"/>
  <text x="22" y="44" font-family="'Cascadia Code','Fira Code',Consolas,monospace" font-size="25" font-weight="700" fill="#1BA9FF" textLength="{width}" lengthAdjust="spacingAndGlyphs">{escape(label)}</text>
  <rect class="motion" x="{cursor}" y="22" width="2" height="27" rx="1" fill="#00D9EF">
    <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.42;.5;.92;1" dur="1.2s" repeatCount="indefinite"/>
  </rect>
  <path d="M{line} 35H970" stroke="#1BA9FF" stroke-width="2" stroke-linecap="round" opacity=".75"/>
  <circle class="motion" cx="970" cy="35" r="3.5" fill="#00D9EF">
    <animate attributeName="opacity" values=".4;1;.4" dur="3s" repeatCount="indefinite"/>
  </circle>
</svg>
'''


if __name__ == '__main__':
    target = ROOT / 'assets/headers'
    target.mkdir(exist_ok=True)
    for slug, number, function, title in HEADINGS:
        (target / f'{slug}.svg').write_text(render(number,function,title),encoding='utf-8')
    print(f'Generated {len(HEADINGS)} section headings.')
