# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the published numbers, and only those.

Purpose
-------
Locks four things: (1) ``docs/brand/facts.json`` and every SVG are what
``docs/brand/make_brand.py`` produces today from the portal's own files; (2) the headline numbers
equal the values those files hold (the sealed files, the tests, the requirements, the home page),
and the README tables are parsed cell by cell against them; (3) each of the five README files
prints those numbers formatted for its language, and its expected-output block is what
``run_all.py`` prints; (4) the five files are structurally equal (same numbers, link targets,
sections, tables and pictures). Structural parity does not check meaning: a negation or a scope
clause that drifts in a translation is caught only by a human or a model reading the five texts.
It also checks that every file added for the README sits outside the sealed set, so
``make_provenance.py --verify`` is unchanged.

Inputs
------
``output/provenance.json``, ``tests/test_portal.py``, ``pyproject.toml``, ``index.html``,
``.github/workflows/ci.yml``, the five README files and ``docs/brand/``.

Outputs
-------
Standard unittest result.

How to run
----------
``python3 -m unittest discover -s tests_readme`` from the repository root (standard library only;
the dark laboratory mark is compared only when Pillow is installed).

Status
------
Presentation checks of facts already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/brazilian.agency
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "docs" / "brand"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}

sys.dont_write_bytecode = True


def _load(name: str, path: Path):
    """Import a script by path without leaving bytecode in the tree."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mb = _load("make_brand", BRAND / "make_brand.py")
mp = _load("make_provenance", ROOT / "make_provenance.py")

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
TARGET = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')
COMMUNITY = re.compile(r"docs/community/(CONTRIBUTING|CODE_OF_CONDUCT)\.[\w-]+\.md")
METHODOLOGY = re.compile(r"/docs/(?:en|pt-BR|es|it|he)/METHODOLOGY\.md")
# One row of the "what the seal covers" table: a file that only that kind has, and the kind.
KIND_ROWS = {
    "assets": "portal.css",
    "pages": "404.html",
    "site": "robots.txt",
    "code": "sync_dossie.py",
    "tests": "test_portal.py",
}


def _plain(name: str) -> str:
    """Return a README without the directional marks used for Hebrew and number formatting."""
    return (ROOT / name).read_text(encoding="utf-8").replace("\u200e", "").replace("\u200f", "")


def _tables(text: str) -> list[list[list[str]]]:
    """Return every Markdown table as a list of data rows, each a list of cell texts."""
    tables, current = [], []
    for line in text.split("\n") + [""]:
        if line.startswith("|"):
            current.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif current:
            tables.append(current[2:])
            current = []
    return tables


def _norm(text: str) -> str:
    """Make output comparable: no elapsed times and no runs of blanks."""
    return re.sub(r"\s+", " ", re.sub(r"in [\d.]+s", "in <t>", text)).strip()


def _normalize(tok: str) -> str:
    """Return one form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _profile(text: str) -> tuple[Counter, Counter, Counter]:
    """Return the numbers, link targets and structure of a README, comparable across languages."""
    text = text.replace("\u200e", "").replace("\u200f", "")
    plain = TARGET.sub(" ", text)
    plain = re.sub(r"https?://\S+", " ", plain)
    plain = re.sub(r"`[^`]*`", " ", plain)
    nums = Counter(_normalize(t) for t in NUM.findall(plain))
    targets = Counter(
        METHODOLOGY.sub("/docs/<lang>/METHODOLOGY.md", COMMUNITY.sub(r"docs/community/\1", a or b))
        for a, b in TARGET.findall(text)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"docs/brand/(banner|cards|chart)-", a or b)
    )
    lines = text.split("\n")
    structure = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in lines),
            "table rows": sum(ln.startswith("|") for ln in lines),
            "pictures": text.count("<picture>"),
            "code blocks": text.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in lines),
        }
    )
    return nums, targets, structure


class TestArtFacts(unittest.TestCase):
    """The pictures are generated from the portal's own files, never typed."""

    def test_facts_json_is_what_the_generator_measures_today(self) -> None:
        """``facts.json`` equals a fresh measurement."""
        saved = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(saved, json.loads(json.dumps(mb.measure())))

    def test_headline_numbers_match_the_published_ones(self) -> None:
        """The numbers of the cards and of the chart, and the values they come from."""
        f = mb.measure()
        self.assertEqual(f["sealed_files"], 14)
        self.assertEqual(f["kinds"], {"assets": 4, "pages": 3, "site": 3, "code": 3, "tests": 1})
        self.assertEqual((f["dossiers"], f["tests"], f["runtime_dependencies"]), (1, 6, 0))
        self.assertEqual(
            f["declared_by_dossier_page"],
            {"numbers_checked": 57, "series": 103, "tests": 120},
        )
        self.assertEqual(f["dossier_doi"], "10.5281/zenodo.23604103")
        self.assertEqual(
            f["dossier_source_sha256"],
            "28036e908ce427f902818d05c5975e2df0d35fe8ef34e31a9d8bd12545bf5566",
        )

    def test_the_counts_agree_with_the_tools_and_the_tree(self) -> None:
        """Tests as pytest collects them, dossiers as folders, imports of the three scripts."""
        f = mb.measure()
        dossiers = [d for d in (ROOT / "dossies").iterdir() if d.is_dir()]
        self.assertEqual(len(dossiers), f["dossiers"])
        self.assertEqual(f["third_party_imports"], [])
        if importlib.util.find_spec("pytest") is None:
            self.skipTest("pytest is not installed")
        done = subprocess.run(
            [sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"],
            cwd=ROOT,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            capture_output=True,
            text=True,
        )
        # ``pyproject.toml`` already passes ``-q``, so the listing is "<file>: <count>" per file
        collected = sum(int(n) for n in re.findall(r"^\S+\.py: (\d+)$", done.stdout, re.M))
        self.assertEqual(collected, f["tests"], done.stdout[-400:])

    def test_the_requirements_still_say_there_is_no_runtime_dependency(self) -> None:
        """Only the test runner is required, and the CI runs both the tests and this file."""
        self.assertEqual(
            (ROOT / "requirements.txt").read_text(encoding="utf-8").split(), ["pytest>=8"]
        )
        ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("python -m unittest discover -s tests_readme", ci)
        self.assertIn('python-version: ["3.11", "3.12"]', ci)
        self.assertIn("permissions:\n  contents: read", ci)

    def test_every_picture_exists_in_five_languages_and_two_themes(self) -> None:
        """Banner, cards and chart exist for every language and theme, each with a title."""
        for lang in LANGS:
            for theme in ("light", "dark"):
                for kind in ("banner", "cards", "chart"):
                    path = BRAND / f"{kind}-{lang}-{theme}.svg"
                    self.assertTrue(path.is_file(), path.name)
                    self.assertIn("<title>", path.read_text(encoding="utf-8"))

    def test_pictures_are_what_the_generator_would_write(self) -> None:
        """Every SVG equals a fresh drawing, byte for byte."""
        f = mb.measure()
        for lang in LANGS:
            for theme in ("light", "dark"):
                for kind, draw in (("banner", mb.banner), ("cards", mb.cards), ("chart", mb.chart)):
                    self.assertEqual(
                        (BRAND / f"{kind}-{lang}-{theme}.svg").read_text(encoding="utf-8"),
                        draw(mb.SPEC, lang, theme, f),
                        f"{kind} {lang} {theme}",
                    )

    def test_card_captions_fit_and_the_tag_fits_in_two_lines(self) -> None:
        """A longer text would be cut silently or collide with the line below."""
        f = mb.measure()
        for lang, text in mb.SPEC["text"].items():
            variables = mb.SPEC["vars"](f, lang)
            rtl = mb.MARKS[lang]["rtl"]
            for caption in text["cards"]:
                self.assertLessEqual(
                    len(mb.wrap(caption.format(**variables), 26 if rtl else 30)), 4, caption
                )
            tag = text["tag"].format(**variables)
            self.assertLessEqual(len(mb.wrap(tag, 66 if rtl else 78)), 2, tag)

    def test_dark_laboratory_mark_is_the_light_one_in_the_dark_ink(self) -> None:
        """The dark lockup keeps the alpha channel of the original and uses the dark-theme ink."""
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow is not installed")
        light = Image.open(BRAND / "lab-lockup-light.png").convert("RGBA")
        dark = Image.open(BRAND / "lab-lockup-dark.png").convert("RGBA")
        self.assertEqual(light.size, dark.size)
        ink = tuple(int(mb.THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
        self.assertEqual(light.getchannel("A").tobytes(), dark.getchannel("A").tobytes())
        raw = dark.tobytes()
        seen = {tuple(raw[i : i + 3]) for i in range(0, len(raw), 4) if raw[i + 3] > 0}
        self.assertEqual(seen, {ink})


class TestReadmes(unittest.TestCase):
    """The five README files print the same published numbers."""

    def test_headlines_in_each_language(self) -> None:
        """Tests, chain hash, dossier hashes, dates, versions and the commit named in the text."""
        f = mb.measure()
        declared = f["declared_by_dossier_page"]
        for lang, name in LANGS.items():
            text = _plain(name)
            expected = [
                f"{f['tests']} passed",
                f"tests-{f['tests']}_passing",
                f["chain_hash"],
                f["dossier_doi"],
                f["dossier_source_sha256"][:16],
                f["dossier_copy_sha256"][:16],
                *(mb.fmt(declared[k], lang) for k in ("numbers_checked", "series", "tests")),
                "codes [0, 0]",
                "codes [1, 0]",
                "28036e908ce427f9",
                "v1.0.1",
                "v1.1.0",
                "2026-10-23",
                "2026-10-28",
                "2026-11-03",
                "2026-12-22",
                "2026-12-23",
                "001-raio-x-do-brasil",
            ]
            for token in expected:
                self.assertTrue(token.replace("\u200e", "") in text, f"{name} lacks {token}")

    def test_the_tables_are_read_cell_by_cell_in_each_language(self) -> None:
        """At a glance, the seal table and the declared table equal the measured values."""
        f = mb.measure()
        declared = list(f["declared_by_dossier_page"].values())
        paths = {
            p["path"] for p in json.loads((ROOT / "output/provenance.json").read_text())["files"]
        }
        for name in LANGS.values():
            tables = {(len(rows), len(rows[0])): rows for rows in _tables(_plain(name))}
            glance, seal, decl = tables[7, 2], tables[5, 3], tables[3, 2]
            self.assertTrue(glance[0][1].startswith("1:"), name)
            self.assertTrue(f["dossier_source_sha256"][:16] in glance[1][1], name)
            self.assertTrue("2026-10-28" in glance[1][1], name)
            self.assertEqual(glance[2][1], str(f["sealed_files"]), name)
            self.assertTrue(glance[3][1].startswith(f"{f['tests']} "), name)
            self.assertTrue(glance[4][1].startswith(f"{f['runtime_dependencies']} "), name)
            self.assertEqual([int(r[1]) for r in decl], declared, name)
            named = []
            for kind, row in zip(KIND_ROWS, seal, strict=True):
                files = re.findall(r"`([^`]+)`", row[2])
                self.assertEqual(row[1], str(f["kinds"][kind]), f"{name}: {kind}")
                self.assertEqual({p for p in paths if mb._kind(p) == kind}, set(files), name)
                named += files
            self.assertEqual(sorted(named), sorted(paths), name)

    def test_the_expected_output_block_is_what_run_all_prints(self) -> None:
        """Run ``run_all.py`` and compare its output with the block in each README."""
        if importlib.util.find_spec("pytest") is None:
            self.skipTest("pytest is not installed")
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        done = subprocess.run(
            [sys.executable, "run_all.py"], cwd=ROOT, env=env, capture_output=True, text=True
        )
        self.assertEqual(done.returncode, 0, done.stdout[-400:])
        for name in LANGS.values():
            blocks = [
                b for b in re.findall(r"```text\n(.*?)```", _plain(name), re.S) if "run_all:" in b
            ]
            self.assertEqual(len(blocks), 1, name)
            self.assertEqual(_norm(blocks[0]), _norm(done.stdout), name)

    def test_the_failure_line_without_pytest_is_what_run_all_would_print(self) -> None:
        """The text that describes a run without pytest matches the code that prints it."""
        script = (ROOT / "run_all.py").read_text(encoding="utf-8")
        self.assertIn("run_all: {'OK' if ok else 'FAILED'} (codes {codigos})", script)
        self.assertIn('[sys.executable, "-m", "pytest"]', script)
        self.assertIn('[sys.executable, "make_provenance.py", "--verify"]', script)

    def test_each_readme_uses_the_pictures_of_its_own_language(self) -> None:
        """Banner, cards and chart are embedded in both themes, in the language of the file."""
        for lang, name in LANGS.items():
            text = (ROOT / name).read_text(encoding="utf-8")
            for kind in ("banner", "cards", "chart"):
                for theme in ("light", "dark"):
                    self.assertIn(f"docs/brand/{kind}-{lang}-{theme}.svg", text, f"{name} {kind}")
                for other in LANGS:
                    if other != lang:
                        self.assertNotIn(f"{kind}-{other}-", text, f"{name} uses {kind}-{other}")

    def test_language_selector_and_bold_current(self) -> None:
        """Every README shows the selector, with its own language in bold and without a link."""
        for lang, name in LANGS.items():
            head = (ROOT / name).read_text(encoding="utf-8").split("</div>")[0]
            for other, target in LANGS.items():
                if other == lang:
                    self.assertNotIn(f"]({target})", head, name)
                else:
                    self.assertIn(f"]({target})", head, name)

    def test_parity_with_english(self) -> None:
        """Same numbers, link targets and structure in the five files."""
        n_en, t_en, s_en = _profile((ROOT / LANGS["en"]).read_text(encoding="utf-8"))
        for lang, name in LANGS.items():
            if lang == "en":
                continue
            n, t, s = _profile((ROOT / name).read_text(encoding="utf-8"))
            self.assertEqual(dict(n_en - n), {}, f"{name}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{name}: numbers added")
            self.assertEqual(dict(t_en - t), {}, f"{name}: link targets missing")
            self.assertEqual(dict(t - t_en), {}, f"{name}: link targets added")
            self.assertEqual(dict(s_en), dict(s), f"{name}: structure differs")

    def test_every_local_file_named_exists(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for name in LANGS.values():
            text = (ROOT / name).read_text(encoding="utf-8")
            for a, b in TARGET.findall(text):
                target = (a or b).split("#")[0]
                if not target or re.match(r"[a-z]+:", target):
                    continue
                self.assertTrue((ROOT / target).exists(), f"{name} names missing {target}")

    def test_no_personal_path_in_a_readme(self) -> None:
        """A README never prints a home directory."""
        for name in LANGS.values():
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertNotIn("/Users/", text, name)
            self.assertNotIn("/home/", text, name)


class TestSealUntouched(unittest.TestCase):
    """Everything added for the README sits outside the sealed set of ``make_provenance.py``."""

    def test_the_sealed_set_is_the_recorded_one(self) -> None:
        """The files the sealer would hash today are exactly those in ``provenance.json``."""
        recorded = {
            f["path"] for f in json.loads((ROOT / "output/provenance.json").read_text())["files"]
        }
        self.assertEqual({p.as_posix() for p in mp.arquivos()}, recorded)
        self.assertEqual(mp.PASTAS, ("assets", "dossies", "tests"))

    def test_new_files_are_outside_the_sealed_set(self) -> None:
        """Every file added for the README exists and is not one the sealer hashes."""
        sealed = {p.as_posix() for p in mp.arquivos()}
        added = [
            *LANGS.values(),
            "NOTICE",
            "tests_readme/test_brand_numbers.py",
            "docs/brand/make_brand.py",
            "docs/brand/facts.json",
            "docs/brand/lab-lockup-light.png",
            "docs/brand/lab-lockup-dark.png",
            "docs/adr/0004-readme-art-and-five-language-readme.md",
            *(
                f"docs/brand/{k}-{lg}-{th}.svg"
                for k in ("banner", "cards", "chart")
                for lg in LANGS
                for th in ("light", "dark")
            ),
            *(
                p.relative_to(ROOT).as_posix()
                for p in sorted((ROOT / "docs" / "demo").glob("*"))
                if p.is_file()
            ),
        ]
        for rel in added:
            self.assertTrue((ROOT / rel).exists(), rel)
            self.assertNotIn(rel, sealed, f"{rel} would be sealed")


if __name__ == "__main__":
    unittest.main()
