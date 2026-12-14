# @Paaastha

- **Public profile:** [https://x.com/Paaastha](https://x.com/Paaastha)
- **Focus areas:** Env-var API-path RCE, team-transfer authz bypass, login-portal ATO, hardware command execution
- **Items indexed:** 14 (writeup: 5, technique: 5, tool: 4), dated 2025-04-25 to 2026-02-11
- **Public posts reviewed at collection:** 134
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (7), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (2), [RCE and command injection](#rce-and-command-injection) (1), [GraphQL and API security](#graphql-and-api-security) (1), [Cross-site scripting](#cross-site-scripting) (1), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (1), [Business logic flaws](#business-logic-flaws) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Command execution on a hardware device** (2025-11-09, writeup): A weekend total of $10,853, of which $8,000 was for command execution in a hardware device. No payload or device name is in the text. [source](https://x.com/Paaastha/status/1987493495884710396)
- **A SAML finding** (2025-11-05, writeup): She reported a $1,612 bounty for a SAML finding (and said it was a successful gym day). No technical detail is in the text. [source](https://x.com/Paaastha/status/1986174521821495319)
- **Where the $100k came from — 24–25 September 2025** (2025-09-24, technique): In replies around her $100k HackerOne milestone she said most of her listed issues were still unresolved, so public “vulns found” counts were incomplete. About 60% of her bounty total was from the Amazon VRP, mostly high and critical findings (she said that program’s low and medium rates are low, but criticals pay well). Amazon Devices paid more than a typical web app. [source](https://x.com/Paaastha/status/1970844101873385893) | [link 1](https://x.com/Paaastha/status/1970890617518772541)
- **A bug tied to the CI/CD pipeline** (2025-09-16, writeup): In a reply, she said there was no special trick: months of digging into the target and learning how it worked led to the bug, and that the bug was tied to the CI/CD pipeline. The tweet does not identify which finding this was. [source](https://x.com/Paaastha/status/1968014478089605419)
- **Mediums pay the bills** (2025-07-11, technique): A short reminder that while hunters chase highs and criticals, mediums are what pay the bills. [source](https://x.com/Paaastha/status/1943641484684926994)
- **Obsidian for bounty notes** (2025-05-12, tool): She called Obsidian a great tool for notes during bug bounty. [source](https://x.com/Paaastha/status/1921932026094952795)
- **Ad blockers hiding popups** (2025-05-05, tool): In a reply, she noted that for people who could not reproduce something, ad-blocker extensions can block popups without showing a warning. [source](https://x.com/Paaastha/status/1919527957095448905)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Shared write-up: “Exploiting the Feature Factory”** (2026-02-11, technique): She posted “Worth a read!” pointing at @kapeka’s article on a methodology for finding high-impact bugs: https://kapeka.dev/blog/exploiting-the-feature-factory [source](https://x.com/Paaastha/status/2021578738412954034) | [link 1](https://kapeka.dev/blog/exploiting-the-feature-factory)
- **Nineteen submissions to one program in June** (2025-07-02, technique): She submitted 19 vulnerabilities to a single program in June and asked whether that was slow, and how others hack several programs at once without automation. The HackerOne “last month” link in the tweet resolved to a sign-in page. [source](https://x.com/Paaastha/status/1940369845394325638)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **First RCE: change an API path through an environment-variable store** (2025-08-21, writeup): She said this was her first RCE: she could update an API path using the target’s own environment-variables store, which gave her full control of the API endpoint. No further steps are in the text. [source](https://x.com/Paaastha/status/1958421871323472229)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Authorization bypass: API transfer to teams she could not access** (2025-04-25, writeup): A $2,211 HackerOne bounty for bypassing authorization through the API and making a transfer to teams she did not have permission for. No request details are in the text. [source](https://x.com/Paaastha/status/1915763994045907451)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **What she hunts on e-commerce** (2025-05-07, technique): Asked what she looks for, she said it depends on the target, but mostly IDORs, privilege escalations, and XSS on e-commerce platforms. [source](https://x.com/Paaastha/status/1920184297388204515)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **Jadx for endpoints in an APK** (2025-11-05, tool): She recommended Jadx for pulling endpoints from an APK and asked what other tools people use for similar unique cases. [source](https://x.com/Paaastha/status/1986174279881531620)

## Business logic flaws

Library page: [Business logic flaws](../library/business-logic.md)

- **Burp Auto Repeater for logical bugs** (2025-05-12, tool): Asking for must-use Burp extensions, she said Auto Repeater had helped her find logical issues, but that it had been crashing a lot. [source](https://x.com/Paaastha/status/1921929500264124607)
