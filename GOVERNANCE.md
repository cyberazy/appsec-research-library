# Decisions and review

The project uses a single-maintainer model. [@cyberazy](https://github.com/cyberazy) maintains the repository, triages private reports, manages access, decides what merges and publishes releases. [CODEOWNERS](.github/CODEOWNERS) routes contributed changes for review. It does not grant access or impose another approval.

Contributors supply public evidence, respect [the conduct policy](CODE_OF_CONDUCT.md) and follow [the contribution guide](CONTRIBUTING.md). Anyone can review. Reviewers identify the revision they checked, separate blocking defects from suggestions and describe tests and limitations. Contributors and reviewers are identified by their issue, PR and review history.

## Decision process

1. Discuss changes to collection scope, licenses, privacy or export formats in an issue before implementation. Small corrections can start with a PR. Keep sensitive evidence private.
2. Prefer corrections and accessibility work in the [roadmap](ROADMAP.md). Compare alternatives using evidence quality, reader safety, reproducibility and maintenance cost.
3. Record disagreement and alternatives in the thread. Invite a second opinion where appropriate. The maintainer makes the final decision and explains it. Reopen discussion when new evidence appears. Follow the conduct policy for conflicts involving the maintainer.

## Review checklist

- Compare the diff with the stated purpose. Confirm attribution, permission to contribute, source provenance and the absence of private data.
- For changes to the renderer or data flow, check [the security requirements](ARCHITECTURE.md) and exercise the relevant failure case. For workflow updates, inspect triggers, permissions, action revisions and artifact origins.
- Read the latest verify and extended analysis results. Request changes for reproducible defects. Recheck the latest commit after fixes and record an approval only after reviewing it.
- Seek independent review for changes to deployment, signing or access. The owner can merge after required CI succeeds. For self-authored changes, record checks and outstanding risks without claiming independent approval.

## Continuity

A second maintainer with release and recovery access has not been established by this policy. Public clones preserve the data and build instructions. They do not restore administrative access. For a planned handover, agree on a successor publicly, grant only the needed roles, rehearse a build and recovery, then review access and revoke obsolete grants. Never exchange personal tokens.
