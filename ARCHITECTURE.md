# Architecture and threat model

This is a static bibliography. Readers need accurate attribution, safe navigation and downloads they can associate with a particular build. There is no application account, write API or database. Hosting, repository access and TLS termination depend on GitHub.

## Data flow

1. Contributors propose changes to the three CSV tables in [data](data) and the reading notes. A reviewer checks the public source, attribution and permission to publish. Treat every field as untrusted, even in a correction from a known contributor.
2. [The builder](scripts/catalog.py) reads local UTF-8 data, validates schemas and cross-table relationships, then selects the first entry for each source URL. A truncated SHA-256 digest of the URL supplies a citation key. Use the complete URL to check identity. The key provides no proof of authenticity.
3. The builder writes the catalogue, statistics, BibTeX, license and static assets into a fresh output directory in CI. The browser requests citations.json from the same origin. Search, sorting and pagination operate in memory.
4. [Library CI](.github/workflows/library.yml) separates pull request verification from deployment. On main, Pages deploys the build. A separate job signs build provenance and checks the four subjects. Publication as a release requires a manual request. See [verification instructions](CONTRIBUTING.md#review-and-release).

## Security requirements and evidence

| Boundary and threat | Required behavior and control | How to check it | Remaining exposure |
| --- | --- | --- | --- |
| Contributor to builder, malformed or misattributed data | Reject unexpected headers, broken rows and invalid source URLs. Check the original before accepting metadata. | Run [catalogue tests](tests/test_catalog.py) and [CSV properties](tests/test_csv_properties.py), then compare the affected record with its source. | A valid URL can be misleading or change ownership. Some historical illustrative values are explicitly omitted from secondary links. |
| Catalogue to browser, injected markup or navigation | Render labels as text. Accept only HTTP and HTTPS sources. Use a fixed correction destination and encode parameters. | Inspect [the renderer](site/app.js) and exercise [search properties](tests/fuzz/search.test.js). In a local preview check that markup in a synthetic title displays literally. | HTTP destinations lack transport protection. Opening a citation leaves the site. |
| Reader to external services, query disclosure | Keep filters local. The published page uses a fixed Hits.sh image URL with no referrer. | Follow the [network check](CONTRIBUTING.md#local-checks). Verify that changing filters makes no extra badge requests. | The counter can see request metadata including the IP address. Hosts and clicked destinations have their own policies. |
| Pull request to CI, untrusted code | Keep verification read-only, avoid privileged PR triggers and pin actions to immutable revisions. Separate deployment and signing credentials by job. | Review the actual permission blocks and [workflow tests](tests/test_workflow_policy.py). Inspect action changes before merging. | The tests check common declarations, not every YAML representation. A change can also edit tests. An independent review remains valuable. |
| Build to reader, substituted files | Verify the attestation against the expected repository and commit before relying on a signed download. | Compare the expected revision and verify the exact file using the matching bundle. | This does not certify cited content, historical unsigned releases or the live Pages response. |

## Responding to failure

Reject a change that weakens these guarantees until its impact is understood. If a bad build reaches Pages, revert the offending change through a PR, verify the rebuilt index and downloads and record the affected revision. For exposed personal data or credentials, start with [private handling](SECURITY.md) because reverting a commit leaves history and cached copies.

Update this document in the same PR as any change to data sources, browser requests, trust boundaries or publication privileges. Recheck assumptions when changing hosting or adding a dependency.

## Algorithm changes

The catalogue has no selectable cryptographic suite. Hosting handles HTTPS and the external signing and verification tools determine the provenance algorithms. Maintaining parallel implementations in the static client would duplicate that tooling without protecting an additional trust boundary. If the provider changes algorithms, test signing and verification together on a sample build and preserve verification instructions for older bundles.

Citation keys are stable references, not security checks. Changing their digest would break links in existing bibliographies. Preserve old identifiers and document a migration before changing the key format.
