# Contributing to the library

Help readers verify a citation, correct attribution, repair an internal link or improve accessibility. Search existing issues first. Small corrections can go straight to a pull request.

## Choose a contribution

Start with something you already use. Check the linked issue for current status and comments before starting. If it has closed, [browse open tasks](https://github.com/cyberazy/appsec-research-library/issues?q=is%3Aissue%20is%3Aopen%20no%3Aassignee).

| I can help with | Choose one task | What to include |
| --- | --- | --- |
| Reference managers | [Zotero](https://github.com/cyberazy/appsec-research-library/issues/1) or [Mendeley](https://github.com/cyberazy/appsec-research-library/issues/5) | A tested import guide with the app version and a sample record check |
| Source verification | [Check publication titles](https://github.com/cyberazy/appsec-research-library/issues/7) | Public evidence for a correction, with the original URL intact |
| Release downloads | [Verify signed files](https://github.com/cyberazy/appsec-research-library/issues/25) or [use the ZIP offline](https://github.com/cyberazy/appsec-research-library/issues/27) | Reproducible instructions and a failure case |
| Browser testing | [Long titles on narrow screens](https://github.com/cyberazy/appsec-research-library/issues/29) or [keyboard, screen reader, zoom or forced colors](https://github.com/cyberazy/appsec-research-library/issues/30) | A tested procedure for one environment, with expected and observed behavior |
| Python | [Test citation key stability after a metadata correction](https://github.com/cyberazy/appsec-research-library/issues/13) | Use synthetic data and run offline. See [a merged BibTeX regression test](https://github.com/cyberazy/appsec-research-library/pull/32) for an example. |
| JavaScript | [Search shortcut](https://github.com/cyberazy/appsec-research-library/issues/11) | Check keyboard behavior and add a regression test. See [the merged key lookup](https://github.com/cyberazy/appsec-research-library/pull/35) for an example. |
| Data exports | [CSV download](https://github.com/cyberazy/appsec-research-library/issues/8) | A sample export and checks for quoting, Unicode and row counts |

### From issue to first PR

1. Comment with the task and the scope you plan to cover. For shared issues, name one scenario and use **Refs** instead of **Closes** in the PR so other scenarios stay open.
2. Fork the repository and create a branch from `main`. For a small documentation change, GitHub's file editor can create the fork and branch for you. Never include private data or credentials.
3. Open a PR against `cyberazy/appsec-research-library:main`. Link the issue, describe what you tested and note anything you could not verify. A draft is welcome if you need feedback. If CI is waiting for approval, the maintainer can start it.

For example, a screen reader volunteer could write “Refs #30. I checked filtering and reset in Firefox with NVDA. The guide records what was announced and how to repeat the check.” Include only observations you actually made.

## Your first contribution

- **Check one citation without installing anything.** Open the [index](https://cyberazy.github.io/appsec-research-library/), compare one record with its original publication and choose **Suggest a correction** if you find an error. Check that the citation key is in the form. Include the public evidence and what should change. For private matters use [SECURITY.md](SECURITY.md).
- **Share a reading workflow.** [Tell us what happened](https://github.com/cyberazy/appsec-research-library/issues/new?template=feedback.yml) when you searched for a source or imported the bibliography. A sentence about your goal and one about the result are enough.
- **Make a small pull request.** Pick an [open starter task](https://github.com/cyberazy/appsec-research-library/contribute), check for an existing PR, then link your change to the issue and describe how you verified it. Documentation and accessibility improvements are welcome.

## Review a change

[Open pull requests](https://github.com/cyberazy/appsec-research-library/pulls) are another way to contribute. No write access is needed. Pick a change in an area you know, such as citation exports, keyboard navigation or build provenance.

1. Read the linked issue and the [review checklist](GOVERNANCE.md#review-checklist). Check the diff before running code. Use an isolated environment without credentials for unfamiliar changes.
2. Check one example and one edge case. For a citation correction, compare the record with the original publication. For a workflow change, compare the triggers and permissions with the previous version.
3. In **Files changed**, choose **Review changes**. Mention the commit, what you checked and any limits. Use **Comment** for partial feedback, **Request changes** for a blocking defect or **Approve** when satisfied with the change. Report sensitive findings through [SECURITY.md](SECURITY.md).

## Editorial checklist

1. Identify the source by its public URL and the affected CSV row or Markdown page. Explain what you verified and when. Keep the original URL when adding a replacement or archive.
2. Use public bibliographic metadata. Credit the original author, keep excerpts short and write annotations in your own words. Do not copy articles, private reports, credentials, personal contact data or exploit material.
3. Edit the UTF-8 CSV and corresponding reading page together. Keep the header order, quote fields containing commas, use ISO dates and lowercase yes/no flags. Separate related URLs with spaces. Researcher items can omit a date or summary if unavailable.
4. Reconcile researcher handles, counts, first and last known dates and library membership. Update any affected README counts with the statistics script. Multiple classifications of the same URL are allowed. The first entry supplies its exported metadata.
5. For a correction or removal involving private information, use the [private contact route](SECURITY.md). Do not reproduce the affected material in an issue.

## Local checks

Use Python 3.11+ and Node.js 22.12 or newer in the 22.x line. From the repository root run

```sh
python scripts/stats.py
python -m unittest discover -s tests -v
python scripts/catalog.py
python scripts/links.py
node --check site/app.js
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8000/ and check search, reset, keyboard navigation, the narrow layout and both citation downloads. Generated files belong in the build output only. The site requires no package installation and loads no third-party scripts.

Local previews do not request the Hits.sh badge. `showViews()` in `site/app.js` creates the badge image once per page load only at the published origin `https://cyberazy.github.io`, on `/appsec-research-library/` or `/appsec-research-library/index.html`, with the view-history link present. The image uses a fixed URL with no referrer. Search and pagination do not request it again. The counter approximates badge requests, not unique visitors: reloads and bots can increase it, while blocking and caching can hide requests.

To verify the local behavior, open the browser's Network panel, reload the localhost page and filter for `hits.sh`. Search the index and change pages; no badge image request should appear. Do not open the external view-history or counter-privacy links during this check.

## Generated test cases

Run `python -m unittest discover -s tests -v` for the CSV round trips and malformed rows.
For the search and pagination properties use Node.js 22 and npm from the repository root.

```sh
npm ci --prefix tests/fuzz --ignore-scripts
npm --prefix tests/fuzz test
```

The JavaScript suite runs the site code against synthetic records in a simulated DOM.
It checks page boundaries, ordering, filters and reset-to-first-page behavior across 300 cases.
Set `FC_SEED` to the seed printed by fast-check to repeat a failure. The browser build has no npm dependency.
Include a regression test with a bug fix and tests for new behavior. Explain any exceptions in the pull request.

## Measuring statement coverage

Run the standard setup above first, including the catalogue build and npm ci. The normal tests need no coverage tools. To measure all three Python scripts and the browser renderer on Linux, use a temporary tools directory outside the checkout.

```sh
tools=$(mktemp -d)
python -m venv "$tools/env"
"$tools/env/bin/python" -m pip install coverage==7.18.1
COVERAGE_FILE="$tools/data" "$tools/env/bin/python" -W error -m coverage run --source=scripts -m unittest discover -s tests
COVERAGE_FILE="$tools/data" "$tools/env/bin/python" -m coverage report -m --fail-under=80
npm install --prefix "$tools" --ignore-scripts --no-audit --no-fund istanbul-lib-instrument@6.0.3
NODE_PATH="$tools/node_modules" CATALOG_COVERAGE=1 CHECK_BUILT_INDEX=1 node --throw-deprecation --test tests/fuzz/search.test.js
```

The browser tests share Istanbul statement counters across simulated pages and check the 80% target. The built-index check feeds the real export to the renderer. CI runs this check on every build, with no instrumentation. These measurements cover production source statements, not browser compatibility, branch coverage or external websites.

## Change requirements

Only submit material you have the right to contribute under the repository license. Keep code, tests and documentation current in the same change. Major features require automated tests. Bug fixes should include a regression test that fails before the fix. Explain any exception and how the behavior was checked.

For Python use four spaces, snake_case functions and explicit imports. For JavaScript use two spaces, camelCase functions, const by default and semicolons. In both languages use UTF-8, avoid trailing whitespace and keep untrusted data separate from markup. Follow the [review checklist](GOVERNANCE.md#review-checklist).

The build uses the Python standard library. Test dependencies are recorded in [the npm lockfile](tests/fuzz/package-lock.json). [Dependabot](.github/dependabot.yml) checks actions and test dependencies weekly. Review advisories for reachability, update affected dependencies and rerun both test suites. Record the reason when a finding does not apply.

[Extended CodeQL](.github/workflows/codeql.yml) checks Python and JavaScript on PR open, update, reopen and transition from draft to ready, on pushes to main and weekly. The log shows rule identifiers and counts. Use the same revision and security-extended suite locally to investigate. Default setup handles the Security tab. Report sensitive findings privately.

## Review and release

Include the purpose, evidence and checks run in your PR. Note any limitations. The maintainer verifies attribution, license compatibility, links and generated artifacts before merging. See [the conduct guidelines](CODE_OF_CONDUCT.md).

For a release, update the changelog and run the checks on the final commit. In **Actions → Library → Run workflow**, select `main`, provide an unused tag such as `v1.1.0` and enable publication. Use a patch for corrections, a minor version for compatible additions and a major version for incompatible export changes.

Pushes to `main` and manual builds produce a `signed-library` workflow artifact after Pages succeeds. Each build signs SLSA provenance for the ZIP, both citation downloads and the statistics file. CI verifies all four against the source commit before the manual publication job can run. Check the deployed index and downloads after publication.

For a signed release, download the attested files and their matching `provenance.sigstore.json` into one empty directory without executing any downloaded code. First resolve the expected commit digest from the release tag (for `v1.1.0`, the tag points to `121ff602efa8b650d20339e7aa949996466e1334`):

```sh
gh release view v1.1.0 --repo cyberazy/appsec-research-library --json targetCommitish
```

Then verify all four attested release files with the repository and source commit pinned:

```sh
tag=v1.1.0
sha=121ff602efa8b650d20339e7aa949996466e1334

gh release download "$tag" --repo cyberazy/appsec-research-library \
  --pattern "library-$tag.zip" \
  --pattern citations.json \
  --pattern citations.bib \
  --pattern stats.json \
  --pattern provenance.sigstore.json

(
  for file in "library-$tag.zip" citations.json citations.bib stats.json; do
    gh attestation verify "$file" \
      --repo cyberazy/appsec-research-library \
      --source-digest "$sha" \
      --bundle provenance.sigstore.json || exit 1
  done
)
```

Only those four release assets are covered by `provenance.sigstore.json`. GitHub's automatic **Source code (zip)** and **Source code (tar.gz)** archives are generated separately from the tag and are not included in the attestation bundle.

If any file fails verification (a non-zero exit code from `gh attestation verify`), stop and do not use or extract it. Confirm that you downloaded the matching `provenance.sigstore.json` from the same release tag, re-check the expected commit digest, and retry with a fresh download from the official release page. If a fresh copy still fails, report it privately following [SECURITY.md](SECURITY.md) rather than using the file.

`provenance.intoto.jsonl` contains the signed in-toto envelope. Keep the Sigstore bundle for certificate and transparency log evidence. Release `v1.0.0` predates this workflow.

## Style checks

[Code style](.github/workflows/style.yml) runs on pull requests and pushes to main. Fix failures before merging. On Linux x86-64, use a fresh Python 3.12 virtual environment and Node 22 from the repository root.

```sh
python -m pip install --only-binary=:all: --require-hashes -r requirements-lint.txt
ruff check scripts tests
ruff format --check scripts tests
npm ci --prefix tests/fuzz --ignore-scripts --no-audit --no-fund
tests/fuzz/node_modules/.bin/biome ci site tests
```

On other platforms install the same Ruff version using a compatible distribution. The pinned wheel hash is for CI. [Ruff](ruff.toml) checks Python and [Biome](biome.json) checks JavaScript. Review any formatter edits before committing. Limit exceptions to a specific rule and line, explain the external constraint inline and call it out in the PR. The test harness preserves the browser URL global and the Istanbul coverage key.

## Regression tracking

For each defect, add a test that fails without the fix or explain why automation is impractical. Review merged fixes over the preceding six months and update this list at release time. Count distinct fixes, not test cases.

| Change | Automated evidence |
| --- | --- |
| [Pagination focus](https://github.com/cyberazy/appsec-research-library/pull/9) | [UI tests](tests/fuzz/search.test.js) check the focusable status element, focus calls and page ranges in both directions. This simulates the DOM and does not test speech output. |
| [Malformed catalogue entries](https://github.com/cyberazy/appsec-research-library/pull/20) | [UI tests](tests/fuzz/search.test.js) check rejection before rendering. |
| [fast-check import migration](https://github.com/cyberazy/appsec-research-library/pull/18) | Existing tests exercise the import. Count this as uncovered if treated as a fix. |

Through this review, two of three changes have dedicated tests even counting the dependency migration. New features and documentation are excluded. The [annual totals feature](https://github.com/cyberazy/appsec-research-library/pull/3) also has a test for chronology, counts and row headings.
