<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/banner-es-dark.svg">
  <img src="docs/brand/banner-es-light.svg" alt="Open Source Brazilian Intelligence Agency: portal independiente de inteligencia de fuentes abiertas sobre Brasil que sella 14 archivos en una cadena SHA-256 y aloja la copia con hash del dossier 001" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

**El portal de dossiers sobre política y datos públicos de Brasil, hechos solo con fuentes públicas. Guarda un dossier hasta ahora. Proyecto independiente, sin vínculo con ningún gobierno ni órgano público.**

![licencia: Apache-2.0 + CC BY 4.0](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0-blue)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational)
![pruebas](https://img.shields.io/badge/tests-6_passing-brightgreen)
![reproducible](https://img.shields.io/badge/sealed-SHA--256_chain-success)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18563/badge)](https://www.bestpractices.dev/projects/18563)

[brazilian.agency](https://brazilian.agency) · [Dossier 001](https://brazilian.agency/dossies/001-raio-x-do-brasil/) · [Repositorio del dossier](https://github.com/ulissesflores/brazil-governments-factcheck) · [DOI 10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103)

</div>

> [!IMPORTANT]
> **Hallazgo.** El portal guarda un dossier: la copia con hash de su página, fechada el 2026-10-28, con tres frases corregidas el 2026-12-23. Sella 14 archivos en una cadena SHA-256 y no mide nada sobre Brasil. Las cifras del dossier citadas abajo son las que declara la página de inicio del portal; la comprobación se hizo en el repositorio del propio dossier y aquí no se repite.

> [!NOTE]
> Este repositorio contiene solo el portal. Cada dossier se aloja en su propio repositorio, con cadena de hash, preregistro, pruebas y DOI; el portal copia la página publicada y registra el hash de la copia y su origen.

**El dossier.** El dossier 001, *Raio-X do Brasil por governo* (una radiografía de Brasil, gobierno por gobierno), está escrito en portugués. Su repositorio, [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck), reúne sus datos, su regla, sus pruebas y el DOI de concepto `10.5281/zenodo.23604103` (todas las versiones). La metodología está documentada allí en [español](https://github.com/ulissesflores/brazil-governments-factcheck/blob/main/docs/es/METHODOLOGY.md), y también en portugués, inglés, italiano y hebreo. El portal no tiene artículo propio.

## Qué aporta este repositorio

1. **Un portal estático, sin CMS ni base de datos**, servido por GitHub Pages con el dominio `brazilian.agency`: página de inicio, páginas de los dossiers, metadatos para búsqueda y para compartir (canonical, Open Graph, JSON-LD de Organization, WebSite y Dataset), sitemap y robots.
2. **Un sello**: `make_provenance.py` encadena el SHA-256 de 14 archivos en un único `chain_hash` y registra, para el dossier, el hash de la página copiada, el repositorio de origen y el DOI.
3. **Pruebas estructurales seleccionadas** (no una auditoría completa): los enlaces y recursos locales de la página de inicio existen, la página de inicio tiene los metadatos de búsqueda y de compartir y los tipos JSON-LD, la página de inicio declara la independencia del proyecto, las direcciones del sitemap existen y el robots y el CNAME coinciden, y la página del dossier tiene el hash registrado para su copia.

## De un vistazo

| Elemento | Valor |
|---|---|
| Dossiers publicados | 1: *Raio-X do Brasil por governo*, DOI de concepto `10.5281/zenodo.23604103` |
| Página del dossier guardada | instantánea de 2026-10-28 con tres frases corregidas el 2026-12-23, sha256 de la fuente `28036e908ce427f9…` |
| Archivos bajo el sello | 14 |
| Pruebas | 6 en `tests/` (pytest), más las comprobaciones del README en `tests_readme/` |
| Dependencias de ejecución | 0 (solo la biblioteca estándar de Python); pytest solo para ejecutar las pruebas |
| Python | 3.11 y 3.12 (la matriz del CI) |
| Alojamiento | GitHub Pages, dominio propio `brazilian.agency` |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/brazilian.agency && cd brazilian.agency
python3 -m pip install -r requirements.txt   # pytest, necesario solo para las pruebas; requiere red
python3 run_all.py
```

Salida esperada (el tiempo transcurrido varía):

```text
=== 1/2 pytest ===
......                                                                   [100%]
6 passed in 0.04s
=== 2/2 provenance ===
provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f
run_all: OK (codes [0, 0])
```

Sin pytest, la etapa de pruebas no puede arrancar y `run_all.py` termina en `run_all: FAILED (codes [1, 0])`, mientras la comprobación del sello sigue pasando. El arte del README y los cinco archivos README quedan fijados por una comprobación aparte:

```bash
python3 -m unittest discover -s tests_readme
```

## Actualizar un dossier

Ejecute `python3 sync_dossie.py <published-page.html> 001-raio-x-do-brasil` (coloca la página publicada en un documento HTML completo con metadatos e imprime el sha256 de la página de origen). Después actualice a mano el registro `FONTE` en `make_provenance.py` (página de origen, su sha256, repositorio, DOI): `make_provenance.py` solo escribe el hash de la copia y nunca descarga el origen. Luego ejecute `python3 make_provenance.py` y `python3 run_all.py`. El commit registra qué versión del dossier entró. Solo el dossier 001 está configurado: otro pide una entrada en la tabla `DOSSIES` de `sync_dossie.py` y un registro en `make_provenance.py`. Las páginas, el código y las pruebas están sellados, así que una actualización pide un sello nuevo y una versión nueva del portal (regla 3 de `CONTRIBUTING.md`).

## Resultados

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/cards-es-dark.svg">
  <img src="docs/brand/cards-es-light.svg" alt="14 archivos sellados en una cadena SHA-256, 1 dossier publicado con DOI propio, 6 pruebas, 0 dependencias de ejecución" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/chart-es-dark.svg">
  <img src="docs/brand/chart-es-light.svg" alt="Qué cubre el sello del portal, por tipo de archivo: recursos 4, páginas 3, archivos del sitio 3, código 3, archivo de pruebas 1" width="100%">
</picture>

Qué cubre el sello, leído de `output/provenance.json`:

| Tipo | Archivos | Cuáles |
|---|---|---|
| Recursos | 4 | `assets/emblema.svg`, `assets/emblema-gemini.png`, `assets/emblema-gemini-512.png`, `assets/portal.css` |
| Páginas | 3 | `index.html`, `404.html`, `dossies/001-raio-x-do-brasil/index.html` |
| Archivos del sitio | 3 | `CNAME`, `robots.txt`, `sitemap.xml` |
| Código | 3 | `make_provenance.py`, `run_all.py`, `sync_dossie.py` |
| Archivo de pruebas | 1 | `tests/test_portal.py` |

Lo que la página de inicio sellada declara sobre el dossier 001 (v1.0.1, 2026-10-28). Esto no se mide aquí:

| Declarado | Valor |
|---|---|
| Números de un infográfico viral comprobados contra fuentes primarias | 57 |
| Series públicas con cadena de hash, desde 1964 | 103 |
| Pruebas que fijan el valor de cada número publicado, en el repositorio del dossier | 120 |

Cada valor se lee de `index.html` y queda fijado por `tests_readme/test_brand_numbers.py`. Son los valores de la página en la versión v1.0.1 del dossier (2026-10-28). La versión posterior del repositorio del dossier, la v1.1.0 (2026-11-03, según se comprobó el 2026-12-22), añade una capa de evidencia causal que esta página no incluye, y este portal no la sigue. La copia sustituyó una instantánea anterior (2026-10-23) que traía un error, corregido en la v1.0.1: la página decía que el banco central no tiene valor oficial de 2026 de la deuda externa neta según ninguna de sus definiciones.

## Qué se afirma y qué no

| Afirmado | No afirmado | Congelado |
|---|---|---|
| Los 14 archivos están cubiertos por un `chain_hash` que `--verify` recompone | Que el sello cubra todo el repositorio: README, metadatos, archivos de la comunidad, flujos de CI y `output/` quedan fuera | Los 14 archivos sellados, hasta un sello nuevo y una versión nueva del portal |
| La página del dossier es la copia envuelta de una página fechada, y el hash de la fuente está registrado | Que la copia sea la última versión del dossier, o que `--verify` compruebe el origen registrado (repositorio, DOI, hash de la fuente) contra algo: son constantes en `make_provenance.py` | La página del dossier, hasta la próxima sincronización |
| La página de inicio declara que el proyecto es independiente y sin vínculo con ningún gobierno ni órgano público | Que toda página lo declare (la prueba lee solo la página de inicio), cualquier autoridad más allá de la fuente citada en cada número, cualquier nota de mérito a un gobierno o a una persona | El emblema (un búho sobre la Cruz del Sur dentro de un anillo de eslabones), diseñado para este proyecto |
| La página de inicio describe el método de los dossiers | Que los veredictos sobre los 57 números sean una prueba prerregistrada: sus especificaciones se fijaron después de una pasada exploratoria, y la página de inicio lo dice | La página de inicio, hasta un nuevo sello |

## Integridad

```bash
python3 make_provenance.py --verify
```

Recalcula el `chain_hash` de los 14 archivos sellados, `h_0 = sha256('')` y `h_i = sha256(h_{i-1} + path_i + sha256(file_i))` en el orden de las rutas, y lo compara con `output/provenance.json`. Si la verificación tiene éxito, imprime `provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f`; si un archivo sellado cambió, imprime `DIVERGES: <path>` por cada archivo cuyo hash difiere del registro y termina en `PROVENANCE FAILED`.

Para el dossier, el registro guarda el sha256 de la copia (`dccc1948f4451bb6…`), de la página de origen (`output/raio-x.html` de su repositorio, sha256 `28036e908ce427f9…`) y el DOI; una prueba compara la copia con el registro. La copia se puede rehacer: `sync_dossie.py` aplicado a `output/raio-x.html` del repositorio del dossier en su rama principal (la página de la v1.0.1 y la v1.1.0 con tres frases, sobre el orden de las reglas y las rondas de búsqueda, corregidas el 2026-12-23) da un archivo idéntico byte a byte a `dossies/001-raio-x-do-brasil/index.html` (comprobado el 2026-12-23).

`output/` es el propio registro y queda fuera del sello. Las grabaciones de terminal de `docs/demo/` imprimen el hash de la cadena, así que también quedan fuera.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/demo/verify-dark.gif">
  <img src="docs/demo/verify-light.gif" alt="Grabación de terminal: la comprobación de integridad y la comprobación del README" width="100%">
</picture>

## Estructura

```text
index.html                 página de inicio del portal
dossies/<n>-<slug>/        copia sellada de la página de cada dossier
assets/                    CSS y el emblema (SVG y PNG)
robots.txt sitemap.xml     búsqueda
404.html CNAME             GitHub Pages
make_provenance.py         el sello: escribe y verifica el chain_hash
run_all.py                 las pruebas, luego la comprobación del sello
sync_dossie.py             coloca la página publicada de un dossier en un documento HTML
tests/                     las pruebas del portal
output/                    provenance.json, hash-chain.md
tests_readme/              fija el arte del README y los cinco archivos README
docs/brand/                el arte del README, dibujado por código en cinco idiomas
docs/demo/                 grabaciones de terminal de las comprobaciones
docs/adr/                  decisiones
docs/community/            guía de contribución y código de conducta en cuatro idiomas más
```

## Cómo contribuir

Lea [CONTRIBUTING.md](CONTRIBUTING.md) ([Português](docs/community/CONTRIBUTING.pt-BR.md), [Español](docs/community/CONTRIBUTING.es.md), [Italiano](docs/community/CONTRIBUTING.it.md), [עברית](docs/community/CONTRIBUTING.he.md)) y el [código de conducta](CODE_OF_CONDUCT.md). Un problema de seguridad va por el canal privado de [SECURITY.md](SECURITY.md).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/lab-lockup-dark.png">
  <img src="docs/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory, Codex Hash Ltda., Brasil. ORCID [0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765) · [ulissesflores.com](https://ulissesflores.com) · [Lattes](http://lattes.cnpq.br/6905246706890561)

## Cita

El portal no tiene DOI. Cite el dossier que use (cada uno tiene su propio DOI); cite el portal solo para el sitio en sí. Los metadatos están en `CITATION.cff` y `codemeta.json`.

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

El DOI del dossier es el DOI de concepto (todas las versiones); para citar una versión, use su DOI de versión, listado en el `CITATION.cff` del repositorio del dossier.

## Licencia

Código: Apache-2.0. Textos, emblema y datos derivados: CC BY 4.0 (`LICENSES/`, `NOTICE`). El arte del README dibujado por código es CC BY 4.0; la marca del laboratorio está reservada (véase `NOTICE`). Las páginas de dossier siguen la licencia del repositorio de origen.

## Referencias ancla

- Repositorio del dossier 001: <https://github.com/ulissesflores/brazil-governments-factcheck>, y su DOI de concepto: <https://doi.org/10.5281/zenodo.23604103>.
- [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md): el sello 1, la cadena del portal, y el sello 2, las copias congeladas de los dossiers.
- Decisiones: [base de seguridad](docs/adr/0001-security-baseline-and-protected-main.md), [archivos de la comunidad](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md), [arte del README y cinco idiomas](docs/adr/0004-readme-art-and-five-language-readme.md).
- OpenSSF Scorecard, las comprobaciones de cadena de suministro citadas en la primera decisión: <https://github.com/ossf/scorecard>.
- schema.org `Dataset`, el tipo del bloque JSON-LD de la página de inicio: <https://schema.org/Dataset>.
