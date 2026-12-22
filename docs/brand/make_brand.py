# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from the portal's own files (``output/provenance.json``,
``tests/test_portal.py``, ``pyproject.toml``, ``index.html``); no number is typed by hand. Claim map ("no picture
without a claim"): the banner and card 1, the portal seals one set of files in a single SHA-256
chain; card 2, the portal publishes one dossier and keeps a hashed copy of its page; card 3, the
tests that close the portal's contract; card 4, the portal needs no runtime dependency; the chart,
what kind of file the seal covers (one test file holds the five tests). The portal measures nothing about Brazil: the numbers about the
country belong to the dossier and appear in the README only as what its sealed page declares.

Inputs
------
``output/provenance.json``, ``tests/test_portal.py``, ``pyproject.toml`` and ``index.html``.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 docs/brand/make_brand.py`` from the repository root (standard library only; Pillow, if installed, also derives the dark laboratory mark).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/brazilian.agency
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import ast  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
import tomllib  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
KINDS = ("assets", "pages", "site", "code", "tests")


def _kind(path: str) -> str:
    """Group a sealed path: assets, pages, site files, code or tests."""
    if path.startswith("assets/"):
        return "assets"
    if path.startswith("tests/"):
        return "tests"
    if path in ("index.html", "404.html") or path.startswith("dossies/"):
        return "pages"
    if path.endswith(".py"):
        return "code"
    return "site"


def measure() -> dict:
    """Read every number the pictures show from the portal's own files.

    Returns
    -------
    dict
        Sealed files and their kinds (``output/provenance.json``), test functions of
        ``tests/test_portal.py`` (counted from the syntax tree), runtime dependencies
        (``pyproject.toml``), the dossier's DOI and source hash (``output/provenance.json``) and
        the four numbers that the sealed home page declares about dossier 001 (``index.html``).
        Also written to ``facts.json`` and locked by ``tests_readme/test_brand_numbers.py``.
    """
    prov = json.loads((ROOT / "output" / "provenance.json").read_text(encoding="utf-8"))
    paths = [f["path"] for f in prov["files"]]
    kinds = {k: sum(_kind(p) == k for p in paths) for k in KINDS}
    tree = ast.parse((ROOT / "tests" / "test_portal.py").read_text(encoding="utf-8"))
    tests = sum(isinstance(n, ast.FunctionDef) and n.name.startswith("test_") for n in tree.body)
    deps = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    declared = {
        key: int(re.search(pattern, home).group(1))
        for key, pattern in (
            ("numbers_checked", r"imprime (\d+) números"),
            ("series", r"(\d+) séries com cadeia de hash"),
            ("tests", r"(\d+) testes que pinam"),
            ("amendments", r"(\d+) emendas datadas"),
        )
    }
    dossier = prov["dossie_001"]
    dossier_dir = next(p for p in paths if p.startswith("dossies/")).split("/")[1]
    scripts = ("make_provenance.py", "run_all.py", "sync_dossie.py")
    imported = {
        (n.module if isinstance(n, ast.ImportFrom) else a.name).split(".")[0]
        for s in scripts
        for n in ast.walk(ast.parse((ROOT / s).read_text(encoding="utf-8")))
        if isinstance(n, ast.Import | ast.ImportFrom)
        for a in (n.names if isinstance(n, ast.Import) else [n])
    }
    return {
        "sealed_files": len(paths),
        "kinds": kinds,
        "dossiers": sum(k.startswith("dossie_") for k in prov),
        "tests": tests,
        "runtime_dependencies": len(deps["dependencies"]),
        "third_party_imports": sorted(imported - set(sys.stdlib_module_names)),
        "dossier_id": dossier_dir.split("-")[0],
        "chain_hash": prov["chain_hash"],
        "dossier_doi": dossier["doi"],
        "dossier_copy_sha256": dossier["sha256"],
        "dossier_source_sha256": dossier["sha256_fonte"],
        "declared_by_dossier_page": declared,
    }


def _vars(f: dict, lang: str) -> dict:
    return {"nfiles": f["sealed_files"], "dossier": f["dossier_id"]}


def mark_ring(x: int, y: int, c: dict) -> str:
    """Mark for a chain of hashes: twelve links in a ring, the first one in the accent colour."""
    cx, cy, r = x + 75, y + 75, 46
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["line"]}" stroke-width="3"/>',
    ]
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{fill}" stroke="{c["panel"]}" stroke-width="3"/>'
        )
    g.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{c["ink"]}" opacity="0.85"/>')
    return "".join(g)


MARK_FUNCS["ring"] = mark_ring


def _row(en, pt, es, it, he):
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "brazilian.agency",
    "mark": "ring",
    "vars": _vars,
    "text": {
        "en": dict(
            title="Open Source Brazilian Intelligence Agency",
            tag="Independent portal of open-source intelligence on Brazil: it seals {nfiles} files in one SHA-256 chain and hosts a hashed copy of dossier {dossier}.",
            chips="independent  ·  no link to any government body  ·  no runtime dependencies  ·  sealed SHA-256 chain",
            cards=[
                "files sealed in one SHA-256 chain: pages, site files, assets, code and one test file",
                "dossier published, with its own DOI; the portal holds a hashed copy of its page",
                "tests on the home page, the sitemap and the sealed copy of the dossier page",
                "runtime dependencies; pytest is needed only to run the tests",
            ],
            chart_title="What the portal seal covers, by kind of file (files)",
            note="Read from output/provenance.json. README, metadata, CI and community files are outside the seal.",
        ),
        "pt-BR": dict(
            title="Open Source Brazilian Intelligence Agency",
            tag="Portal independente de inteligência de fontes abertas sobre o Brasil: sela {nfiles} arquivos numa cadeia SHA-256 e abriga a cópia com hash do dossiê {dossier}.",
            chips="independente  ·  sem vínculo com governo  ·  sem dependências de execução  ·  cadeia SHA-256 selada",
            cards=[
                "arquivos numa cadeia SHA-256: páginas, arquivos do site, ativos, código e um arquivo de teste",
                "dossiê publicado, com DOI próprio; o portal guarda a cópia com hash da página dele",
                "testes sobre a página inicial, o sitemap e a cópia selada da página do dossiê",
                "dependências de execução; o pytest só é preciso para rodar os testes",
            ],
            chart_title="O que o selo do portal cobre, por tipo de arquivo (arquivos)",
            note="Lido de output/provenance.json. README, metadados, CI e arquivos da comunidade ficam fora do selo.",
        ),
        "es": dict(
            title="Open Source Brazilian Intelligence Agency",
            tag="Portal independiente de inteligencia de fuentes abiertas sobre Brasil: sella {nfiles} archivos en una cadena SHA-256 y aloja la copia con hash del dossier {dossier}.",
            chips="independiente  ·  sin vínculo con ningún gobierno  ·  sin dependencias de ejecución  ·  cadena SHA-256 sellada",
            cards=[
                "archivos en una cadena SHA-256: páginas, sitio, recursos, código y un archivo de pruebas",
                "dossier publicado, con DOI propio; el portal guarda la copia con hash de su página",
                "pruebas sobre la página de inicio, el sitemap y la copia sellada del dossier",
                "dependencias de ejecución; pytest solo hace falta para correr las pruebas",
            ],
            chart_title="Qué cubre el sello del portal, por tipo de archivo (archivos)",
            note="Leído de output/provenance.json. README, metadatos, CI y archivos de la comunidad quedan fuera del sello.",
        ),
        "it": dict(
            title="Open Source Brazilian Intelligence Agency",
            tag="Portale indipendente di intelligence su fonti aperte sul Brasile: sigilla {nfiles} file in una catena SHA-256 e ospita la copia con hash del dossier {dossier}.",
            chips="indipendente  ·  nessun legame con governi  ·  nessuna dipendenza a runtime  ·  catena SHA-256 sigillata",
            cards=[
                "file in una catena SHA-256: pagine, file del sito, risorse, codice e un file di test",
                "dossier pubblicato, con DOI proprio; il portale ne conserva la copia con hash",
                "test su pagina iniziale, sitemap e copia sigillata della pagina del dossier",
                "dipendenze a runtime; pytest serve solo per eseguire i test",
            ],
            chart_title="Che cosa copre il sigillo del portale, per tipo di file (file)",
            note="Letto da output/provenance.json. README, metadati, CI e file della comunità sono fuori dal sigillo.",
        ),
        "he": dict(
            title="Open Source Brazilian Intelligence Agency",
            tag="פורטל עצמאי למודיעין ממקורות פתוחים על ברזיל: חותם {nfiles} קבצים בשרשרת ‏SHA-256‏ אחת ומארח עותק עם גיבוב רשום של תיק {dossier}.",
            chips="עצמאי  ·  ללא קשר לממשלה  ·  ללא תלויות בזמן ריצה  ·  שרשרת ‏SHA-256‏ חתומה",
            cards=[
                "קבצים חתומים בשרשרת ‏SHA-256‏ אחת: דפים, קבצי אתר, נכסים, קוד וקובץ בדיקות אחד",
                "תיק שפורסם, עם ‏DOI‏ משלו; הפורטל מחזיק עותק של הדף שלו עם גיבוב רשום",
                "בדיקות על דף הבית, מפת האתר והעותק החתום של דף התיק",
                "תלויות בזמן ריצה; ‏pytest‏ נדרש רק להרצת הבדיקות",
            ],
            chart_title="מה החותם של הפורטל מכסה, לפי סוג קובץ (קבצים)",
            note="נקרא מ-‏output/provenance.json‏. ה-README, המטא-נתונים, ה-CI וקבצי הקהילה מחוץ לחותם.",
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["sealed_files"], lang, 0), "tone": "acc"},
        {"value": lambda f, lang: fmt(f["dossiers"], lang, 0), "tone": "ink"},
        {"value": lambda f, lang: fmt(f["tests"], lang, 0), "tone": "ink"},
        {"value": lambda f, lang: fmt(f["runtime_dependencies"], lang, 0), "tone": "neg"},
    ],
    "chart": {
        "decimals": 0,
        "rows": [
            {
                "label": _row(
                    "Assets (emblem, CSS)",
                    "Ativos (emblema, CSS)",
                    "Recursos (emblema, CSS)",
                    "Risorse (emblema, CSS)",
                    "נכסים (סמל, CSS)",
                ),
                "value": lambda f: f["kinds"]["assets"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Pages (home, 404, dossier)",
                    "Páginas (início, 404, dossiê)",
                    "Páginas (inicio, 404, dossier)",
                    "Pagine (home, 404, dossier)",
                    "דפים (בית, 404, תיק)",
                ),
                "value": lambda f: f["kinds"]["pages"],
                "tone": "acc",
            },
            {
                "label": _row(
                    "Site files (CNAME, robots, sitemap)",
                    "Arquivos do site (CNAME, robots, sitemap)",
                    "Archivos del sitio (CNAME, robots, sitemap)",
                    "File del sito (CNAME, robots, sitemap)",
                    "קבצי אתר (CNAME, robots, sitemap)",
                ),
                "value": lambda f: f["kinds"]["site"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Code (seal, run_all, sync)",
                    "Código (selo, run_all, sync)",
                    "Código (sello, run_all, sync)",
                    "Codice (sigillo, run_all, sync)",
                    "קוד (חותם, הרצה, סנכרון)",
                ),
                "value": lambda f: f["kinds"]["code"],
                "tone": "flat",
            },
            {
                "label": _row(
                    "Test file",
                    "Arquivo de teste",
                    "Archivo de pruebas",
                    "File di test",
                    "קובץ בדיקות",
                ),
                "value": lambda f: f["kinds"]["tests"],
                "tone": "flat",
            },
        ],
    },
}
for _lang, _t in SPEC["text"].items():
    SPEC["chart"].setdefault("note", {})[_lang] = _t["note"]


def lab_mark_dark() -> None:
    """Derive ``lab-lockup-dark.png`` from the laboratory's original light file (needs Pillow)."""
    from PIL import Image

    light = Image.open(OUT / "lab-lockup-light.png").convert("RGBA")
    ink = tuple(int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (*ink, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main() -> None:
    """Write ``facts.json``, every SVG and the dark laboratory mark next to this file."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    try:
        lab_mark_dark()
    except ImportError:
        print("Pillow is not installed: lab-lockup-dark.png was not regenerated")
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
