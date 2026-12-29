# Decisions and review

The project has one day-to-day maintainer. [@cyberazy](https://github.com/cyberazy) maintains the repository, triages private reports, manages access, decides what merges and publishes releases. [CODEOWNERS](.github/CODEOWNERS) routes contributed changes for review. It does not grant access or impose another approval.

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

## Maintenance routine

- Weekly, triage new reports and check open contributions for unanswered questions or failed checks. Link a reproducible example to the relevant issue. Close a report only when the outcome is documented.
- For changes to signing, deployment or permissions, invite a contributor familiar with the affected area to review the current revision. Explain the specific decision that needs review. Keep review voluntary and record any unreviewed risk in the PR.
- After a release, verify the published files against the tagged commit using the [release instructions](CONTRIBUTING.md#review-and-release). Check the [Scorecard report](https://scorecard.dev/viewer/?uri=github.com/cyberazy/appsec-research-library) timestamp against the release time. If the report predates publication, check the next scheduled run before diagnosing missing signatures.

## Continuity

If [@cyberazy](https://github.com/cyberazy) can no longer maintain the project, [@razihosseini](https://github.com/razihosseini) has agreed to continue releases or coordinate a handover to a new maintainer. The owner retains administrative access and final say over routine merges.

On 2026-12-29, the owner verified that @razihosseini accepted the invitation and has Write access to this repository. @cyberazy retains Admin access. Each can manage issues, merge changes after required checks pass and [publish GitHub releases](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) from their own account. If either person becomes unavailable, the other continues through this repository and its existing release channel. No transfer of personal credentials is required.

For a handover, announce the successor in this repository, grant only the permissions needed, rehearse a build and recovery, then revoke obsolete access. Never exchange personal tokens.

### Recovery rehearsal

The continuity plan calls for issue handling, merging and release capability within seven days of confirming either maintainer is unavailable. Repository permissions have been checked. The timed recovery rehearsal below has not yet been completed.

1. Within 24 hours, the backup maintainer checks access from their own account, acknowledges open issues and confirms access to private reports without copying them into public issues.
2. By day three, triage a sample issue and process a small reviewed change through normal CI. If blocked, contact the repository owner or platform support through official recovery channels. Record the missing permission without sharing credentials.
3. By day seven, build from the merged commit, verify the signed artifacts and confirm release permissions. Rehearse publication in a test repository with equivalent permissions. Do not publish a production release for practice.
4. Record the date, participants, elapsed time and unresolved blockers. Repeat after access changes. A public fork alone does not demonstrate recovery of the original project.
