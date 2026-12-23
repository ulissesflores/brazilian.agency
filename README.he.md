<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/banner-he-dark.svg">
  <img src="docs/brand/banner-he-light.svg" alt="Open Source Brazilian Intelligence Agency: פורטל עצמאי למודיעין ממקורות פתוחים על ברזיל, שחותם 14 קבצים בשרשרת SHA-256 אחת ומארח עותק של תיק 001 עם גיבוב רשום" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

**פורטל של תיקים על הפוליטיקה ועל הנתונים הציבוריים של ברזיל, שהוכנו על סמך מקורות ציבוריים בלבד. עד כה הוא מחזיק תיק אחד. פרויקט עצמאי, ללא כל קשר לממשלה או לגוף ציבורי.**

![רישיון: Apache-2.0 + CC BY 4.0](https://img.shields.io/badge/license-Apache--2.0%20%2B%20CC%20BY%204.0-blue)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-informational)
![בדיקות](https://img.shields.io/badge/tests-6_passing-brightgreen)
![ניתן לשחזור](https://img.shields.io/badge/sealed-SHA--256_chain-success)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18563/badge)](https://www.bestpractices.dev/projects/18563)

[brazilian.agency](https://brazilian.agency) · [תיק 001](https://brazilian.agency/dossies/001-raio-x-do-brasil/) · [מאגר התיק](https://github.com/ulissesflores/brazil-governments-factcheck) · [DOI 10.5281/zenodo.23604103](https://doi.org/10.5281/zenodo.23604103)

</div>

> [!IMPORTANT]
> **ממצא.** הפורטל מחזיק תיק אחד: עותק של הדף שלו עם גיבוב רשום, מ-2026-10-28, עם שלושה משפטים שתוקנו ב-2026-12-23. הוא חותם 14 קבצים בשרשרת SHA-256 אחת ואינו מודד דבר על ברזיל. נתוני התיק המצוינים להלן הם מה שדף הבית של הפורטל מצהיר עליו; הבדיקה נעשתה במאגר של התיק עצמו ואינה מורצת מחדש כאן.

> [!NOTE]
> המאגר הזה מכיל רק את הפורטל. כל תיק חי במאגר משלו, עם שרשרת גיבובים, רישום מוקדם (pre-registration), בדיקות ו-DOI; הפורטל מעתיק את הדף שפורסם ורושם את הגיבוב של העותק ואת מקורו.

<div dir="rtl">

**התיק.** תיק 001, *Raio-X do Brasil por governo* (צילום רנטגן של ברזיל, ממשלה אחרי ממשלה), כתוב בפורטוגזית. המאגר שלו, [brazil-governments-factcheck](https://github.com/ulissesflores/brazil-governments-factcheck), כולל את הנתונים, הכלל, הבדיקות וה-DOI המושגי `10.5281/zenodo.23604103` (כל הגרסאות). המתודולוגיה מתועדת שם [בעברית](https://github.com/ulissesflores/brazil-governments-factcheck/blob/main/docs/he/METHODOLOGY.md), וגם בפורטוגזית, באנגלית, בספרדית ובאיטלקית. לפורטל אין מאמר משלו.

## מהי תרומתו של המאגר?

1. **פורטל סטטי, ללא CMS וללא מסד נתונים**, המוגש על ידי GitHub Pages תחת הדומיין `brazilian.agency`: דף בית, דפי התיקים, מטא-נתונים לחיפוש ולשיתוף (canonical, ‏Open Graph, ‏JSON-LD של Organization, ‏WebSite ו-Dataset), מפת אתר (sitemap) ו-robots.
2. **חותם**: `make_provenance.py` משרשר את ה-SHA-256 של 14 קבצים ל-`chain_hash` אחד ורושם, עבור התיק, את הגיבוב של הדף שהועתק, את מאגר המקור ואת ה-DOI.
3. **בדיקות מבניות נבחרות** (לא ביקורת מלאה): הקישורים והנכסים המקומיים של דף הבית קיימים, בדף הבית יש מטא-נתונים לחיפוש ולשיתוף וסוגי JSON-LD, דף הבית מצהיר על עצמאות הפרויקט, כתובות ה-sitemap קיימות וה-robots וה-CNAME תואמים, ובדף התיק יש את הגיבוב שנרשם עבור העותק שלו.

## במבט אחד

| פריט | ערך |
|---|---|
| תיקים שפורסמו | 1: *Raio-X do Brasil por governo*, ‏DOI לכל הגרסאות (Concept DOI) `10.5281/zenodo.23604103` |
| העותק השמור של דף התיק | תמונת מצב של 2026-10-28 עם שלושה משפטים שתוקנו ב-2026-12-23, ‏sha256 של המקור `28036e908ce427f9…` |
| קבצים תחת החותם | 14 |
| בדיקות | 6 ב-`tests/` (pytest), וכן בדיקות ה-README ב-`tests_readme/` |
| תלויות בזמן ריצה | 0 (הספרייה הסטנדרטית של Python בלבד); pytest רק להרצת הבדיקות |
| Python | 3.11 ו-3.12 (מטריצת ה-CI) |
| אחסון | GitHub Pages, דומיין מותאם אישית `brazilian.agency` |

## התחלה מהירה

</div>

```bash
git clone https://github.com/ulissesflores/brazilian.agency && cd brazilian.agency
python3 -m pip install -r requirements.txt   # pytest, needed only for the tests; needs network
python3 run_all.py
```

<div dir="rtl">

הפלט הצפוי (זמן הריצה משתנה):

</div>

```text
=== 1/2 pytest ===
......                                                                   [100%]
6 passed in 0.04s
=== 2/2 provenance ===
provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f
run_all: OK (codes [0, 0])
```

<div dir="rtl">

ללא pytest שלב הבדיקות לא יכול להתחיל, ו-`run_all.py` מסתיים ב-`run_all: FAILED (codes [1, 0])`, בעוד שבדיקת החותם עדיין מסתיימת בהצלחה. הגרפיקה של ה-README וחמשת קבצי ה-README מוגנים מפני שינוי בבדיקה נפרדת:

</div>

```bash
python3 -m unittest discover -s tests_readme
```

<div dir="rtl">

## עדכון תיק

הריצו `python3 sync_dossie.py <published-page.html> 001-raio-x-do-brasil` (עוטף את הדף שפורסם במסמך HTML שלם עם מטא-נתונים ומדפיס את ה-sha256 של דף המקור). אחר כך עדכנו ידנית את הרשומה `FONTE` ב-`make_provenance.py` (דף המקור, ה-sha256 שלו, המאגר וה-DOI): `make_provenance.py` רק כותב את הגיבוב של העותק ואינו מושך את דף המקור. אחר כך הריצו `python3 make_provenance.py` ואת `python3 run_all.py`. ה-commit רושם איזו גרסה של התיק נכנסה. רק תיק 001 מוגדר: תיק אחר דורש שורה בטבלה `DOSSIES` ב-`sync_dossie.py` ורשומה ב-`make_provenance.py`. הדפים, הקוד והבדיקות חתומים, ולכן עדכון דורש חותם חדש וגרסה חדשה של הפורטל (כלל 3 ב-`CONTRIBUTING.md`).

## תוצאות

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/cards-he-dark.svg">
  <img src="docs/brand/cards-he-light.svg" alt="14 קבצים חתומים בשרשרת SHA-256 אחת, 1 תיק שפורסם עם DOI משלו, 6 בדיקות, 0 תלויות בזמן ריצה" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/chart-he-dark.svg">
  <img src="docs/brand/chart-he-light.svg" alt="מה החותם של הפורטל מכסה, לפי סוג קובץ: נכסים 4, דפים 3, קבצי אתר 3, קוד 3, קובץ בדיקות 1" width="100%">
</picture>

<div dir="rtl">

מה החותם מכסה, כפי שנקרא מ-`output/provenance.json`:

| סוג | קבצים | הקבצים |
|---|---|---|
| נכסים | 4 | `assets/emblema.svg`, ‏`assets/emblema-gemini.png`, ‏`assets/emblema-gemini-512.png`, ‏`assets/portal.css` |
| דפים | 3 | `index.html`, ‏`404.html`, ‏`dossies/001-raio-x-do-brasil/index.html` |
| קבצי אתר | 3 | `CNAME`, ‏`robots.txt`, ‏`sitemap.xml` |
| קוד | 3 | `make_provenance.py`, ‏`run_all.py`, ‏`sync_dossie.py` |
| קובץ בדיקות | 1 | `tests/test_portal.py` |

מה שדף הבית החתום מצהיר על תיק 001 (v1.0.1, ‏2026-10-28). אלה אינם נמדדים כאן:

| הוצהר | ערך |
|---|---|
| מספרים של אינפוגרפיקה ויראלית שנבדקו מול מקורות ראשוניים | 57 |
| סדרות ציבוריות עם שרשרת גיבובים, מאז 1964 | 103 |
| בדיקות המוודאות שכל מספר שפורסם נשאר ללא שינוי, במאגר של התיק | 120 |

כל ערך נקרא מ-`index.html` והבדיקה `tests_readme/test_brand_numbers.py` מוודאת שהוא לא השתנה. אלה ערכי הדף בגרסה v1.0.1 של התיק (2026-10-28). הגרסה המאוחרת יותר של מאגר התיק, v1.1.0 (2026-11-03, כפי שנבדק ב-2026-12-22), מוסיפה שכבת ראיות סיבתיות שהדף הזה אינו נושא, והפורטל הזה אינו עוקב אחריה. העותק החליף תמונת מצב קודמת (2026-10-23) שהכילה שגיאה, שתוקנה ב-v1.0.1: הדף קבע שאין לבנק המרכזי נתון רשמי לשנת 2026 על החוב החיצוני נטו, לפי אף אחת מהגדרותיו.

## מה נטען ומה לא

| נטען | לא נטען | מוקפא |
|---|---|---|
| 14 הקבצים מכוסים על ידי `chain_hash` אחד ש-`--verify` מחשב מחדש | שהחותם מכסה את המאגר כולו: ה-README, המטא-נתונים, קבצי הקהילה, תהליכי ה-CI ו-`output/` נמצאים מחוצה לו | 14 הקבצים החתומים, עד חותם חדש וגרסה חדשה של הפורטל |
| דף התיק הוא העותק העטוף של דף מתוארך אחד, וגיבוב המקור שלו רשום | שהעותק הוא הגרסה האחרונה של התיק, או ש-`--verify` בודק את המקור הרשום (מאגר, DOI, גיבוב המקור) מול משהו: אלה קבועים ב-`make_provenance.py` | דף התיק, עד הסנכרון הבא |
| דף הבית מצהיר שהפרויקט עצמאי וללא קשר לממשלה או לגוף ציבורי | שכל דף מצהיר כך (הבדיקה קוראת רק את דף הבית), סמכות כלשהי מעבר למקור שצוין לכל מספר, כל ציון הערכה לממשלה או לאדם | הסמל (ינשוף מעל הצלב הדרומי בתוך טבעת של חוליות), שעוצב עבור הפרויקט הזה |
| דף הבית מתאר את שיטת התיקים | שהקביעות על 57 המספרים הן מבחן שנרשם מראש: המפרטים שלהם נקבעו אחרי מעבר חקרני, ודף הבית אומר זאת | דף הבית, עד חותם חדש |

## שלמות

</div>

```bash
python3 make_provenance.py --verify
```

<div dir="rtl">

הפקודה מחשבת מחדש את ה-`chain_hash` של 14 הקבצים החתומים, ‏`h_0 = sha256('')` ו-`h_i = sha256(h_{i-1} + path_i + sha256(file_i))` לפי סדר הנתיבים, ומשווה אותו אל `output/provenance.json`. אם הבדיקה מצליחה, הפקודה מדפיסה `provenance verified: chain_hash 6acb2c97a8dab4d14562371920f3f495c2e74d8cd214b094ab020065a51b010f`; אם קובץ חתום השתנה, היא מדפיסה `DIVERGES: <path>` לכל קובץ שהגיבוב שלו שונה מהרישום ומסתיימת ב-`PROVENANCE FAILED`.

עבור התיק הרישום שומר את ה-sha256 של העותק (`dccc1948f4451bb6…`), של דף המקור (`output/raio-x.html` במאגר שלו, ‏sha256 ‏`28036e908ce427f9…`) ואת ה-DOI; בדיקה משווה את העותק אל הרישום. אפשר לבנות את העותק מחדש: הרצת `sync_dossie.py` על `output/raio-x.html` של מאגר התיק בענף הראשי (הדף של v1.0.1 ושל v1.1.0 עם שלושה משפטים, על סדר הכללים ועל סבבי החיפוש, שתוקנו ב-2026-12-23) מפיקה קובץ זהה בייט לבייט ל-`dossies/001-raio-x-do-brasil/index.html` (נבדק ב-2026-12-23).

`output/` הוא הרישום עצמו ונמצא מחוץ לחותם. בהקלטות המסוף ב-`docs/demo/` מוצג גיבוב השרשרת, ולכן גם הן מחוץ לחותם.

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/demo/verify-dark.gif">
  <img src="docs/demo/verify-light.gif" alt="הקלטת מסוף: בדיקת השלמות ובדיקת ה-README" width="100%">
</picture>

<div dir="rtl">

## מבנה

</div>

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

<div dir="rtl">

## איך לתרום

קראו את [CONTRIBUTING.md](CONTRIBUTING.md) ([Português](docs/community/CONTRIBUTING.pt-BR.md), ‏[Español](docs/community/CONTRIBUTING.es.md), ‏[Italiano](docs/community/CONTRIBUTING.it.md), ‏[עברית](docs/community/CONTRIBUTING.he.md)) ואת [קוד ההתנהגות](CODE_OF_CONDUCT.md). על בעיות אבטחה יש לדווח בערוץ הפרטי המפורט ב-[SECURITY.md](SECURITY.md).

## מחבר

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/lab-lockup-dark.png">
  <img src="docs/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

<div dir="rtl">

**Carlos Ulisses Flores**, ‏Codex Hash Research Laboratory, ‏Codex Hash Ltda., ברזיל. ORCID ‏[0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765) · [ulissesflores.com](https://ulissesflores.com) · [Lattes](http://lattes.cnpq.br/6905246706890561)

## איך לצטט

לפורטל אין DOI. צטטו את התיק שבו השתמשתם (לכל תיק DOI משלו); צטטו את הפורטל רק עבור האתר עצמו. המטא-נתונים נמצאים ב-`CITATION.cff` וב-`codemeta.json`.

</div>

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

<div dir="rtl">

ה-DOI של התיק הוא ה-DOI המושגי (כל הגרסאות); כדי לצטט גרסה אחת, השתמשו ב-DOI של אותה גרסה, המופיע ב-`CITATION.cff` של מאגר התיק.

## רישיון

קוד: Apache-2.0. טקסטים, הסמל ונתונים נגזרים: CC BY 4.0 (‏`LICENSES/`, ‏`NOTICE`). הגרפיקה של ה-README שנוצרה בקוד מופצת ברישיון CC BY 4.0; סימן המעבדה שמור (ראו `NOTICE`). דפי התיקים כפופים לרישיון המאגר שממנו הם מגיעים.

## מקורות יסוד

- מאגר תיק 001: <https://github.com/ulissesflores/brazil-governments-factcheck>, וה-DOI המושגי שלו: <https://doi.org/10.5281/zenodo.23604103>.
- [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md): חותם 1, שרשרת הפורטל, וחותם 2, עותקי התיקים הקפואים.
- החלטות: [תשתית אבטחה בסיסית](docs/adr/0001-security-baseline-and-protected-main.md), ‏[קבצי קהילה](docs/adr/0002-community-health-files-and-a-private-conduct-channel.md), ‏[הגרפיקה של ה-README וחמש שפות](docs/adr/0004-readme-art-and-five-language-readme.md).
- OpenSSF Scorecard, בדיקות שרשרת האספקה שהוזכרו בהחלטה הראשונה: <https://github.com/ossf/scorecard>.
- schema.org ‏`Dataset`, הסוג של בלוק ה-JSON-LD בדף הבית: <https://schema.org/Dataset>.

</div>
