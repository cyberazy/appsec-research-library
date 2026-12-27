# Contributing to the library

Help readers verify a citation, correct attribution, repair an internal link or improve accessibility. Search existing issues first. Small corrections can go straight to a pull request.

## Your first contribution

- **Check one citation without installing anything.** Open the [index](https://cyberazy.github.io/appsec-research-library/), compare one record with its original publication and choose **Suggest a correction** if you find an error. Check that the citation key is in the form. Include the public evidence and what should change. For private matters use [SECURITY.md](SECURITY.md).
- **Share a reading workflow.** [Tell us what happened](https://github.com/cyberazy/appsec-research-library/issues/new?template=feedback.yml) when you searched for a source or imported the bibliography. A sentence about your goal and one about the result are enough.
- **Make a small pull request.** Pick an [open starter task](https://github.com/cyberazy/appsec-research-library/contribute), check for an existing PR, then link your change to the issue and describe how you verified it. Documentation and accessibility improvements are welcome.

## Editorial checklist

1. Identify the source by its public URL and the affected CSV row or Markdown page. Explain what you verified and when. Keep the original URL when adding a replacement or archive.
2. Use public bibliographic metadata. Credit the original author, keep excerpts short and write annotations in your own words. Do not copy articles, private reports, credentials, personal contact data or exploit material.
3. Edit the UTF-8 CSV and corresponding reading page together. Keep the header order, quote fields containing commas, use ISO dates and lowercase yes/no flags. Separate related URLs with spaces. Researcher items can omit a date or summary if unavailable.
4. Reconcile researcher handles, counts, first and last known dates and library membership. Update any affected README counts with the statistics script. Multiple classifications of the same URL are allowed. The first entry supplies its exported metadata.
5. For a correction or removal involving private information, use the [private contact route](SECURITY.md). Do not reproduce the affected material in an issue.

## Local checks

Use Python 3.11+ and a recent Node.js. From the repository root run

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

## Review and release

Include the purpose, evidence and checks run in your PR. Note any limitations. The maintainer verifies attribution, license compatibility, links and generated artifacts before merging. See [the conduct guidelines](CODE_OF_CONDUCT.md).

For a release, update the changelog and version label, run checks on the final commit, then tag that commit with a semantic version. Publish the contents of the fresh build as a zip plus the citation and statistics files. Verify the deployed index and downloads. Use a patch for corrections, a minor version for compatible additions and a major version for incompatible export changes.
