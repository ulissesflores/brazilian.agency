<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/banner-en-dark.svg">
  <img src="docs/brand/banner-en-light.svg" alt="Open Source Brazilian Intelligence Agency: independent portal of open-source intelligence on Brazil that seals 14 files in one SHA-256 chain and hosts a hashed copy of dossier 001" width="100%">
</picture>

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**The portal of dossiers on Brazilian politics and public data, built from public sources only. It holds one dossier so far. An independent project, with no link to any government or public body.**

![license: Apache-2.0 + CC BY 4.0](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0-blue)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational)
![tests](https://img.shields.io/badge/tests-6_passing-brightgreen)
![reproducible](https://img.shields.io/badge/sealed-SHA--256_chain-success)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18563/badge)](https://www.bestpractices.dev/projects/18563)

[brazilian.agency](https://brazilian.agency) · [Dossier 001](https://brazilian.agency/dossies/001-raio-x-do-brasil/) · [Dossier repository](https://github.com/ulissesflores/brazil-governments-factcheck) · [DOI 10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103)

</div>

> [!IMPORTANT]
> **Finding.** The portal holds one dossier: a hashed copy of its page, dated 2026-10-28, with three sentences corrected on 2026-12-23. It seals 14 files in one SHA-256 chain and measures nothing about Brazil. The figures of the dossier quoted below are what the portal's home page declares; the checking was done in the dossier's own repository and is not re-run here.

> [!NOTE]
> This repository holds only the portal. Each dossier lives in its own repository, with its hash chain, pre-registration, tests and DOI; the portal copies the published page and records the hash of the copy and its origin.

**The dossier.** Dossier 001, *Raio-X do Brasil por governo* (an X-ray of Brazil, government by government), is written in Portuguese. Its repository, [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck), carries its data, rule, tests and the concept DOI `10.5281/zenodo.23604103` (all versions). The methodology is documented in [English](https://github.com/ulissesflores/brazil-governments-factcheck/blob/main/docs/en/METHODOLOGY.md) there, and also in Portuguese, Spanish, Italian and Hebrew. The portal has no article of its own.

## What this contributes

1. **A static portal, with no CMS and no database**, served by GitHub Pages under the domain `brazilian.agency`: a home page, the dossier pages, search and sharing metadata (canonical, Open Graph, JSON-LD for Organization, WebSite and Dataset), a sitemap and robots.
2. **A seal**: `make_provenance.py` chains the SHA-256 of 14 files into one `chain_hash` and records, for the dossier, the hash of the copied page, the source repository and the DOI.
3. **Selected structural tests** (not a full audit): the local links and assets of the home page exist, the home page has the search and sharing metadata and the JSON-LD types, the home page states the project's independence, the sitemap locations exist and robots and CNAME match, and the dossier page has the hash recorded for its copy.

## At a glance

| Item | Value |
|---|---|
| Dossiers published | 1: *Raio-X do Brasil por governo*, concept DOI `10.5281/zenodo.23604103` |
| Dossier page held | snapshot of 2026-10-28 with three sentences corrected on 2026-12-23, source sha256 `28036e908ce427f9…` |
| Files under the seal | 14 |
| Tests | 6 in `tests/` (pytest), plus the README checks in `tests_readme/` |
| Runtime dependencies | 0 (standard-library Python); pytest only to run the tests |
| Python | 3.11 and 3.12 (the CI matrix) |
| Hosting | GitHub Pages, custom domain `brazilian.agency` |

## Quick start

```bash
git clone https://github.com/ulissesflores/brazilian.agency && cd brazilian.agency
python3 -m pip install -r requirements.txt   # pytest, needed only for the tests; needs network
python3 run_all.py
```

Expected output (the elapsed time varies):

```text
=== 1/2 pytest ===
......                                                                   [100%]
6 passed in 0.04s
=== 2/2 provenance ===
provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f
run_all: OK (codes [0, 0])
```

Without pytest the test step cannot start and `run_all.py` ends in `run_all: FAILED (codes [1, 0])`, while the seal check still passes. The README art and the five README files are locked by a separate check:

```bash
python3 -m unittest discover -s tests_readme
```

## Update a dossier

Run `python3 sync_dossie.py <published-page.html> 001-raio-x-do-brasil` (it wraps the published page in a complete HTML document with metadata and prints the sha256 of the source page). Then update the `FONTE` record in `make_provenance.py` by hand (source page, its sha256, repository, DOI): `make_provenance.py` only writes the hash of the copy and never fetches the source. Then run `python3 make_provenance.py` and `python3 run_all.py`. The commit records which version of the dossier went in. Only dossier 001 is wired in: another one needs an entry in the `DOSSIES` table of `sync_dossie.py` and a record in `make_provenance.py`. The pages, the code and the tests are sealed, so an update needs a new seal and a new version of the portal (rule 3 of `CONTRIBUTING.md`).

## Results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/cards-en-dark.svg">
  <img src="docs/brand/cards-en-light.svg" alt="14 files sealed in one SHA-256 chain, 1 dossier published with its own DOI, 6 tests, 0 runtime dependencies" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/chart-en-dark.svg">
  <img src="docs/brand/chart-en-light.svg" alt="What the portal seal covers, by kind of file: assets 4, pages 3, site files 3, code 3, test file 1" width="100%">
</picture>

What the seal covers, read from `output/provenance.json`:

| Kind | Files | Which |
|---|---|---|
| Assets | 4 | `assets/emblema.svg`, `assets/emblema-gemini.png`, `assets/emblema-gemini-512.png`, `assets/portal.css` |
| Pages | 3 | `index.html`, `404.html`, `dossies/001-raio-x-do-brasil/index.html` |
| Site files | 3 | `CNAME`, `robots.txt`, `sitemap.xml` |
| Code | 3 | `make_provenance.py`, `run_all.py`, `sync_dossie.py` |
| Test file | 1 | `tests/test_portal.py` |

What the sealed home page declares about dossier 001 (v1.0.1, 2026-10-28). These are not measured here:

| Declared | Value |
|---|---|
| Numbers of a viral infographic checked against primary sources | 57 |
| Public series with a hash chain, since 1964 | 103 |
| Tests that pin each published number, in the dossier's repository | 120 |

Each value is read from `index.html` and locked by `tests_readme/test_brand_numbers.py`. They are the values of the page as of dossier v1.0.1 (2026-10-28). The dossier repository's later version, v1.1.0 (2026-11-03, as checked on 2026-12-22), adds a causal-evidence layer that this page does not carry, and this portal does not follow it. The copy replaced an earlier snapshot (2026-10-23) that carried an error, corrected in v1.0.1: the page said that the central bank has no official 2026 value of net external debt under any of its definitions.

## What is and is not claimed

| Claimed | Not claimed | Frozen |
|---|---|---|
| The 14 files are covered by one `chain_hash` that `--verify` recomputes | That the seal covers the whole repository: README, metadata, community files, CI workflows and `output/` are outside it | The 14 sealed files, until a new seal and a new version of the portal |
| The dossier page is the wrapped copy of one dated page, and its source hash is recorded | That the copy is the latest version of the dossier, or that `--verify` checks the recorded origin (repository, DOI, source hash) against anything: they are constants in `make_provenance.py` | The dossier page, until the next sync |
| The home page states that the project is independent and has no link to any government or public body | That every page states it (the test reads the home page only), any authority beyond the source cited for each number, any merit rating of a government or a person | The emblem (an owl over the Southern Cross inside a ring of links), designed for this project |
| The home page describes the method of the dossiers | That the verdicts on the 57 numbers are a pre-registered test: their specifications were fixed after an exploratory pass, and the home page says so | The home page, until a new seal |

## Integrity

```bash
python3 make_provenance.py --verify
```

It recomputes the `chain_hash` over the 14 sealed files, `h_0 = sha256('')` and `h_i = sha256(h_{i-1} + path_i + sha256(file_i))` in path order, and compares it with `output/provenance.json`. Success prints `provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f`; if a sealed file changed, it prints `DIVERGES: <path>` for each file whose hash differs from the record and ends in `PROVENANCE FAILED`.

For the dossier the record keeps the sha256 of the copy (`dccc1948f4451bb6…`), the source page (`output/raio-x.html` of its repository, sha256 `28036e908ce427f9…`) and the DOI; a test compares the copy with the record. The copy can be rebuilt: `sync_dossie.py` applied to `output/raio-x.html` of the dossier repository on its main branch (the page of v1.0.1 and v1.1.0 with three sentences, on the order of the rules and the search rounds, corrected on 2026-12-23) gives a file byte-identical to `dossies/001-raio-x-do-brasil/index.html` (checked 2026-12-23).

`output/` is the record itself and sits outside the seal. The terminal recordings in `docs/demo/` print the chain hash, so they sit outside it too.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/demo/verify-dark.gif">
  <img src="docs/demo/verify-light.gif" alt="Terminal recording: the integrity check and the README check" width="100%">
</picture>

## Layout

```text
index.html                 home page of the portal
dossies/<n>-<slug>/        sealed copy of each dossier page
assets/                    CSS and the emblem (SVG and PNG)
robots.txt sitemap.xml     search
404.html CNAME             GitHub Pages
make_provenance.py         the seal: writes and verifies the chain_hash
run_all.py                 the tests, then the seal check
sync_dossie.py             wraps a published dossier page
tests/                     the portal's tests
output/                    provenance.json, hash-chain.md
tests_readme/              locks the README art and the five README files
docs/brand/                the README art, drawn by code in five languages
docs/demo/                 terminal recordings of the checks
docs/adr/                  decisions
docs/community/            contribution guide and code of conduct in four more languages
```

## How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md) ([Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md), [עברית](docs/community/CONTRIBUTING.he.md)) and the [code of conduct](CODE_OF_CONDUCT.md). A security problem goes through the private channel in [SECURITY.md](SECURITY.md).

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/lab-lockup-dark.png">
  <img src="docs/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory, Codex Hash Ltda., Brazil. ORCID [0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765) · [ulissesflores.com](https://ulissesflores.com) · [Lattes](http://lattes.cnpq.br/6905246706890561)

## Citation

The portal has no DOI. Cite the dossier you use (each has its own DOI); cite the portal only for the site itself. The metadata is in `CITATION.cff` and `codemeta.json`.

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

The dossier DOI is the concept DOI (all versions); to cite one release, use its version DOI, listed in the dossier repository's `CITATION.cff`.

## License

Code: Apache-2.0. Texts, the emblem and derived data: CC BY 4.0 (`LICENSES/`, `NOTICE`). The README art drawn by code is CC BY 4.0; the laboratory mark is reserved (see `NOTICE`). Dossier pages follow the licence of the repository they come from.

## Anchor references

- Dossier 001 repository: <https://github.com/ulissesflores/brazil-governments-factcheck>, and its concept DOI: <https://doi.org/10.5281/zenodo.23604103>.
- [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md): Seal 1, the portal's chain, and Seal 2, the frozen dossier copies.
- Decisions: [security baseline](docs/adr/0001-security-baseline-and-protected-main.md), [community files](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md), [README art and five languages](docs/adr/0004-readme-art-and-five-language-readme.md).
- OpenSSF Scorecard, the supply-chain checks named in the first decision: <https://github.com/ossf/scorecard>.
- schema.org `Dataset`, the type of the JSON-LD block of the home page: <https://schema.org/Dataset>.
