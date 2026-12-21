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

O workflow [snake.yml](../.github/workflows/snake.yml) usa [Platane/snk](https://github.com/Platane/snk), identifica o usuário por `github.repository_owner` e consulta o histórico real disponibilizado pela API do GitHub. Não há dados de demonstração ou contribuições artificiais. A visibilidade de contribuições privadas depende das configurações do GitHub e do acesso do token automático.

Executa diariamente às 06:17 UTC (03:17 em Brasília), manualmente por **Actions → Atualizar cobrinha de contribuições → Run workflow**, e quando sua configuração é alterada em `main`. Agendamentos do GitHub podem sofrer atrasos e são desabilitados em repositórios públicos após 60 dias sem atividade.

Os SVGs são publicados em `assets/snake/` na branch dedicada `output`, com histórico preservado. O README usa URLs absolutas para essa branch, pois caminhos relativos apontariam para `main`. Não exige ativar GitHub Pages nem cadastrar um token pessoal: o job tem `contents: write` e usa `GITHUB_TOKEN`. As Actions estão fixadas por SHA.

As versões clara e escura compartilham a cobrinha `#00FF66`, com tons de azul, ciano e verde nos quadrados. A seleção automática de tema usa `<picture>` e `prefers-color-scheme`.
