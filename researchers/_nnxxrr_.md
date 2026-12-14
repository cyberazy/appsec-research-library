# @_nnxxrr_

- **Public profile:** [https://x.com/_nnxxrr_](https://x.com/_nnxxrr_)
- **Focus areas:** Form-field XSS this.id spray, amr_id IDOR, banned-user 403 vs 200, Kibana CVE-2026-0543
- **Items indexed:** 8 (technique: 7, writeup: 1), dated 2024-05-11 to 2026-09-20
- **Public posts reviewed at collection:** 142
- **Vulnerability classes:** [IDOR / BOLA](#idor--bola) (3), [Cross-site scripting](#cross-site-scripting) (2), [Cross-site request forgery](#cross-site-request-forgery) (1), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (1), [Reconnaissance and methodology](#reconnaissance-and-methodology) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Banned user: ticket UI returns 403, a specific endpoint still returns 200** (2026-09-20, technique): He credited HackerOne mediation and described an access-control gap after an attacker account was banned. The tickets page in the UI returned 403 Access Denied, but the same tickets were still reachable through a specific endpoint that returned 200 OK. That path still exposed the seller’s ticket data, including both old tickets and newly created ones. He did not name the endpoint in the recovered text; [source](https://x.com/_nnxxrr_/status/2101515108392575333)
- **Private-file IDOR via amr_id** (2024-05-12, technique): In Indonesian, he said someone might think their storage was safe while private files were being stolen through an IDOR on `amr_id`. The only other detail is a screenshot, which was not transcribed. No target name is in the recovered text. [source](https://x.com/_nnxxrr_/status/1789795776530379182)
- **Ten IDOR reports to TikTok (no method in the text)** (2024-05-11, technique): He said he had submitted 10 IDOR reports to TikTok’s bug bounty program, with 4 still pending and 6 newly opened, and hoped they were not duplicates. The tweet does not describe a parameter, endpoint, or exploit path. [source](https://x.com/_nnxxrr_/status/1789144965525938475)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **YesWeHack payout: reflected XSS (CWE-79)** (2025-07-14, technique): He posted a YesWeHack reward for reflected XSS (CWE-79). The tweet has no payload or endpoint. It links his public hunter profile. [source](https://x.com/_nnxxrr_/status/1944609580870472179) | [link 1](https://yeswehack.com/hunters/muhammadnur)
- **Spray every form field: onfocus=eval(atob(this.id))** (2025-01-28, technique): He said to spray a default payload on every form field. The recovered tweet text is HTML-encoded and, in the API copy, the `atob(...)` argument was wrapped as a t.co short link. That short link expands to `this.id`. [source](https://x.com/_nnxxrr_/status/1884284674761187384)

## Cross-site request forgery

Library page: [Cross-site request forgery](../library/csrf.md)

- **CSRF that changes another account’s profile data** (2024-10-29, technique): He said a report from the previous year had only entered a hall of fame in the current year. The bug, as he labeled it, was CSRF that changes another account’s profile data. The tweet has no request, form, or token-bypass detail. The attached screenshot was not transcribed. [source](https://x.com/_nnxxrr_/status/1851241656072200424)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **First CVE: denial of service in Kibana’s Email Connector** (2026-01-15, writeup): He announced his first CVE, CVE-2026-0543, and linked a news post about Elastic patching several issues. The tweet itself has no technical write-up. [source](https://x.com/_nnxxrr_/status/2011768000983261564) | [link 1](https://cybersecuritynews.com/elastic-patches-multiple-vulnerabilities/) | [link 2](https://nvd.nist.gov/vuln/detail/CVE-2026-0543) | [link 3](https://discuss.elastic.co/t/kibana-8-19-10-9-1-10-9-2-4-security-update-esa-2026-08/384523)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **“Informative” report quietly fixed and not reopened** (2024-12-31, technique): He said an older report marked informative was not reopened, but the vendor quietly fixed the issue anyway. He treated that as a long-running pattern in bug bounty that hunters end up getting used to. No program name or bug class is in the recovered text. [source](https://x.com/_nnxxrr_/status/1874229592862711863)
