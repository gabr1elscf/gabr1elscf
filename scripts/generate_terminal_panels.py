"""Generate self-contained, ASCII-only SVG terminal replays using Python 3."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GREEN = '#00FF66'
BLUE = '#1BA9FF'
MUTED = '#93a5b8'
FONT = "'Fira Code', 'Cascadia Code', Consolas, monospace"


def text(x, y, value, color='#e6edf3', size=15, extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {extra}>{escape(value)}</text>'


def animate(attr, values, times, duration, mode='linear'):
    return (f'<animate attributeName="{attr}" values="{values}" keyTimes="{times}" '
            f'dur="{duration}s" calcMode="{mode}" repeatCount="indefinite"/>')


def window(title, height, badge):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{height}" viewBox="0 0 720 {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(title)}</title>',
        '<desc id="desc">Replay visual simulado. Nao e um terminal interativo nem uma medicao em tempo real. Desenho proprio com referencia visual em dalin.dev.</desc>',
        f'<g font-family="{FONT}">',
        f'<rect x="1" y="1" width="718" height="{height-2}" rx="12" fill="#0d1117" stroke="#303b48"/>',
        '<path d="M13 1H707Q719 1 719 13V38H1V13Q1 1 13 1" fill="#161b22"/>',
        '<path d="M1 38H719" stroke="#303b48"/>',
        '<circle cx="20" cy="20" r="5" fill="#ff5f57"/><circle cx="38" cy="20" r="5" fill="#febc2e"/><circle cx="56" cy="20" r="5" fill="#28c840"/>',
        text(80, 24, title, MUTED, 12),
        text(700, 24, badge, GREEN, 11, 'text-anchor="end"'),
    ]


def reveal(identifier, x, y, width, start, finish, duration):
    return (f'<defs><clipPath id="{identifier}"><rect x="{x}" y="{y}" width="{width}" height="23">'
            + animate('width', f'0;0;{width};{width}', f'0;{start/duration:.6f};{finish/duration:.6f};1', duration)
            + '</rect></clipPath></defs>')


def ask():
    duration = 36
    scenes = [
        ('quem e Gabriel?', 'PERFIL', [
            'Gabriel de Sousa Carvalho Ferreira',
            'Graduando em Engenharia de Software',
            'na PUC Minas, Belo Horizonte.',
            '',
            'Foco: Backend e Full-Stack.',
            'Projetos academicos feitos em equipe.',
        ]),
        ('qual e a sua stack?', 'STACK', [
            'Java 21 / Spring Boot / PostgreSQL',
            'Redis / RabbitMQ / Docker',
            'PHP / Laravel 11 / MySQL',
            'React no desenvolvimento de interfaces.',
            '',
            'APIs, dados e integracao de sistemas.',
        ]),
        ('quais sao os projetos?', 'PROJETOS', [
            'Portal Prefeitura: informacao publica.',
            'InfraSports: espacos e atividades.',
            'Hotel Descanso Garantido: hospedagens.',
            'FrameTech: solicitacao de servicos.',
            '',
            'Todos sao projetos em equipe.',
        ]),
    ]
    s = window('gabriel.dev / ask-replay', 410, 'REPLAY')
    s += [text(24, 65, 'PERGUNTE SOBRE', MUTED, 11),
          text(170, 65, 'perfil  /  stack  /  projetos', BLUE, 12),
          '<rect x="20" y="80" width="680" height="42" rx="8" fill="#091710" stroke="#237a4d"/>',
          text(32, 107, '>', GREEN, 20),
          '<path d="M20 140H700M465 140V365" stroke="#25303c"/>',
          text(24, 162, 'RESPOSTA PREDEFINIDA', MUTED, 10),
          text(486, 162, 'CLASSIFICADOR VISUAL', MUTED, 10)]
    for i, (question, category, lines) in enumerate(scenes):
        start = i * 12
        end = (i + 1) * 12
        # Visibility and every reveal share one timeline to avoid loop drift.
        times = [0, start / duration, (end - .22) / duration, end / duration, 1] if i else [0, (end-.22)/duration, end/duration, 1]
        values = '0;1;1;0;0' if i else '1;1;0;0'
        if times[-2] == times[-1]:
            times = times[:-1]
            values = ';'.join(values.split(';')[:-1])
        s.append(f'<g opacity="{1 if i == 0 else 0}">')
        s.append(animate('opacity', values, ';'.join(f'{v:.6f}' for v in times), duration, 'discrete'))
        qwidth = len(question) * 9
        s.append(reveal(f'question-{i}', 54, 86, qwidth, start+.25, start+1.7, duration))
        s.append(text(54, 107, question, '#e6edf3', 15, f'clip-path="url(#question-{i})" textLength="{qwidth}" lengthAdjust="spacingAndGlyphs"'))
        s.append('<rect x="54" y="91" width="2" height="20" fill="#00FF66">')
        s.append(animate('x', f'54;54;{54+qwidth};{54+qwidth}', f'0;{(start+.25)/duration:.6f};{(start+1.7)/duration:.6f};1', duration))
        s.append(animate('opacity', '1;0;1', '0;0.5;1', '.9', 'discrete')+'</rect>')
        for j, line in enumerate(lines):
            if not line:
                continue
            y = 197 + j * 25
            width = len(line) * 10.2
            t = start + 2 + j * .65
            s.append(reveal(f'answer-{i}-{j}', 24, y-18, width, t, t+.58, duration))
            s.append(text(24, y, line, GREEN if j == 0 else '#e6edf3', 16,
                          f'clip-path="url(#answer-{i}-{j})" textLength="{width}" lengthAdjust="spacingAndGlyphs"'))
        for j, label in enumerate(['PERFIL', 'STACK', 'PROJETOS']):
            y = 230 + j * 43
            active = i == j
            color = GREEN if active else '#52677c'
            s += [f'<path d="M490 189H508V{y-5}H530" stroke="{color}" fill="none" opacity=".7"/>',
                  f'<circle cx="530" cy="{y-5}" r="4" fill="{color}"/>',
                  text(544, y, label, color, 13),
                  f'<rect x="544" y="{y+10}" width="130" height="4" rx="2" fill="#1c2b3b"/>']
            if active:
                s.append(f'<rect x="544" y="{y+10}" width="130" height="4" rx="2" fill="{GREEN}">'+animate('opacity', '.45;1;.45', '0;.5;1', '2.4')+'</rect>')
        s += [text(486, 350, 'ROTA: '+category, GREEN, 12), '</g>']
    s += ['<path d="M1 370H719" stroke="#25303c"/>',
          text(24, 395, 'Respostas escritas / animacao local / sem IA em execucao', MUTED, 12), '</g></svg>']
    return '\n'.join(s)


def logs():
    s = window('gabr1elscf / agent-loop.log', 430, 'SIMULADO')
    entries = [
        ('00:01', 'frametech', 'Java 21 / Spring Boot: build iniciado', BLUE),
        ('00:03', 'testes', 'JUnit + Mockito: exemplo de suite OK', GREEN),
        ('00:05', 'dados', 'PostgreSQL / Redis: conexoes OK', BLUE),
        ('00:07', 'eventos', 'RabbitMQ: fila de exemplo pronta', BLUE),
        ('00:09', 'containers', 'Docker: imagem de demonstracao criada', GREEN),
        ('00:11', 'portal', 'Laravel 11 / MySQL: build de exemplo OK', GREEN),
        ('00:13', 'infrasports', 'Node.js: verificacao de exemplo OK', GREEN),
        ('00:15', 'hotel', 'C++: verificacao de exemplo OK', GREEN),
        ('00:17', 'ci', 'GitHub Actions: pipeline ilustrativo OK', GREEN),
    ]
    for i, (stamp, label, message, color) in enumerate(entries):
        start = .4 + i * 1.1
        s.append('<g>'+animate('opacity', '0;0;1;1;0', f'0;{start/18:.6f};{(start+.18)/18:.6f};0.94;1', 18))
        s += [text(22, 70+i*24, '['+stamp+']', MUTED, 12),
              text(87, 70+i*24, label, BLUE, 13),
              text(190, 70+i*24, message, color, 13), '</g>']
    s += ['<path d="M20 287H700" stroke="#25303c"/>',
          text(24, 313, 'build.loop', BLUE, 14),
          text(700, 313, 'BUILD > TESTE > PACOTE > DEPLOY', MUTED, 11, 'text-anchor="end"'),
          '<rect x="24" y="330" width="672" height="9" rx="4" fill="#1b2938"/>',
          '<rect x="24" y="330" width="672" height="9" rx="4" fill="#00FF66">'+animate('width', '0;672;672;0', '0;.8;.94;1', 18)+'</rect>',
          text(24, 367, 'Projetos em equipe / pratica de desenvolvimento', '#e6edf3', 14),
          text(24, 400, 'LOGS SIMULADOS - nao indicam deploys ou testes reais.', MUTED, 12), '</g></svg>']
    return '\n'.join(s)


if __name__ == '__main__':
    target = ROOT / 'img'
    target.mkdir(exist_ok=True)
    for name, content in [('ask-replay.svg', ask()), ('agent-loop.svg', logs())]:
        content.encode('ascii')
        (target / name).write_text(content+'\n', encoding='ascii')
        print(f'Generated img/{name} ({len(content)} bytes)')
