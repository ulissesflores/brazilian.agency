<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. A new seal corrects what the pages say about the order of the rules

- Status: accepted
- Date: 2026-12-23

## Context

The home page said, in five sentences, that the rule or the pre-registration came before the result. The dossier page
said it in one. The record of the dossier does not show that order for the 57 numbers: its methodology says that their
specifications were fixed after an exploratory pass, and no record dates the verdict rule before the results.

## Decision

1. The five sentences of the home page are corrected.
2. The sentence of the dossier page is corrected in its own repository, with two others that miscounted the rounds of
   the literature search, and the page is copied with `sync_dossie.py`.
3. The seal is recomputed, because both pages are inside it: `6acb2c97a8dab4d1` replaces `897b3252be655b3a`.

## Consequences

No number and no verdict changes. The earlier seal stays in the git history, with the files it covers.
