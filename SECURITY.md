# Security policy

This repository is a static public portal whose published files are sealed with a SHA-256 `chain_hash`. It runs no service, holds no secrets and accepts no user data.

## What counts as a security issue here

- A way to make the integrity check (`make_provenance.py --verify`) pass on altered content, or fail on unaltered content.
- Code in `make_provenance.py --verify`, `sync_dossie.py`, `run_all.py` and the sealed files of `assets/`, `dossies/` and `tests/` that executes untrusted input, writes outside the paths it documents, or overwrites a frozen file.
- A vulnerable dependency (see the requirements files) that matters for running the code.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/brazilian.agency/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (output/provenance.json and output/hash-chain.md) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the current main branch is maintained, and only for the issues above.
