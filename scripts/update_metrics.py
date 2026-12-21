"""Gera um painel local de linguagens a partir da API publica do GitHub."""
import json
import math
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = 'gabr1elscf'
COLORS = ['#00D9EF', '#00FF66', '#1BA9FF', '#A6C8FF', '#68DED1', '#B0C4DE', '#7899BD', '#427C9B']


def get(url):
    request = Request(url, headers={'User-Agent': 'github-profile-metrics'})
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def render(rows, stamp, mobile=False):
    total = sum(count for _, count in rows)
    width = 380 if mobile else 760
    grid_y = 310 if mobile else 100
    tile_width = 160 if mobile else 198
    grid_x = 24 if mobile else 316
    height = max(365, grid_y + math.ceil(len(rows) / 2) * 66 + 47)
    cx, cy, radius = (190, 195, 76) if mobile else (158, 218, 94)
    circumference = 2 * math.pi * radius
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           '<title id="title">Linguagens em foco - Gabriel</title>',
           f'<desc id="desc">Distribuição por bytes de código público, sem forks. Coleta: {escape(stamp)}.</desc>',
           f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="18" fill="#0B1119" stroke="#233646"/>',
           '<g font-family="Segoe UI,Arial,sans-serif">',
           '<text x="24" y="35" fill="#00FF66" font-family="monospace" font-size="11" letter-spacing="2">CODE / INSIGHTS</text>',
           '<text x="24" y="66" fill="#E5F1FA" font-size="24" font-weight="600">Linguagens em foco</text>',
           f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="#172735" stroke-width="17"/>']
    offset = 0
    for index, (_, count) in enumerate(rows):
        length = count / total * circumference if total else 0
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="{COLORS[index % len(COLORS)]}" stroke-width="17" stroke-dasharray="{max(0, length-2):.4f} {circumference:.4f}" stroke-dashoffset="{-offset:.4f}" transform="rotate(-90 {cx} {cy})"/>')
        offset += length
    svg.extend([f'<text x="{cx}" y="{cy+4}" text-anchor="middle" fill="#00FF66" font-family="monospace" font-size="32">&lt;/&gt;</text>',
                f'<text x="{cx}" y="{cy+29}" text-anchor="middle" fill="#93ABBD" font-size="12">código público</text>'])
    for index, (name, count) in enumerate(rows):
        x = grid_x + (index % 2) * (tile_width + 12)
        y = grid_y + (index // 2) * 66
        percent = count / total * 100 if total else 0
        color = COLORS[index % len(COLORS)]
        svg.extend([f'<rect x="{x}" y="{y}" width="{tile_width}" height="54" rx="9" fill="#101E2A"/>',
                    f'<circle cx="{x+14}" cy="{y+18}" r="3" fill="{color}"/>',
                    f'<text x="{x+25}" y="{y+22}" fill="#D3E3EF" font-size="12">{escape(name)}</text>',
                    f'<text x="{x+tile_width-12}" y="{y+43}" text-anchor="end" fill="{color}" font-family="monospace" font-size="16" font-weight="600">{percent:.1f}%</text>'])
    if not rows:
        svg.append(f'<text x="{width/2}" y="{height-65}" text-anchor="middle" fill="#93ABBD" font-size="13">Nenhum dado de linguagem disponível.</text>')
    svg.extend([f'<path d="M24 {height-38}H{width-24}" stroke="#20313F"/>',
                f'<text x="24" y="{height-17}" fill="#93ABBD" font-size="10">Bytes de código · GitHub API · {escape(stamp)}</text>',
                '</g></svg>'])
    return '\n'.join(svg)


def main():
    repos = []
    page = 1
    while True:
        batch = get(f'https://api.github.com/users/{USER}/repos?per_page=100&page={page}')
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    languages = Counter()
    for repo in repos:
        if not repo['fork']:
            languages.update(get(repo['languages_url']))
    rows = languages.most_common()
    total = sum(languages.values())
    stamp = datetime.now(timezone.utc).strftime('%d/%m/%Y %H:%M UTC')
    assets = ROOT / 'assets'
    assets.mkdir(exist_ok=True)
    for filename, mobile in [('github-metrics.svg', False), ('github-metrics-mobile.svg', True)]:
        (assets / filename).write_text(render(rows, stamp, mobile), encoding='utf-8')
    text = f'# Linguagens de @{USER}\n\nColeta: {stamp}.\n\n| Linguagem | Bytes | Percentual |\n| --- | ---: | ---: |\n'
    for name, count in rows:
        percent = count / total * 100 if total else 0
        text += f'| {name} | {count} | {percent:.2f}% |\n'
    text += '\n## Metodologia e atualização\n\nFonte: [API oficial do GitHub](https://api.github.com/users/gabr1elscf/repos?per_page=100). A distribuição soma os bytes retornados pelo endpoint `languages` de cada repositório público próprio, sem forks. Não mede proficiência, tempo de trabalho ou contribuições privadas.\n\nOs arquivos são um retrato da data indicada. Para atualizar, execute `python scripts/update_metrics.py` na raiz e publique os arquivos alterados. O script usa apenas a biblioteca padrão e exige acesso à API do GitHub.\n'
    (assets / 'github-metrics.md').write_text(text, encoding='utf-8')
    print('Painel de linguagens atualizado.')


if __name__ == '__main__':
    main()
