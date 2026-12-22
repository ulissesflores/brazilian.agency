<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. README art and five-language README drawn from the data, numbers locked by a test outside the seal

- Status: accepted
- Date: 2026-12-22

## Context

The README was one Portuguese file with no picture. Some of its sentences were wider than the repository supports: it said
the seal covers "every published file" (it covers 14 files; the README, the metadata, the community files, the CI workflows
and `output/` are outside it), that the independence line is "on every page" (the test reads the home page only; neither
`404.html` nor the dossier page carries it), and that the dossier is the copy of "a version with a DOI" (the copy is the
page at commit `c6c107f` of the dossier repository, between its tags v1.0.0 and v1.0.1, and it predates a correction
of the dossier's external-debt statement that the dossier repository records in v1.0.1). It said that `make_provenance.py`
writes "the new hash and origin" after a sync (it writes the hash of the copy; the origin is a constant in the script).
Its quick start also ended in `run_all: OK` without saying that pytest must be installed first.

At the same time `make_provenance.py` seals every file under `assets/`, `dossies/` and `tests/` (caches excepted), so nothing there may change
without a new seal and a new version of the portal. A README picture in `assets/` or a test in `tests/` would do exactly that.

## Decision

1. `docs/brand/make_brand.py` draws a banner, four finding cards and a chart in five languages (en, pt-BR, es, it, he) and
   two themes, and writes `docs/brand/facts.json`. It reads every number from `output/provenance.json`,
   `tests/test_portal.py`, `pyproject.toml` and `index.html`. The pictures live in `docs/`, outside the sealed folders.
2. The test that locks the art and the five README files lives in `tests_readme/`, not in `tests/`. It compares
   `facts.json` and every SVG with a fresh drawing, reads the README tables cell by cell against the measured values,
   runs `run_all.py` and compares its output with the expected-output block, checks the five files for structural parity
   (not for meaning), and asserts that the enumerated files added for the README are outside the set
   `make_provenance.py` hashes.
   The CI runs it as a separate step; `run_all.py` and `pyproject.toml` `testpaths` are untouched.
3. The seal is not rebuilt: `python3 make_provenance.py --verify` prints the same `chain_hash` before and after.
4. The five README files say what the seal covers and what it does not, date the dossier copy as a snapshot, and print the
   numbers the home page declares about dossier 001 only as declared there, not as measured here.
5. The terminal recordings in `docs/demo/` print the chain hash, so they stay outside the seal and are recorded last.
6. The laboratory mark is added to the Author section; its notice is in `NOTICE`.

## Alternatives considered

- Put the art in `assets/brand/` and the test in `tests/`, then reseal: rejected, it changes the `chain_hash` for a
  presentation change and would need a new version of the portal.
- Keep the README claims and add the art only: rejected, the claims above are not supported by the files.
- Rebuild the dossier copy from the current dossier release: not done here; it changes a sealed page and needs a seal, a
  version and a decision of the maintainer.

## Consequences

- The README numbers can no longer drift from the portal's files without failing a CI step.
- The dossier copy is stated as the 2026-10-23 snapshot; the dossier repository has later releases that the portal does
  not follow, and this is written in the README instead of being hidden.
- The independence line is still absent from `404.html` and from the dossier page, and the dossier page still carries the
  external-debt statement that its repository later corrected; changing them is a sealed change and is left to a later
  version.
- The check of the dark laboratory mark needs Pillow, which the CI does not install (an unpinned install would lower the
  pinned-dependency score); it is skipped there and runs wherever Pillow is present.

## Update (2026-12-22)

The held page was replaced before the first version: the copy is now the dossier page at tag v1.0.1 (identical at
v1.1.0), which carries the corrected external-debt statement, and `sync_dossie.py` reproduces it byte for byte. The
statements above about the commit `c6c107f`, the 2026-10-23 snapshot and the uncorrected page describe the state when
this decision was taken (2026-12-22, earlier in the day). `sitemap.xml` dates follow the change.
