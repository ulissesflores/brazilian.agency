<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/banner-it-dark.svg">
  <img src="docs/brand/banner-it-light.svg" alt="Open Source Brazilian Intelligence Agency: portale indipendente di intelligence su fonti aperte sul Brasile che sigilla 14 file in una catena SHA-256 e ospita la copia con hash del dossier 001" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

**Il portale dei dossier sulla politica e sui dati pubblici del Brasile, costruiti solo con fonti pubbliche. Finora conserva un dossier. Progetto indipendente, senza alcun legame con governi o enti pubblici.**

![licenza: Apache-2.0 + CC BY 4.0](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0-blue)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational)
![test](https://img.shields.io/badge/tests-6_passing-brightgreen)
![riproducibile](https://img.shields.io/badge/sealed-SHA--256_chain-success)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18563/badge)](https://www.bestpractices.dev/projects/18563)

[brazilian.agency](https://brazilian.agency) · [Dossier 001](https://brazilian.agency/dossies/001-raio-x-do-brasil/) · [Repository del dossier](https://github.com/ulissesflores/brazil-governments-factcheck) · [DOI 10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103)

</div>

> [!IMPORTANT]
> **Risultato.** Il portale conserva un dossier: la copia con hash della sua pagina, datata 2026-10-28, con tre frasi corrette il 2026-12-23. Sigilla 14 file in una catena SHA-256 e non misura nulla sul Brasile. Le cifre del dossier citate sotto sono quelle che dichiara la pagina iniziale del portale; la verifica è stata fatta nel repository del dossier stesso e qui non viene rifatta.

> [!NOTE]
> Questo repository contiene solo il portale. Ogni dossier è ospitato nel proprio repository, con catena di hash, preregistrazione, test e DOI; il portale copia la pagina pubblicata e registra l'hash della copia e la sua origine.

**Il dossier.** Il dossier 001, *Raio-X do Brasil por governo* (una radiografia del Brasile, governo per governo), è scritto in portoghese. Il suo repository, [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck), raccoglie i dati, la regola, i test e il DOI di concetto `10.5281/zenodo.23604103` (tutte le versioni). La metodologia è documentata lì in [italiano](https://github.com/ulissesflores/brazil-governments-factcheck/blob/main/docs/it/METHODOLOGY.md), e anche in portoghese, inglese, spagnolo ed ebraico. Il portale non ha un articolo proprio.

## Che cosa apporta questo repository

1. **Un portale statico, senza CMS e senza database**, servito da GitHub Pages con il dominio `brazilian.agency`: pagina iniziale, pagine dei dossier, metadati per la ricerca e la condivisione (canonical, Open Graph, JSON-LD di Organization, WebSite e Dataset), sitemap e robots.
2. **Un sigillo**: `make_provenance.py` concatena lo SHA-256 di 14 file in un unico `chain_hash` e registra, per il dossier, l'hash della pagina copiata, il repository di origine e il DOI.
3. **Test strutturali selezionati** (non un audit completo): i link e le risorse locali della pagina iniziale esistono, la pagina iniziale ha i metadati di ricerca e condivisione e i tipi JSON-LD, la pagina iniziale dichiara l'indipendenza del progetto, gli indirizzi della sitemap esistono e robots e CNAME corrispondono, e la pagina del dossier ha l'hash registrato per la sua copia.

## In breve

| Voce | Valore |
|---|---|
| Dossier pubblicati | 1: *Raio-X do Brasil por governo*, DOI di concetto `10.5281/zenodo.23604103` |
| Pagina del dossier conservata | istantanea del 2026-10-28 con tre frasi corrette il 2026-12-23, sha256 della fonte `28036e908ce427f9…` |
| File sotto il sigillo | 14 |
| Test | 6 in `tests/` (pytest), più i controlli del README in `tests_readme/` |
| Dipendenze a runtime | 0 (solo la libreria standard di Python); pytest solo per eseguire i test |
| Python | 3.11 e 3.12 (la matrice della CI) |
| Hosting | GitHub Pages, dominio proprio `brazilian.agency` |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/brazilian.agency && cd brazilian.agency
python3 -m pip install -r requirements.txt   # pytest, necessario solo per i test; richiede la rete
python3 run_all.py
```

Output atteso (il tempo trascorso varia):

```text
=== 1/2 pytest ===
......                                                                   [100%]
6 passed in 0.04s
=== 2/2 provenance ===
provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f
run_all: OK (codes [0, 0])
```

Senza pytest il passo dei test non può partire e `run_all.py` termina con `run_all: FAILED (codes [1, 0])`, mentre il controllo del sigillo continua a passare. L'arte del README e i cinque file README sono bloccati da un controllo a parte:

```bash
python3 -m unittest discover -s tests_readme
```

## Aggiornare un dossier

Esegui `python3 sync_dossie.py <published-page.html> 001-raio-x-do-brasil` (inserisce la pagina pubblicata in un documento HTML completo con metadati e stampa lo sha256 della pagina di origine). Poi aggiorna a mano il record `FONTE` in `make_provenance.py` (pagina di origine, il suo sha256, repository, DOI): `make_provenance.py` scrive solo l'hash della copia e non scarica mai l'origine. Poi esegui `python3 make_provenance.py` e `python3 run_all.py`. Il commit registra quale versione del dossier è entrata. Solo il dossier 001 è configurato: un altro richiede una voce nella tabella `DOSSIES` di `sync_dossie.py` e un record in `make_provenance.py`. Le pagine, il codice e i test sono sigillati, quindi un aggiornamento richiede un nuovo sigillo e una nuova versione del portale (regola 3 di `CONTRIBUTING.md`).

## Risultati

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/cards-it-dark.svg">
  <img src="docs/brand/cards-it-light.svg" alt="14 file sigillati in una catena SHA-256, 1 dossier pubblicato con DOI proprio, 6 test, 0 dipendenze a runtime" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/chart-it-dark.svg">
  <img src="docs/brand/chart-it-light.svg" alt="Che cosa copre il sigillo del portale, per tipo di file: risorse 4, pagine 3, file del sito 3, codice 3, file di test 1" width="100%">
</picture>

Che cosa copre il sigillo, letto da `output/provenance.json`:

| Tipo | File | Quali |
|---|---|---|
| Risorse | 4 | `assets/emblema.svg`, `assets/emblema-gemini.png`, `assets/emblema-gemini-512.png`, `assets/portal.css` |
| Pagine | 3 | `index.html`, `404.html`, `dossies/001-raio-x-do-brasil/index.html` |
| File del sito | 3 | `CNAME`, `robots.txt`, `sitemap.xml` |
| Codice | 3 | `make_provenance.py`, `run_all.py`, `sync_dossie.py` |
| File di test | 1 | `tests/test_portal.py` |

Che cosa dichiara la pagina iniziale sigillata sul dossier 001 (v1.0.1, 2026-10-28). Questi valori non sono misurati qui:

| Dichiarato | Valore |
|---|---|
| Numeri di un'infografica virale verificati contro fonti primarie | 57 |
| Serie pubbliche con catena di hash, dal 1964 | 103 |
| Test che fissano ogni numero pubblicato, nel repository del dossier | 120 |

Ogni valore è letto da `index.html` e bloccato da `tests_readme/test_brand_numbers.py`. Sono i valori della pagina nella versione v1.0.1 del dossier (2026-10-28). La versione successiva del repository del dossier, la v1.1.0 (2026-11-03, come verificato il 2026-12-22), aggiunge uno strato di evidenza causale che questa pagina non contiene, e questo portale non la segue. La copia ha sostituito un'istantanea precedente (2026-10-23) che conteneva un errore, corretto nella v1.0.1: la pagina diceva che la banca centrale non ha un valore ufficiale 2026 del debito estero netto secondo nessuna delle sue definizioni.

## Che cosa si afferma e che cosa no

| Affermato | Non affermato | Congelato |
|---|---|---|
| I 14 file sono coperti da un `chain_hash` che `--verify` ricalcola | Che il sigillo copra l'intero repository: README, metadati, file della comunità, workflow di CI e `output/` ne sono fuori | I 14 file sigillati, fino a un nuovo sigillo e a una nuova versione del portale |
| La pagina del dossier è la copia avvolta di una pagina datata, e l'hash della fonte è registrato | Che la copia sia l'ultima versione del dossier, o che `--verify` controlli l'origine registrata (repository, DOI, hash della fonte) rispetto a qualcosa: sono costanti in `make_provenance.py` | La pagina del dossier, fino alla prossima sincronizzazione |
| La pagina iniziale dichiara che il progetto è indipendente e senza legami con governi o enti pubblici | Che ogni pagina lo dichiari (il test legge solo la pagina iniziale), qualsiasi autorità oltre la fonte citata per ogni numero, qualsiasi giudizio di merito su un governo o su una persona | L'emblema (un gufo sulla Croce del Sud dentro un anello di maglie), disegnato per questo progetto |
| La pagina iniziale descrive il metodo dei dossier | Che i verdetti sui 57 numeri siano un test preregistrato: le specifiche sono state fissate dopo un passaggio esplorativo, e la pagina iniziale lo dice | La pagina iniziale, fino a un nuovo sigillo |

## Integrità

```bash
python3 make_provenance.py --verify
```

Ricalcola il `chain_hash` dei 14 file sigillati, `h_0 = sha256('')` e `h_i = sha256(h_{i-1} + path_i + sha256(file_i))` nell'ordine dei percorsi, e lo confronta con `output/provenance.json`. In caso di successo stampa `provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f`; se un file sigillato è cambiato, stampa `DIVERGES: <path>` per ogni file il cui hash differisce dal registro e termina con `PROVENANCE FAILED`.

Per il dossier il registro conserva lo sha256 della copia (`dccc1948f4451bb6…`), della pagina di origine (`output/raio-x.html` del suo repository, sha256 `28036e908ce427f9…`) e il DOI; un test confronta la copia con il registro. La copia si può rifare: `sync_dossie.py` applicato a `output/raio-x.html` del repository del dossier nel ramo principale (la pagina della v1.0.1 e della v1.1.0 con tre frasi, sull'ordine delle regole e le tornate di ricerca, corrette il 2026-12-23) dà un file identico byte per byte a `dossies/001-raio-x-do-brasil/index.html` (verificato il 2026-12-23).

`output/` è il registro stesso e resta fuori dal sigillo. Le registrazioni del terminale in `docs/demo/` stampano l'hash della catena, quindi restano fuori anch'esse.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/demo/verify-dark.gif">
  <img src="docs/demo/verify-light.gif" alt="Registrazione del terminale: il controllo di integrità e il controllo del README" width="100%">
</picture>

## Struttura

```text
index.html                 pagina iniziale del portale
dossies/<n>-<slug>/        copia sigillata della pagina di ogni dossier
assets/                    CSS e l'emblema (SVG e PNG)
robots.txt sitemap.xml     ricerca
404.html CNAME             GitHub Pages
make_provenance.py         il sigillo: scrive e verifica il chain_hash
run_all.py                 i test, poi il controllo del sigillo
sync_dossie.py             inserisce la pagina pubblicata di un dossier in un documento HTML
tests/                     i test del portale
output/                    provenance.json, hash-chain.md
tests_readme/              blocca l'arte del README e i cinque file README
docs/brand/                l'arte del README, disegnata dal codice in cinque lingue
docs/demo/                 registrazioni del terminale dei controlli
docs/adr/                  decisioni
docs/community/            guida al contributo e codice di condotta in altre quattro lingue
```

## Come contribuire

Leggi [CONTRIBUTING.md](CONTRIBUTING.md) ([Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md), [עברית](docs/community/CONTRIBUTING.he.md)) e il [codice di condotta](CODE_OF_CONDUCT.md). Un problema di sicurezza passa dal canale privato di [SECURITY.md](SECURITY.md).

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/lab-lockup-dark.png">
  <img src="docs/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory, Codex Hash Ltda., Brasile. ORCID [0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765) · [ulissesflores.com](https://ulissesflores.com) · [Lattes](http://lattes.cnpq.br/6905246706890561)

## Citazione

Il portale non ha un DOI. Cita il dossier che usi (ognuno ha il proprio DOI); cita il portale solo per il sito in sé. I metadati sono in `CITATION.cff` e `codemeta.json`.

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

Il DOI del dossier è il DOI di concetto (tutte le versioni); per citare una versione usa il suo DOI di versione, elencato nel `CITATION.cff` del repository del dossier.

## Licenza

Codice: Apache-2.0. Testi, emblema e dati derivati: CC BY 4.0 (`LICENSES/`, `NOTICE`). L'arte del README disegnata dal codice è CC BY 4.0; il marchio del laboratorio è riservato (vedi `NOTICE`). Le pagine dei dossier seguono la licenza del repository da cui provengono.

## Riferimenti di ancoraggio

- Repository del dossier 001: <https://github.com/ulissesflores/brazil-governments-factcheck>, e il suo DOI di concetto: <https://doi.org/10.5281/zenodo.23604103>.
- [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md): il sigillo 1, la catena del portale, e il sigillo 2, le copie congelate dei dossier.
- Decisioni: [base di sicurezza](docs/adr/0001-security-baseline-and-protected-main.md), [file della comunità](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md), [arte del README e cinque lingue](docs/adr/0004-readme-art-and-five-language-readme.md).
- OpenSSF Scorecard, i controlli sulla catena di fornitura citati nella prima decisione: <https://github.com/ossf/scorecard>.
- schema.org `Dataset`, il tipo del blocco JSON-LD della pagina iniziale: <https://schema.org/Dataset>.
