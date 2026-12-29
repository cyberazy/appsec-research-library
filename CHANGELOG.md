# Changelog

## Unreleased

- Find a citation by its complete BibTeX key, even with different capitalization or surrounding spaces. The year filter still applies. Thanks to [@zgndia](https://github.com/cyberazy/appsec-research-library/pull/35).

## 1.1.0 — 2026-12-28

- Follow the system dark theme, provide a table of annual source counts and return keyboard focus to the results status after pagination.
- Validate citation records before rendering. Add links for corrections, feedback and first contributions. The published index requests a Hits badge without a referrer.
- Add generated test cases, accessibility regression checks, automated style checks and extended CodeQL analysis.
- Publish signed build provenance for `library-v1.1.0.zip`, `citations.json`, `citations.bib` and `stats.json`. Use the [verification instructions](CONTRIBUTING.md#review-and-release) with `provenance.sigstore.json`. The signature covers the four listed files, not GitHub's automatic source archives.

## 1.0.0 — 2026-12-26

First versioned publication of the bibliography.

- Added a static citation index with title and author search, publication year filters, sorting, pagination and a yearly chart.
- Added deterministic JSON and BibTeX exports for 716 distinct URLs from 737 library entries. The researcher tables contribute aggregate counts only.
- Added CSV consistency checks, local link checks, automated tests and Pages deployment.
- Documented contribution, moderation, security and release procedures. Added issue and pull request templates.

The source CSVs remain unchanged. Five illustrative or local URL occurrences in the optional links column are recorded as warnings. See [data quality notes](DATA_QUALITY.md).
