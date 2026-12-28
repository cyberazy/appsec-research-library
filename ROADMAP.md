# Roadmap

The maintainer prioritizes corrections and accessibility before adding new features.

## Scope for January through December 2027

Keep the library usable as a static, downloadable reference. During the first half of the year, prioritize source verification, keyboard access and validation of imported records. In the second half, revisit identifiers and coverage reports using reader feedback. Review priorities quarterly in the issue tracker. Dates describe planning windows, not release commitments.

This plan excludes hosting copies of linked articles, collecting credentials, running scans of cited sites, adding reader accounts and storing search histories. A proposal that changes these boundaries requires a public design discussion and an update to the [threat model](ARCHITECTURE.md).

## Next

- Verify five placeholder references in the original researcher table. Replace only when an original source confirms the citation. Remove obsolete exceptions from validation.
- Review repeated source URLs for differing author or title metadata. Document editorial decisions before changing canonical titles.
- Collect feedback on keyboard navigation and mobile reading. Record the browser, viewport and expected behavior.

## Later

- Add stable identifiers for publications that have DOIs, with provenance for each match.
- Document changes in yearly coverage between releases and provide a machine-readable change summary.
- Evaluate an additional citation format based on requests from readers.

Progress is tracked in public issues and the [changelog](CHANGELOG.md). No release date is promised for these items.
