## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python3 run_all.py`
- [ ] `python make_provenance.py --verify`
- [ ] `ruff format --check . && ruff check .`
- [ ] `interrogate -f 100 make_provenance.py run_all.py sync_dossie.py`
- [ ] I did not edit a frozen file (`index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `CNAME`, `sync_dossie.py`, `make_provenance.py`, `run_all.py`, `assets/`, `dossies/`, `tests/`, `output/`), or this is a new version
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] New functionality has a test in `tests/`, added in this pull request
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.
