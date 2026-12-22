<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# איך לתרום

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

תודה על ההתעניינות. זהו מאגר מחקר שהמספרים שפורסמו בו חתומים בחותם, ולכן כמה כללים שונים מאלה של פרויקט רגיל.

## הכנה

```bash
pip install -r requirements.txt   # Python 3.11 or 3.12
pip install ruff interrogate   # only for the lint step of the gate
```

## שער האיכות

כל שינוי חייב לעבור בהצלחה את כל הבדיקות הבאות (אלו הבדיקות שמערכת ה־CI מריצה):

```bash
python3 run_all.py && \
python make_provenance.py --verify && \
ruff format --check . && ruff check . && \
interrogate -f 100 make_provenance.py run_all.py sync_dossie.py
```

## כללים

1. **כל מספר שפורסם מאומת באמצעות בדיקה.** אם מספר משתנה, שנו את הבדיקה והסבירו את הסיבה ב-pull request. פונקציונליות חדשה (סקריפט, בדיקת אימות, טבלה) מגיעה עם בדיקה ב-`tests/`, שנוספה באותו pull request; ה-CI מריץ את הסוויטה בכל pull request.
2. **לעולם אל תערכו קובץ קפוא.** קפואים: `index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `CNAME`, `sync_dossie.py`, `make_provenance.py`, `run_all.py`, `assets/`, `dossies/`, `tests/`, `output/`. יש לפרסם כל תיקון בהודעת תיקון מתוארכת (erratum) או בגרסה חדשה, בלי לשנות את המקור.
3. **בדקו את החותם לפני השינוי ואחריו** באמצעות `python make_provenance.py --verify`. קבצים תחת החותם: 14, רשומים ב-`output/provenance.json`. תחת החותם: `index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `CNAME`, `sync_dossie.py`, `make_provenance.py`, `run_all.py`, `assets/`, `dossies/`, `tests/`. קפואים לפי כלל זה בלבד, ולכן שינוי בהם לא יגרום לכישלון הבדיקה: `output/` (קבצים חתומים: 0 מתוך 2); התיקייה `.github/` וקובצי הקהילה נמצאים מחוץ לו; אם קובץ חתום חייב להשתנות, ציינו זאת ב-pull request, כי הדבר מחייב חותם חדש וגרסה חדשה.
4. **אין מידע פרטי.** אין נתיבים אישיים, אסימונים (tokens) או כתובות דוא"ל פרטיות; החריג היחיד הוא המטא-נתונים הציבוריים של המחבר.
5. **יש לתעד כל החלטה במסמך ADR** ממוספר ומתוארך בתיקייה `docs/adr/`. אין לשכתב את המסמך לעולם.

## מה מתקבל בברכה

אפשר לפתוח issue ציבורי בנוגע לפקודה מהתיעוד שנכשלת, לבדיקת שלמות שנכשלת בעותק שלא שונה, למספר שפורסם ואינו תואם לפלט שלו, לבעיית תלויות או למחלוקת מדעית או עריכתית.

## Pull requests

תארו במספר שורות מה השתנה ומדוע. שמרו על commits קטנים; הודעות ה-commit באנגלית, בציווי, עם כותרת של 50 תווים לכל היותר. שינויים מגיעים ל-`main` רק דרך pull request שעובר את בדיקות ה-CI.

עצם הגשת התרומה מהווה הסכמה לכך שהקוד יופץ ברישיון Apache-2.0 והטקסט והנתונים ברישיון CC-BY-4.0, כמפורט ב־`NOTICE`.

## אבטחה

דווחו על פגיעויות באופן פרטי; ראו `SECURITY.md`.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
