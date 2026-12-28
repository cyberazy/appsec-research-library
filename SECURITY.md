# Security and privacy

This project maintains citations and a static website. The current main branch and latest stable release receive fixes. This policy does not grant authorization to test linked services or third-party systems.

## Private reports

For a security flaw in this repository or an accidental disclosure, use **Security → Report a vulnerability** if available. Otherwise use a private contact method listed on the [maintainer profile](https://github.com/cyberazy) if available, or [GitHub Support](https://support.github.com/contact) for urgent exposed private data. Never include secrets or sensitive material in a public issue. If there is no private channel, open a minimal issue asking for one without details.

Provide a file path or release, impact and a redacted description. Maintainers should acknowledge the report privately, limit access to the evidence, remove exposed material, coordinate any credential rotation with its owner and verify the correction before a public notice. Do not disclose personal details in release notes.

For ordinary broken citations, attribution corrections and removal requests involving only public information, use the citation issue form. External websites are independent and may change. The index never fetches a source on a reader’s behalf.

## Response and recovery

1. The maintainer acknowledges reports privately, records affected revisions and confirms the reporter's preferred credit. Keep identifying details private unless publication is agreed.
2. Reproduce the issue on an isolated local copy with synthetic records. Assess impact on the published site, exports, build and readers. Contain active exposure promptly. Restrict compromised credentials and involve the hosting provider if history or caches need removal.
3. Prepare the fix privately where disclosure would cause harm. Add a regression test, review privileges and verify the corrected build. Coordinate disclosure and remediation with the reporter.
4. Publish affected versions, mitigation, fixed revision and upgrade instructions when safe. Credit reporters as agreed, respecting anonymity. Confirm recovery with the reporter and record follow-up tasks.

Readers can upgrade by reopening the published index and replacing cached downloads with verified corrected copies. For a local installation, build the corrected revision in a fresh directory using [the setup guide](CONTRIBUTING.md#local-checks). Keep local annotations separately.
