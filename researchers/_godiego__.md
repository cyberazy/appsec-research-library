# @_godiego__

- **Public profile:** [https://x.com/_godiego__](https://x.com/_godiego__)
- **Focus areas:** Azure/Beanstalk takeover PoCs, overwritten-JS XSS, h1-templates, GitHub token rate-limit, Firefox captive-portal Burp tip
- **Items indexed:** 41 (technique: 22, writeup: 10, tool: 9), dated 2018-09-16 to 2026-11-26
- **Public posts reviewed at collection:** 310
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (21), [Cross-site scripting](#cross-site-scripting) (6), [Subdomain takeover](#subdomain-takeover) (3), [Information disclosure and secrets](#information-disclosure-and-secrets) (2), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (2), [GraphQL and API security](#graphql-and-api-security) (2), [LFI and path traversal](#lfi-and-path-traversal) (1), [Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD)](#outside-the-web-taxonomy-threat-intelligence-malware-analysis-windowsad) (1), [SQL injection](#sql-injection) (1), [Web cache poisoning and deception](#web-cache-poisoning-and-deception) (1), [Cloud misconfiguration](#cloud-misconfiguration) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **He criticised Bugcrowd closures that call a finding a “false-positive” with no reasonin…** (2026-09-30, technique) [source](https://x.com/_godiego__/status/2105318211759776167)
- **docker run --rm** (2024-06-11, tool): He said he had deleted about 50 GB of old Docker containers from a slow VPS and reminded people to use `docker run` with `--rm` so temporary containers do not accumulate. [source](https://x.com/_godiego__/status/1800590602419265565)
- **Bugs found because of a bug in automation** (2024-05-15, technique): He said he had just found a bug as a result of a bug in his own automation. The attached media is not transcribed, so the bug class is not invented. [source](https://x.com/_godiego__/status/1790704902299095249)
- **He noted the awkward outcome of a VDP submission later being a duplicate on the same co…** (2024-03-29, technique) [source](https://x.com/_godiego__/status/1773741552315048354)
- **An Intigriti program tried to argue Attack Complexity High because the attack required…** (2024-03-22, technique) [source](https://x.com/_godiego__/status/1771166565590860071)
- **He received a Bugcrowd complaint for disruptive testing from a program that, in the sam…** (2024-01-29, technique) [source](https://x.com/_godiego__/status/1751996165124419627)
- **A program closed a vulnerability as out of scope because it impacts real users. The scr…** (2024-01-12, technique) [source](https://x.com/_godiego__/status/1745844754061881429)
- **A HackerOne program closed a bypass as Informative because it was “extremely similar” t…** (2023-12-27, technique) [source](https://x.com/_godiego__/status/1740086034933985545)
- **Track which asset belongs to which program** (2023-05-24, technique): He remarked that some people running automation do not know what they are scanning and do not keep track of which domain belongs to which program. [source](https://x.com/_godiego__/status/1661389651012198400)
- **H1-templates** (2023-04-18, tool) [source](https://x.com/_godiego__/status/1648272990918914049)
- **H1-templates** (2023-04-17, tool) [source](https://x.com/_godiego__/status/1647955965000425483)
- **H1-templates** (2023-04-17, tool) [source](https://x.com/_godiego__/status/1647955970138464262)
- **H1-templates** (2023-04-17, tool) [source](https://x.com/_godiego__/status/1647955975503003657)
- **H1-templates** (2023-04-17, tool) [source](https://x.com/_godiego__/status/1647955980787826691)
- **GitHub rate-limit was a leftover Amass token** (2023-04-11, tool): He described months of GitHub search rate-limit errors on an alternate account, which he had blamed on GitHub’s then-new search. In a follow-up in the same minute he said the cause was Amass running on a VPS with a github-subdomains add-on that was still using a token from his main GitHub account. [source](https://x.com/_godiego__/status/1645749558729756673) | [link 1](https://x.com/_godiego__/status/1645749654636642304)
- **Fuse again, now at  Source** (2020-10-31, writeup) [source](https://x.com/_godiego__/status/1322632286270050304) | [link 1](https://godiego.tech/posts/Fuse/)
- **Firefox captive portal vs Burp** (2020-07-17, tool): He recommended turning off Firefox’s captive-portal checks so Burp stops seeing requests to `detectportal.firefox.com`. The setting is `network.captive-portal-service.enabled` set to `false` in `about:config`. [source](https://x.com/_godiego__/status/1284082797825712130)
- **Blunder, encrypted to avoid spoilers,  Source** (2020-07-03, writeup) [source](https://x.com/_godiego__/status/1278995687536054272) | [link 1](https://diego95root.github.io/posts/Blunder/)
- **A Square CTF write-up on cracking a QR code, going from 27 to about 300 possibilities,…** (2018-11-16, writeup) [source](https://x.com/_godiego__/status/1063356964720254976) | [link 1](https://diego95root.github.io/Square-CTF/)
- **Sunday HTB write-up,  Source** (2018-09-30, writeup) [source](https://x.com/_godiego__/status/1046445717408108546) | [link 1](https://diego95root.github.io/Sunday/)
- **Canape HTB write-up,  Source** (2018-09-16, writeup) [source](https://x.com/_godiego__/status/1041271119020470272) | [link 1](https://diego95root.github.io/Canape)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **A program manager told him an XSS “doesn’t steal the info of an existing user who didn’…** (2024-02-15, technique) [source](https://x.com/_godiego__/status/1758199267481551103)
- **CSP bypass request** (2023-12-07, technique): He asked whether anyone had a CSP bypass and offered to collaborate. The t.co in that tweet expanded only to `https://x.com` in this API, so the intended host or policy is not named here. [source](https://x.com/_godiego__/status/1732729316817973335) | [link 1](https://x.com)
- **A program argued Privileges Required was Low for an unauthenticated XSS because, in the…** (2023-06-09, technique) [source](https://x.com/_godiego__/status/1667066423322001408)
- **Stacked CDN “fix”** (2023-05-02, technique): He said a company had tried to fix an XSS by putting Cloudflare in front of Akamai in front of the site. No further technical detail is in the tweet. [source](https://x.com/_godiego__/status/1653322039699046402)
- **Overwritten alert / prompt / print / confirm** (2022-10-28, technique): He described finding XSS on a page that had overwritten functions such as `alert`, `prompt`, `print`, and `confirm`. He had been confused about the missing popup and was considering whether those functions could be redefined. [source](https://x.com/_godiego__/status/1586019772919328768) | [link 1](https://x.com/_godiego__/status/1586334871190114304) | [link 2](https://x.com/_godiego__/status/1586380401362497536)
- **Intigriti Easter XSS challenge** (2020-04-20, technique): He shared his solution for an Intigriti Easter XSS challenge and said he had learned a lot while solving it. The write-up URL in the API is [https://diego95root.github.io/Intrigriti-XSS-Easter/](https://diego95root.github.io/Intrigriti-XSS-Easter/) (the path spells “Intrigriti” as returned). Challenge steps are not copied out of that page here. [source](https://x.com/_godiego__/status/1252164241907425281) | [link 1](https://diego95root.github.io/Intrigriti-XSS-Easter/)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **Open question: S3 and SigV4** (2024-03-06, technique): He asked whether it is possible to make an S3 bucket return content regardless of the signature on an authenticated request when using Signature Version 4. This is an unanswered question in the collected posts, not a confirmed technique. [source](https://x.com/_godiego__/status/1765359856360313256)
- **AWS Elastic Beanstalk takeover PoCs** (2021-03-20, technique): A follow-up post covered creating takeover PoCs specifically for AWS Elastic Beanstalk, and he asked for feedback if something was missing. Link: [https://godiego.tech/posts/STO-AWS/](https://godiego.tech/posts/STO-AWS/). [source](https://x.com/_godiego__/status/1373420066209939459) | [link 1](https://godiego.tech/posts/STO-AWS/)
- **Azure service takeover PoCs** (2020-11-01, technique): He published a post on how to build proof-of-concepts for subdomain takeovers across different Azure services, including the points he had spent time stuck on so others would not have to. Link in the tweet: [https://godiego.tech/posts/STO/](https://godiego.tech/posts/STO/). The tweet itself does not list the individual Azure product pitfalls; those details stay in the post, not invented here. [source](https://x.com/_godiego__/status/1322992291901001728) | [link 1](https://godiego.tech/posts/STO/)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **He asked whether it is still worth reporting if a company immediately fixed a critical…** (2024-05-19, technique) [source](https://x.com/_godiego__/status/1792247400150544791)
- **A YesWeHack program argued a PII leak was dummy data; he said he could still find Linke…** (2023-12-20, technique) [source](https://x.com/_godiego__/status/1737422604246356435)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **An unauthenticated mass PII leak was rated Medium on the grounds that the data could no…** (2024-05-30, technique) [source](https://x.com/_godiego__/status/1796104720085405911)
- **HackerOne CTF and a shared ATO (2020)** (2020-06-18, writeup): - 18 June 2020: his write-up for HackerOne’s h1-2006 CTF, [https://diego95root.github.io/posts/H1-2006-CTF/](https://diego95root.github.io/posts/H1-2006-CTF/). [source](https://x.com/_godiego__/status/1273546930606538753) | [link 1](https://diego95root.github.io/posts/H1-2006-CTF/) | [link 2](https://medium.com/kminthein/account-takeover-in-cups-mail-ru-bdab1483f92c) | [link 3](https://x.com/_godiego__/status/1290538456330964992)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **An Intigriti report was marked out of scope because using /api/* to reach the backend w…** (2026-11-26, technique) [source](https://x.com/_godiego__/status/2126039448177815610)
- **Platform and API nits** (2024-06-07, technique): He pointed out inconsistent camelCase and snake_case in the same Bugcrowd JSON (`inScope` and `in_scope`). The screenshot is not transcribed. [source](https://x.com/_godiego__/status/1799039070003474482) | [link 1](https://x.com/_godiego__/status/1804947814184534271)

## LFI and path traversal

Library page: [LFI and path traversal](../library/lfi-path-traversal.md)

- **LFIntruder** (2019-03-05, tool): Before he said he had started bug bounties, he pointed at his LFI discovery automation tool, which he said could auto-generate its tests: [https://github.com/diego95root/LFIntruder](https://github.com/diego95root/LFIntruder). [source](https://x.com/_godiego__/status/1103080254195879938) | [link 1](https://github.com/diego95root/LFIntruder)

## Outside the web taxonomy (threat intelligence, malware analysis, Windows/AD)

- **Fuse, described as a Windows box focused on enumeration, aimed at OSCP-style practice,…** (2020-08-21, writeup) [source](https://x.com/_godiego__/status/1296924189690073088) | [link 1](https://diego95root.github.io/posts/Fuse/)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **Magic, described as web exploitation with SQL injection, file upload to RCE, and a path…** (2020-08-23, writeup) [source](https://x.com/_godiego__/status/1297624542114914306) | [link 1](https://diego95root.github.io/posts/Magic/) | [link 2](https://godiego.co/posts/Magic/)

## Web cache poisoning and deception

Library page: [Web cache poisoning and deception](../library/cache-poisoning-deception.md)

- **Cache,  Source** (2020-10-11, writeup) [source](https://x.com/_godiego__/status/1315322946492211200) | [link 1](https://godiego.tech/posts/Cache/)

## Cloud misconfiguration

Library page: [Cloud misconfiguration](../library/cloud-misconfig.md)

- **Bucket, described as a good box for learning AWS,  Source** (2020-12-09, writeup) [source](https://x.com/_godiego__/status/1336760112711671812) | [link 1](https://godiego.tech/posts/Bucket/)
