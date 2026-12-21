"""Atualiza as métricas públicas: python scripts/update_metrics.py (Python 3)."""
import json
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = 'gabr1elscf'


def get(url):
    request = Request(url, headers={'User-Agent': 'github-profile-metrics'})
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    repos = []
    page = 1
    while True:
        batch = get(f'https://api.github.com/users/{USER}/repos?per_page=100&page={page}')
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    originals = [repo for repo in repos if not repo['fork']]
    languages = Counter()
    for repo in originals:
        languages.update(get(repo['languages_url']))
    total = sum(languages.values())
    stamp = datetime.now(timezone.utc).strftime('%d/%m/%Y %H:%M UTC')
    projects = sum(repo['name'] != USER for repo in originals)
    stars = sum(repo['stargazers_count'] for repo in originals)
    rows = languages.most_common()
    height = 185 + len(rows) * 36
    colors = ['#00d9ef', '#39ff14', '#168cff', '#a6c8ff', '#68ded1', '#b0c4de', '#7899bd']
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {height}" role="img" aria-labelledby="title desc">',
           '<title id="title">GitHub público · gabr1elscf</title>',
           f'<desc id="desc">{len(repos)} repositórios públicos, {projects} projetos próprios e {stars} estrelas. Linguagens por bytes de código. Coleta: {stamp}.</desc>',
           f'<rect x="1" y="1" width="758" height="{height-2}" rx="14" fill="#071321" stroke="#174764"/>',
           '<path d="M24 1h210" stroke="#39ff14" stroke-width="2"/>',
           '<g font-family="Segoe UI,Arial,sans-serif">',
           '<text x="28" y="37" fill="#00d9ef" font-size="18" font-weight="600">GITHUB / VISÃO PÚBLICA</text>']
    for x, value, label in [(28, len(repos), 'Repositórios'), (280, projects, 'Projetos próprios'), (532, stars, 'Estrelas recebidas')]:
        svg.append(f'<text x="{x}" y="84" fill="#f0f6fc" font-size="30" font-weight="700">{value}</text><text x="{x}" y="108" fill="#a8bfd3" font-size="14">{label}</text>')
    svg.append('<text x="28" y="149" fill="#f0f6fc" font-size="16">Linguagens · distribuição por bytes</text>')
    for index, (name, count) in enumerate(rows):
        y = 178 + index * 36
        percent = count / total * 100 if total else 0
        color = colors[index % len(colors)]
        svg.append(f'<text x="28" y="{y}" fill="#c4d7e7" font-size="14">{escape(name)}</text><rect x="170" y="{y-11}" width="480" height="8" rx="4" fill="#142a3f"/><rect x="170" y="{y-11}" width="{percent*4.8:.2f}" height="8" rx="4" fill="{color}"/><text x="730" y="{y}" text-anchor="end" fill="{color}" font-size="14">{percent:.1f}%</text>')
    svg.append(f'<text x="28" y="{height-16}" fill="#a8bfd3" font-size="12">API GitHub · {stamp}</text></g></svg>')
    assets = ROOT / 'assets'
    assets.mkdir(exist_ok=True)
    (assets / 'github-metrics.svg').write_text('\n'.join(svg), encoding='utf-8')
    mobile = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 {height+20}" role="img"><title>Métricas públicas de gabr1elscf</title>',
              f'<rect x="1" y="1" width="378" height="{height+18}" rx="12" fill="#071321" stroke="#174764"/>',
              '<g font-family="Segoe UI,Arial,sans-serif"><text x="20" y="34" fill="#00d9ef" font-size="17" font-weight="600">GITHUB / VISÃO PÚBLICA</text>']
    for x, value, label in [(20, len(repos), 'Repositórios'), (145, projects, 'Projetos próprios'), (280, stars, 'Estrelas')]:
        mobile.append(f'<text x="{x}" y="79" fill="#f0f6fc" font-size="28">{value}</text><text x="{x}" y="101" fill="#a8bfd3" font-size="12">{label}</text>')
    mobile.append('<text x="20" y="142" fill="#f0f6fc" font-size="15">Linguagens · bytes de código</text>')
    for index, (name, count) in enumerate(rows):
        y = 174 + index * 36
        percent = count / total * 100 if total else 0
        mobile.append(f'<circle cx="24" cy="{y-5}" r="4" fill="{colors[index % len(colors)]}"/><text x="38" y="{y}" fill="#c4d7e7" font-size="15">{escape(name)}</text><text x="356" y="{y}" text-anchor="end" fill="#00d9ef" font-size="15">{percent:.1f}%</text>')
    mobile.append(f'<text x="20" y="{height}" fill="#a8bfd3" font-size="11">API GitHub · {stamp}</text></g></svg>')
    (assets / 'github-metrics-mobile.svg').write_text('\n'.join(mobile), encoding='utf-8')
    text = f'# Métricas públicas de @{USER}\n\nColeta: {stamp}.\n\n- Repositórios públicos: {len(repos)}\n- Projetos próprios, excluindo o perfil e forks: {projects}\n- Estrelas dos repositórios próprios: {stars}\n\n| Linguagem | Bytes | Percentual |\n| --- | ---: | ---: |\n'
    for name, count in rows:
        text += f'| {name} | {count} | {count / total * 100:.2f}% |\n'
    text += '\n## Metodologia e atualização\n\nFonte: [API oficial do GitHub](https://api.github.com/users/gabr1elscf/repos?per_page=100). A distribuição soma os bytes retornados pelo endpoint `languages` de cada repositório público próprio, sem forks. Não mede proficiência, tempo de trabalho ou contribuições privadas.\n\nOs arquivos são um retrato da data indicada. Para atualizar, execute `python scripts/update_metrics.py` na raiz e publique os arquivos alterados. O script usa apenas a biblioteca padrão e exige acesso à API do GitHub.\n'
    (assets / 'github-metrics.md').write_text(text, encoding='utf-8')
    print(f'Métricas atualizadas: {len(repos)} repositórios, {len(rows)} linguagens.')


if __name__ == '__main__':
    main()
