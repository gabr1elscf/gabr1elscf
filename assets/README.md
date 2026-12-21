# Recursos do perfil

Paleta do painel: fundo `#071321`, ciano `#00d9ef`, verde `#39ff14` e azul `#168cff`. O GitHub controla o fundo do restante da página conforme o tema do visitante.

## Ícones

As marcas das tecnologias são distribuídas pelo [Devicon](https://github.com/devicons/devicon/tree/master/icons), com licença em [icons/LICENSE.devicon](icons/LICENSE.devicon). O símbolo do Express usa cinza para permanecer legível nos temas claro e escuro.

O ícone Leaflet vem de [Simple Icons 11.0.0](https://github.com/simple-icons/simple-icons/blob/11.0.0/icons/leaflet.svg), sob [CC0](icons/LICENSE.simple-icons). As marcas pertencem aos respectivos titulares. Nenhum desses ícones representa certificação ou nível de domínio.

## Fontes do conteúdo

- Formação e contatos: confirmados pelo titular durante a personalização.
- Nome completo e participação acadêmica: [InfraSports](https://github.com/gabr1elscf/InfraSports-Hospedagem#equipe-e-licença).
- Tecnologias web: [package.json do InfraSports](https://github.com/gabr1elscf/InfraSports-Hospedagem/blob/main/codigo/package.json) e documentação do projeto.
- C++, CMake e Git: [Hotel Descanso Garantido](https://github.com/gabr1elscf/HotelDescansoGarantido).
- Java e PowerShell: [Estoque Fácil](https://github.com/gabr1elscf/ProjetoWeb1).
- Estatísticas: API oficial do GitHub; [metodologia e atualização](github-metrics.md).

## Banner

O [banner](banner.png) foi fornecido pelo titular e armazenado sem edição, recorte ou recompressão. A identidade de conteúdo foi conferida por SHA-256 antes e depois da organização do arquivo. O README informa somente a largura para manter a proporção original.

## Cobrinha de contribuições

O workflow [snake.yml](../.github/workflows/snake.yml) usa Platane/snk para gerar SVGs com o histórico real disponibilizado pelo GitHub. O usuário é identificado por `github.repository_owner`. A cobrinha usa verde neon `#00FF66`; os quadrados usam tons de azul, incluindo `#1BA9FF`.

Há versões para temas claro e escuro, selecionadas pelo elemento `<picture>`. Os arquivos ficam em `assets/snake/` na branch `output`, com histórico preservado. O README aponta para essa branch por URLs absolutas. A coleta respeita o acesso do token e a visibilidade de contribuições disponibilizada pelo GitHub.

O workflow executa diariamente às 06:17 UTC (03:17 em Brasília), quando sua configuração muda em `main`, e manualmente em **Actions → Atualizar cobrinha de contribuições → Run workflow**. Usa `GITHUB_TOKEN`, permissão `contents: write` restrita ao job e Actions fixadas por SHA. Não exige cadastrar token pessoal ou ativar GitHub Pages.

O arquivo decorativo [snake.svg](snake.svg) foi preservado como alternativa, mas não é utilizado no README.
