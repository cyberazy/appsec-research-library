# @a7mad__n1

- **Public profile:** [https://x.com/a7mad__n1](https://x.com/a7mad__n1)
- **Focus areas:** Email-param XSS, default login pairs, PHP list[select] SQLi
- **Items indexed:** 27 (technique: 24, writeup: 3), dated 2023-07-07 to 2026-06-29
- **Public posts reviewed at collection:** 158
- **Vulnerability classes:** [Business logic flaws](#business-logic-flaws) (5), [Cross-site scripting](#cross-site-scripting) (5), [SQL injection](#sql-injection) (4), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (3), [IDOR / BOLA](#idor--bola) (3), [RCE and command injection](#rce-and-command-injection) (2), [Reconnaissance and methodology](#reconnaissance-and-methodology) (2), [GraphQL and API security](#graphql-and-api-security) (1), [Server-side request forgery](#server-side-request-forgery) (1), [Subdomain takeover](#subdomain-takeover) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Business logic flaws

Library page: [Business logic flaws](../library/business-logic.md)

- **Multiple contact forms behind captcha (thread head)** (2026-04-24, technique): A second write-up started: several contact forms were all captcha-protected, and he named an endpoint path `/_vcp/test/_test/contactprocess/`. Later `1/n` steps were not recovered. [source](https://x.com/a7mad__n1/status/2047504626124050529)
- **Creating scheduled posts on other users’ accounts** (2024-12-13, technique): He said he could create and fully control scheduled posts on any user’s account, without permission. Again, the write-up is Telegram-only. [source](https://x.com/a7mad__n1/status/1867455574017028311)
- **Sending mail as the company (email takeover)** (2024-10-05, technique): He described being able to send messages from a company email to arbitrary recipients (“take over company email”). The how-to is only linked on Telegram. [source](https://x.com/a7mad__n1/status/1842468217081495995)
- **WAF: bypassing HTTP 405 Method Not Allowed** (2024-05-10, technique): He was awarded $500 on HackerOne for bypassing a WAF in a “method not allowed 405” situation. The request-method details are in a Telegram write-up / screenshot, not in the tweet body. [source](https://x.com/a7mad__n1/status/1788774925295055208)
- **Look at how captchas actually work** (2024-02-11, technique): After a public HackerOne bounty on a well-known restaurant program, he advised always studying how a target’s captcha works and testing whether it can be bypassed. No specific bypass is in the recovered text. [source](https://x.com/a7mad__n1/status/1756795564937593272)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Open redirect turned into reflected XSS** (2024-09-10, technique): He said he found an open redirect and turned it into reflected XSS. The steps are in a Telegram write-up, not in the tweet body. [source](https://x.com/a7mad__n1/status/1833419030461301110)
- **Stored XSS WAF bypass: Img / OnError** (2024-04-25, technique): For a stored XSS on a private HackerOne program, he posted a WAF-bypass payload: `<Img Src=OnXSS OnError=confirm("Hacked_by_a7madn1")>`. The longer write-up was only linked on Telegram. [source](https://x.com/a7mad__n1/status/1783410060913181052)
- **Email-parameter SVG break-out** (2023-08-13, technique): He suggested that when a parameter is named `email`, try a Gmail-like value followed by an encoded `"><svg/onload=alert(/xss/)>` break-out (`test@gmail.com%27\%22%3E%3Csvg/onload=alert(/xss/)%3E` in the tweet). [source](https://x.com/a7mad__n1/status/1690652587660341248) | [link 1](https://x.com/a7mad__n1/status/1777177302809346050)
- **A short body onload payload, and path injection** (2023-08-06, technique): He added `"><body%20onload%3Dalert(1)>` to his payload list. [source](https://x.com/a7mad__n1/status/1688111129665445889) | [link 1](https://example.com/index.php/path/) | [link 2](https://x.com/a7mad__n1/status/1689225550030602241)
- **Post-based XSS in a username parameter (visible in Burp, not the browser)** (2023-07-07, technique): He reported a post-based XSS in `username` and said to inject from Burp because this type did not show in the browser. The public payload in the tweet was a quoted string plus `<script>alert(document.domain)</script>` with padding. [source](https://x.com/a7mad__n1/status/1677443988754685953)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **Medium write-up: full SQLi with a server-side / WAF bypass** (2026-02-03, technique): He linked a public Medium article described as a full SQL injection with a new technique for bypassing server-side checks and a WAF. [source](https://x.com/a7mad__n1/status/2018538741955207335) | [link 1](https://medium.com/@a7madhacck/how-i-got-a-by-discovring-a-critical-sql-injecation-vulnerability-in-a-public-bug-bounty-98c684d7eab0)
- **Medium: SQLi with WAF bypass** (2026-02-03, writeup): See [sqli.md](sqli.md) for the public article link. [source](https://x.com/a7mad__n1/status/2018538741955207335)
- **POST-based SQLi** (2024-08-15, technique): He reported a SQLi on a POST request. The request details were not in the recovered text (Telegram write-up plus a screenshot). [source](https://x.com/a7mad__n1/status/1824086794255704496)
- **PHP endpoints: test id and list[select]** (2023-09-28, technique): When the target is PHP, he recommended hitting `.php` endpoints and testing the parameters `id` and `list[select]` for SQL injection. [source](https://x.com/a7mad__n1/status/1707218220250235282)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **OTP bypass via response manipulation** (2026-03-18, technique): He described a critical OTP verification bypass via response manipulation, leading to phone-number claiming and registration abuse. Only step 1 of a `1/n` thread was in the standalone original (a placeholder target URL). The remaining steps are missing. [source](https://x.com/a7mad__n1/status/2034108359821955244)
- **Basic Authentication (401): try defaults** (2026-01-05, technique): For HTTP Basic Auth that returns 401, he said to try default credentials. The actual username/password list was only in a screenshot and is not transcribed here. The useful tweet is a `1/n` head; later steps were not recovered. [source](https://x.com/a7mad__n1/status/2008018045256757306)
- **Login pages: role mailbox as both email and password** (2025-08-27, technique): He said simple default-credential tests on login pages had paid several times, and listed three pairs where the password equals the email: `test@comp.com`, `support@comp.com`, and `sales@comp.com` (his `comp.com` is a generic placeholder). [source](https://x.com/a7mad__n1/status/1960762174953173340)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Later HackerOne IDOR** (2026-05-09, technique): He reported a critical IDOR on HackerOne and pointed at a Telegram write-up (`t.me/a7madn1/340`). No further method is in the recovered text. [source](https://x.com/a7mad__n1/status/2052936044887073277)
- **Critical IDOR / authentication bypass on a course URL (thread head)** (2026-04-15, technique): A “first write-up” post described a critical IDOR / authentication bypass. Recovered steps: register and log in, then open a course URL. The sample hosts in the entities were placeholders (`test.com` / `www.test.com/courses`). Later `1/n` steps were not in this original. [source](https://x.com/a7mad__n1/status/2044249409953661142)
- **Profile information via a simple IDOR** (2024-11-12, technique): He said a simple IDOR disclosed all profile information. The object/parameter details are in a Telegram write-up, not in the tweet body. [source](https://x.com/a7mad__n1/status/1856358202016739603)

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **CVE-2025-55182 on dev/stage subdomains, plus NextRce** (2026-03-13, technique): He said he found a critical RCE tagged CVE-2025-55182. Recovered tips: treat the target as a placeholder host, collect subdomains that look like development or staging sites, and install the tool at https://github.com/ynsmroztas/NextRce. The tweet is a `1/n` head; later steps were not recovered, and this note does not add them. [source](https://x.com/a7mad__n1/status/2032561979097751896) | [link 1](https://github.com/ynsmroztas/NextRce)
- **Pinned: Google VRP RCE announcement** (2025-03-18, technique): His pinned post announced a critical RCE on Google’s VRP that he said led to full server access. The method, endpoint, and payload are not in the recovered text (two screenshots were attached and are not transcribed). [source](https://x.com/a7mad__n1/status/1902139024594137501)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Shodan: ssl:"company name" then look at login pages** (2026-01-27, technique): For a first Bugcrowd bounty, he described: pick a public program, search Shodan for `ssl:"company name"`, and look for an interesting host with a login page. The tweet is a `1/n` head; later steps were not recovered. [source](https://x.com/a7mad__n1/status/2015992741834928571)
- **Drop a middle DNS label, then fuzz** (2023-11-05, technique): After finding an AWS access key and other sensitive information on HackerOne, he gave a recon tip: if you have a host like `x.y.domain.com`, try removing the `.y` label and fuzz the result. The example in the entities was the placeholder `x.y.domain.com`. [source](https://x.com/a7mad__n1/status/1721006341043409025)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Source-code disclosure that exposed API and database settings** (2026-06-29, writeup): He reported a critical full source-code disclosure that exposed, among other things, names he listed as `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, and `DATABASE_URL`. He said the hunting tips were “in the comments,” which this crawl did not collect, so the method is not recorded here. No secret values from the screenshot are copied. [source](https://x.com/a7mad__n1/status/2071480926274486601)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **“When you get SSRF, do this”** (2025-01-25, technique): A short post said that when you have an SSRF, there is a follow-up method not to forget. The method itself is only in a Telegram write-up and a screenshot, so it is not described here. [source](https://x.com/a7mad__n1/status/1883101806613733812)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **Google VRP: XSS to ATO, plus HTML injection** (2025-11-23, writeup): He announced two Google bounty bugs: XSS leading to account takeover, and HTML injection. The write-up was published on his private Telegram channel (`t.me/a7madn1/141`); no method is in the tweet text. [source](https://x.com/a7mad__n1/status/1992490465074307419)
