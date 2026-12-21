# Calendarios e stack

Os SVGs sao gerados por `scripts/generate_profile_visuals.py`, com desenho proprio inspirado nos componentes do projeto Metrics fornecido como referencia. Nao utilizam o servico desativado skyline.github.com nem representam um servico oficial do GitHub.

- `isometric-calendar.svg`: calendario isometrico dos ultimos 12 meses.
- `github-skyline.svg`: visualizacao 3D do ano corrente, inspirada no GitHub Skyline. As alturas sao proporcionais aos totais diarios; a animacao e apenas um movimento visual suave da vista 3D.
- `technology-environments.svg`: painel visual com a stack informada pelo titular. Nao e uma medicao de uso ou dominio.
- `contribution-data.json`: dados agregados devolvidos pela API GraphQL oficial do GitHub, com a data da coleta. Nenhum token e armazenado.

Os calendarios representam contribuicoes disponibilizadas pelo GitHub, que podem incluir commits, issues, pull requests e revisoes; nao apenas commits. A visibilidade de atividade privada depende do GitHub e do acesso do token. Dias sem contribuicoes aparecem planos. Os totais sao verificados contra a soma diaria antes da publicacao.

O workflow `profile-visuals.yml` atualiza os arquivos diariamente as 06:37 UTC (03:37 em Brasilia), manualmente via Actions e quando seu codigo muda. Usa o GITHUB_TOKEN temporario do proprio job. Em caso de falha na API, a geracao para sem substituir os calendarios por dados de exemplo.
