<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/banner-pt-BR-dark.svg">
  <img src="docs/brand/banner-pt-BR-light.svg" alt="Open Source Brazilian Intelligence Agency: portal independente de inteligência de fontes abertas sobre o Brasil que sela 14 arquivos numa cadeia SHA-256 e abriga a cópia com hash do dossiê 001" width="100%">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**O portal de dossiês sobre política e dados públicos do Brasil, feitos só com fonte pública. Guarda um dossiê até agora. Projeto independente, sem vínculo com governo ou órgão público.**

![licença: Apache-2.0 + CC BY 4.0](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0-blue)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational)
![testes](https://img.shields.io/badge/tests-6_passing-brightgreen)
![reproduzível](https://img.shields.io/badge/sealed-SHA--256_chain-success)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18563/badge)](https://www.bestpractices.dev/projects/18563)

[brazilian.agency](https://brazilian.agency) · [Dossiê 001](https://brazilian.agency/dossies/001-raio-x-do-brasil/) · [Repositório do dossiê](https://github.com/ulissesflores/brazil-governments-factcheck) · [DOI 10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103)

</div>

> [!IMPORTANT]
> **Achado.** O portal guarda um dossiê: a cópia com hash da página dele, de 2026-10-28, com três frases corrigidas em 2026-12-23. Sela 14 arquivos numa cadeia SHA-256 e não mede nada sobre o Brasil. Os números do dossiê citados abaixo são os que a página inicial do portal declara; a conferência foi feita no repositório do próprio dossiê e não é refeita aqui.

> [!NOTE]
> Este repositório contém só o portal. Cada dossiê fica no seu próprio repositório, com cadeia de hash, pré-registro, testes e DOI; o portal copia a página publicada e registra o hash da cópia e a origem.

**O dossiê.** O dossiê 001, *Raio-X do Brasil por governo*, é escrito em português. O repositório do dossiê, [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck), reúne os dados, a regra, os testes e o DOI de conceito `10.5281/zenodo.23604103` (todas as versões). A metodologia está documentada em [português](https://github.com/ulissesflores/brazil-governments-factcheck/blob/main/docs/pt-BR/METHODOLOGY.md) lá, e também em inglês, espanhol, italiano e hebraico. O portal não tem artigo próprio.

## O que este repositório contribui

1. **Um portal estático, sem CMS e sem banco de dados**, servido pelo GitHub Pages com o domínio `brazilian.agency`: página inicial, páginas dos dossiês, metadados para busca e compartilhamento (canonical, Open Graph, JSON-LD de Organization, WebSite e Dataset), sitemap e robots.
2. **Um selo**: `make_provenance.py` encadeia o SHA-256 de 14 arquivos num único `chain_hash` e registra, para o dossiê, o hash da página copiada, o repositório de origem e o DOI.
3. **Testes estruturais selecionados** (não uma auditoria completa): os links e ativos locais da página inicial existem, a página inicial tem os metadados de busca e compartilhamento e os tipos JSON-LD, a página inicial declara a independência do projeto, os endereços do sitemap existem e o robots e o CNAME batem, e a página do dossiê tem o hash registrado para a cópia dela.

## Em resumo

| Item | Valor |
|---|---|
| Dossiês publicados | 1: *Raio-X do Brasil por governo*, DOI de conceito `10.5281/zenodo.23604103` |
| Página do dossiê guardada | retrato de 2026-10-28 com três frases corrigidas em 2026-12-23, sha256 da fonte `28036e908ce427f9…` |
| Arquivos sob o selo | 14 |
| Testes | 6 em `tests/` (pytest), mais as checagens do README em `tests_readme/` |
| Dependências de execução | 0 (somente a biblioteca padrão do Python); pytest só para rodar os testes |
| Python | 3.11 e 3.12 (a matriz do CI) |
| Hospedagem | GitHub Pages, domínio próprio `brazilian.agency` |

## Início rápido

```bash
git clone https://github.com/ulissesflores/brazilian.agency && cd brazilian.agency
python3 -m pip install -r requirements.txt   # pytest, preciso só para os testes; pede rede
python3 run_all.py
```

Saída esperada (o tempo decorrido varia):

```text
=== 1/2 pytest ===
......                                                                   [100%]
6 passed in 0.04s
=== 2/2 provenance ===
provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f
run_all: OK (codes [0, 0])
```

Sem o pytest, a etapa de testes não consegue começar e o `run_all.py` termina em `run_all: FAILED (codes [1, 0])`, enquanto a conferência do selo continua passando. A arte do README e os cinco arquivos README são travados por uma checagem à parte:

```bash
python3 -m unittest discover -s tests_readme
```

## Atualizar um dossiê

Rode `python3 sync_dossie.py <published-page.html> 001-raio-x-do-brasil` (coloca a página publicada num documento HTML completo com metadados e imprime o sha256 da página de origem). Depois atualize à mão o registro `FONTE` em `make_provenance.py` (página de origem, o sha256 dela, repositório, DOI): o `make_provenance.py` só grava o hash da cópia e nunca busca a origem. Depois rode `python3 make_provenance.py` e `python3 run_all.py`. O commit registra a versão do dossiê que entrou. Só o dossiê 001 está configurado: outro pede uma entrada na tabela `DOSSIES` de `sync_dossie.py` e um registro em `make_provenance.py`. As páginas, o código e os testes estão selados, então uma atualização pede selo novo e versão nova do portal (regra 3 do `CONTRIBUTING.md`).

## Resultados

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/cards-pt-BR-dark.svg">
  <img src="docs/brand/cards-pt-BR-light.svg" alt="14 arquivos selados numa cadeia SHA-256, 1 dossiê publicado com DOI próprio, 6 testes, 0 dependências de execução" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/chart-pt-BR-dark.svg">
  <img src="docs/brand/chart-pt-BR-light.svg" alt="O que o selo do portal cobre, por tipo de arquivo: ativos 4, páginas 3, arquivos do site 3, código 3, arquivo de teste 1" width="100%">
</picture>

O que o selo cobre, lido de `output/provenance.json`:

| Tipo | Arquivos | Quais |
|---|---|---|
| Ativos | 4 | `assets/emblema.svg`, `assets/emblema-gemini.png`, `assets/emblema-gemini-512.png`, `assets/portal.css` |
| Páginas | 3 | `index.html`, `404.html`, `dossies/001-raio-x-do-brasil/index.html` |
| Arquivos do site | 3 | `CNAME`, `robots.txt`, `sitemap.xml` |
| Código | 3 | `make_provenance.py`, `run_all.py`, `sync_dossie.py` |
| Arquivo de teste | 1 | `tests/test_portal.py` |

O que a página inicial selada declara sobre o dossiê 001 (v1.0.1, 2026-10-28). Isto não é medido aqui:

| Declarado | Valor |
|---|---|
| Números de um infográfico viral conferidos contra fontes primárias | 57 |
| Séries públicas com cadeia de hash, desde 1964 | 103 |
| Testes que fixam o valor de cada número publicado, no repositório do dossiê | 120 |

Cada valor é lido de `index.html` e travado por `tests_readme/test_brand_numbers.py`. São os valores da página na versão v1.0.1 do dossiê (2026-10-28). A versão posterior do repositório do dossiê, a v1.1.0 (2026-11-03, conforme verificado em 2026-12-22), acrescenta uma camada de evidência causal que esta página não traz, e este portal não a acompanha. A cópia substituiu um retrato anterior (2026-10-23) que trazia um erro, corrigido na v1.0.1: a página dizia que o banco central não tem valor oficial de 2026 da dívida externa líquida em nenhuma das definições.

## O que se afirma e o que não se afirma

| Afirmado | Não afirmado | Congelado |
|---|---|---|
| Os 14 arquivos estão cobertos por um `chain_hash` que o `--verify` recompõe | Que o selo cubra o repositório inteiro: README, metadados, arquivos da comunidade, fluxos de CI e `output/` ficam fora dele | Os 14 arquivos selados, até um selo novo e uma versão nova do portal |
| A página do dossiê é a cópia embrulhada de uma página datada, e o hash da fonte está registrado | Que a cópia seja a última versão do dossiê, ou que o `--verify` confira a origem registrada (repositório, DOI, hash da fonte) contra algo: são constantes em `make_provenance.py` | A página do dossiê, até a próxima sincronização |
| A página inicial declara que o projeto é independente e sem vínculo com governo ou órgão público | Que toda página o declare (o teste lê só a página inicial), qualquer autoridade além da fonte citada em cada número, qualquer nota de mérito a governo ou pessoa | O emblema (uma coruja sobre o Cruzeiro do Sul dentro de um anel de elos), desenhado para este projeto |
| A página inicial descreve o método dos dossiês | Que os vereditos sobre os 57 números sejam um teste pré-registrado: as especificações foram fixadas depois de uma passada exploratória, e a página inicial diz isso | A página inicial, até um novo selo |

## Integridade

```bash
python3 make_provenance.py --verify
```

Recalcula o `chain_hash` dos 14 arquivos selados, `h_0 = sha256('')` e `h_i = sha256(h_{i-1} + path_i + sha256(file_i))` na ordem dos caminhos, e confere com `output/provenance.json`. Em caso de sucesso, imprime `provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f`; se um arquivo selado mudou, imprime `DIVERGES: <path>` para cada arquivo cujo hash difere do registro e termina em `PROVENANCE FAILED`.

Para o dossiê, o registro guarda o sha256 da cópia (`dccc1948f4451bb6…`), da página de origem (`output/raio-x.html` do repositório dele, sha256 `28036e908ce427f9…`) e o DOI; um teste compara a cópia com o registro. A cópia pode ser refeita: o `sync_dossie.py` aplicado a `output/raio-x.html` do repositório do dossiê no ramo principal (a página da v1.0.1 e da v1.1.0 com três frases, sobre a ordem das regras e as rodadas de busca, corrigidas em 2026-12-23) dá um arquivo idêntico byte a byte a `dossies/001-raio-x-do-brasil/index.html` (conferido em 2026-12-23).

`output/` é o próprio registro e fica fora do selo. As gravações de terminal em `docs/demo/` imprimem o hash da cadeia, então ficam fora dele também.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/demo/verify-dark.gif">
  <img src="docs/demo/verify-light.gif" alt="Gravação de terminal: a checagem de integridade e a checagem do README" width="100%">
</picture>

## Estrutura

```text
index.html                 página inicial (portal)
dossies/<n>-<slug>/        cópia selada da página de cada dossiê
assets/                    CSS e o emblema (SVG e PNG)
robots.txt sitemap.xml     busca
404.html CNAME             GitHub Pages
make_provenance.py         o selo: grava e verifica o chain_hash
run_all.py                 os testes, depois a conferência do selo
sync_dossie.py             coloca a página publicada de um dossiê num documento HTML
tests/                     os testes do portal
output/                    provenance.json, hash-chain.md
tests_readme/              trava a arte do README e os cinco arquivos README
docs/brand/                a arte do README, desenhada por código em cinco idiomas
docs/demo/                 gravações de terminal das checagens
docs/adr/                  decisões
docs/community/            guia de contribuição e código de conduta em mais quatro idiomas
```

## Como contribuir

Leia o [CONTRIBUTING.md](CONTRIBUTING.md) ([Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md), [עברית](docs/community/CONTRIBUTING.he.md)) e o [código de conduta](CODE_OF_CONDUCT.md). Um problema de segurança vai pelo canal privado do [SECURITY.md](SECURITY.md).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/lab-lockup-dark.png">
  <img src="docs/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory, Codex Hash Ltda., Brasil. ORCID [0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765) · [ulissesflores.com](https://ulissesflores.com) · [Lattes](http://lattes.cnpq.br/6905246706890561)

## Citação

O portal não tem DOI. Cite o dossiê que usar (cada um tem o próprio DOI); cite o portal só para o site em si. Os metadados estão em `CITATION.cff` e `codemeta.json`.

```bibtex
@dataset{flores_raio_x_brasil,
  author = {Flores, Carlos Ulisses},
  title  = {Raio-X do Brasil por governo},
  doi    = {10.5281/zenodo.23604103},
  url    = {https://doi.org/10.5281/zenodo.23604103}
}

@software{flores_brazilian_agency_portal,
  author  = {Flores, Carlos Ulisses},
  title   = {Open Source Brazilian Intelligence Agency: portal},
  year    = {2026},
  version = {0.1.0},
  url     = {https://github.com/ulissesflores/brazilian.agency}
}
```

O DOI do dossiê é o DOI de conceito (todas as versões); para citar uma versão, use o DOI dela, listado no `CITATION.cff` do repositório do dossiê.

## Licença

Código: Apache-2.0. Textos, emblema e dados derivados: CC BY 4.0 (`LICENSES/`, `NOTICE`). A arte do README desenhada por código é CC BY 4.0; a marca do laboratório é reservada (ver `NOTICE`). As páginas de dossiê seguem a licença do repositório de origem.

## Referências-âncora

- Repositório do dossiê 001: <https://github.com/ulissesflores/brazil-governments-factcheck>, e o DOI de conceito do dossiê: <https://doi.org/10.5281/zenodo.23604103>.
- [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md): o selo 1, a cadeia do portal, e o selo 2, as cópias congeladas dos dossiês.
- Decisões: [base de segurança](docs/adr/0001-security-baseline-and-protected-main.md), [arquivos da comunidade](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md), [arte do README e cinco idiomas](docs/adr/0004-readme-art-and-five-language-readme.md).
- OpenSSF Scorecard, as checagens de cadeia de suprimentos citadas na primeira decisão: <https://github.com/ossf/scorecard>.
- schema.org `Dataset`, o tipo do bloco JSON-LD da página inicial: <https://schema.org/Dataset>.
