# @_jensec

- **Public profile:** [https://x.com/_jensec](https://x.com/_jensec)
- **Focus areas:** Mobile reversing, Firebase/CORS, Debug:true, AI prompt injection
- **Items indexed:** 59 (technique: 44, writeup: 10, tool: 5), dated 2018-07-12 to 2026-10-13
- **Public posts reviewed at collection:** 1389
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (16), [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (8), [IDOR / BOLA](#idor--bola) (6), [CORS misconfiguration](#cors-misconfiguration) (4), [Cross-site scripting](#cross-site-scripting) (4), [RCE and command injection](#rce-and-command-injection) (4), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (4), [Cross-site request forgery](#cross-site-request-forgery) (3), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (3), [HTTP request smuggling / desync](#http-request-smuggling--desync) (1), [Business logic flaws](#business-logic-flaws) (1), [GraphQL and API security](#graphql-and-api-security) (1), [Server-side request forgery](#server-side-request-forgery) (1), [Information disclosure and secrets](#information-disclosure-and-secrets) (1), [Cloud misconfiguration](#cloud-misconfiguration) (1), [Subdomain takeover](#subdomain-takeover) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Payout posts that mention a future writeup** (2026-09-03, writeup): - **2026-09-03.** $17.5k RCEs in a cloud build/deploy platform; he said more details would come after permission to publish — https://x.com/_jensec/status/2095499610886148246 [source](https://x.com/_jensec/status/2095499610886148246)
- **He has also asked why hunter recon workflows fail as commercial ASM products** (2026-03-28, technique): Not a how-to, but a caution: he observed that strong personal recon workflows often fail when turned into asset-management products sold to companies. He asked why that happens, without giving a finished answer in that post. [source](https://x.com/_jensec/status/2037823490540351847)
- **Mine minified JavaScript for endpoints, files, emails, and secrets** (2026-01-05, technique): He released a Burp Suite extension, [JSAnalyzer](https://github.com/jenish-sojitra/JSAnalyzer), and said it earned him $200k in 2025 while testing API-heavy, JavaScript-rich targets. The tool's job is to pull endpoints, files, internal emails, and some secrets out of minified JS, with an emphasis on high signal and less noise. He asked for contributions and feedback. [source](https://x.com/_jensec/status/2008156623043432664) | [link 1](https://github.com/jenish-sojitra/JSAnalyzer)
- **Brute-force API paths with a "Debug": true parameter** (2025-10-31, technique): A high-engagement tip: he often brute-forces API paths while sending a `"Debug": true` parameter. He said this frequently causes reverse proxies or backends to return internal debug information, including API secrets and tokens. The tweet includes a screenshot (no extra prose). [source](https://x.com/_jensec/status/1984326105483084107)
- **He has also argued certificates are not required to reach early income** (2025-10-09, technique): He posted that courses and certificates are not required to make a first $100k in infosec. Treat this as opinion, not a study. [source](https://x.com/_jensec/status/1976331391882362951)
- **He criticized a $30k pentest report that, in his view, mostly had informative findings,…** (2025-08-27, technique) [source](https://x.com/_jensec/status/1960595917683212308)
- **Scan Chrome extensions: CRXPlorer** (2025-02-24, technique): He published a free tool, [CRXPlorer](https://crxplorer.com), that takes a Chrome Web Store URL, fetches the extension code and manifest, checks permissions, and reviews them with an LLM. He said he found numerous issues in browser extensions that belong to bug-bounty programs, and that his work security team also uses it to assess extension permissions. [source](https://x.com/_jensec/status/1893914227846631478) | [link 1](https://crxplorer.com)
- **CRXPlorer Chrome-extension scanner:  —** (2025-02-24, writeup) [source](https://x.com/_jensec/status/1893914227846631478) | [link 1](https://crxplorer.com)
- **Category mix from a $500k+ single-program run** (2025-02-17, technique): After two years on one HackerOne program he reported about $500k+ paid: 359 reports filed, 280 paid, 22 duplicates. Severity mix: 23 critical, 88 high, 168 medium, 69 low. Highest payout on that program was $7k, lowest $150. [source](https://x.com/_jensec/status/1891420700940128676) *(also in the library dataset)*
- **$500k+ single-program statistics and category split —** (2025-02-17, writeup) [source](https://x.com/_jensec/status/1891420700940128676) *(also in the library dataset)*
- **Suggested beginner resources** (2024-04-15, technique): When asked how to start, he pointed people to Hacker101 and Pentester.Land, and asked the community for other beginner resources. [source](https://x.com/_jensec/status/1779784750540198077)
- **Learning sites he named for beginners** (2024-04-15, tool): Hacker101 and Pentester.Land. [source](https://x.com/_jensec/status/1779784750540198077)
- **Public profiles he linked** (2020-12-23, writeup): - HackerOne: https://hackerone.com/jensec (linked from https://x.com/_jensec/status/1341813500268531712 and earlier payout posts) - Bugcrowd: https://bugcrowd.com/jensec (linked from https://x.com/_jensec/status/1010000792978444288) [source](https://x.com/_jensec/status/1341813500268531712) | [link 1](https://hackerone.com/jensec) | [link 2](https://bugcrowd.com/jensec) | [link 3](https://x.com/_jensec/status/1010000792978444288)
- **PrettyRecon for Firebase-related recon** (2020-12-18, technique): In his Firebase tip (see [firebase-cors.md](firebase-cors.md)) he highly recommended PrettyRecon as a companion when looking at open or 403 Firebase/Firestore databases. [source](https://x.com/_jensec/status/1339901510159720453)
- **He highlighted a case that was triaged, rewarded, and fixed within three minutes, and r…** (2020-09-21, technique) [source](https://x.com/_jensec/status/1308042081772896263)
- **"Recon wins" as a standing habit** (2018-10-02, technique): After a vacation he posted that recon "wins" as a way back into bug bounty (screenshot attached, no further technique text). [source](https://x.com/_jensec/status/1047166390011142145)

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **Harness and orchestration matter more than the model name** (2026-10-13, technique): **2026-10-13 / 2026-11-28.** He argued a harness is required to hunt at scale, and that harness/orchestration is what extracts value from a model — you learn it by watching how the model behaves on different attack surfaces. He was also skeptical of benchmarks that reuse one harness across models, because different models win different security benchmarks for that reason. [source](https://x.com/_jensec/status/2109893692001767781) | [link 1](https://x.com/_jensec/status/2126307546965455274)
- **He does not expect bug-bounty hunters to be replaced soon, because even frontier models…** (2026-08-29, technique) [source](https://x.com/_jensec/status/2093743658835054913)
- **Autonomous hunting product (in progress)** (2026-08-28, technique): With @Paaastha he said they made close to $149k from 15 findings across 6 HackerOne programs in a month while testing an offensive-security research product (50 high/criticals still pending at the time). The architecture he described: an autonomous browser on top of a proxy and data-processing engines, connected to an agentic memory store. He said it was not a commercial product yet. [source](https://x.com/_jensec/status/2093370336511152417)
- **He said "skills" were becoming less effective as models get nerfed, and that a good pro…** (2026-06-15, technique) [source](https://x.com/_jensec/status/2066515044331135000)
- **Pointing a strong model at a known open-source repo** (2026-02-16, technique): He wrote that he had been skeptical of AI in bug bounty until he watched someone point Opus 4.6 at a known open-source repository and get two critical bugs and a $16k payout, using prompt engineering rather than heavy tooling. [source](https://x.com/_jensec/status/2023341581550625218)
- **Prompt injection: try Thai and Arabic when English is filtered** (2026-02-13, technique): When prompt injection fails in English, he suggested rewriting the payload in Thai and Arabic. He said that approach bypassed multiple LLM runtime safeguards, including Azure Content Filter, and that he received $37,500 across programs from those findings. [source](https://x.com/_jensec/status/2022120704372867277)
- **Short warning: agentic IDEs are a solid attack environment right now. Source** (2026-01-14, technique) [source](https://x.com/_jensec/status/2011504928821559358)
- **CRXPlorer (Chrome extension scanner)** (2025-02-24, tool): [https://crxplorer.com](https://crxplorer.com) — paste a Chrome Web Store URL; the tool fetches the extension code and manifest, checks permissions, and reviews them with an LLM. He reported finding issues in extensions tied to bug-bounty programs, and also using it at work to review extension permissions. [source](https://x.com/_jensec/status/1893914227846631478) | [link 1](https://crxplorer.com)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Later ATO chains still pay** (2026-09-30, technique): He posted a $20k payout for account-takeover chains (work with @Paaastha). No chain details in the tweet, only a screenshot. [source](https://x.com/_jensec/status/2105345586476286074)
- **Access control in "modern" apps is still a primary target** (2025-08-26, technique): He wrote that he could not believe how often plain access-control bugs still exist in apps staffed by large security teams. Combined with the $500k category split, this is a standing preference: look at authz first. [source](https://x.com/_jensec/status/1960277853951410599)
- **Missing JWT role / id treated as super-admin (coffee-chain order portal)** (2025-03-06, technique): He described viewing millions of orders at a well-known coffee chain through a "simple but strange" authorization bug. In the tweet he used the example hostname `manage-bxy-orders.target.com` (treat that as his writeup redaction, not a confirmed live host). [source](https://x.com/_jensec/status/1897624606779068473)
- **Play Store / App Store region settings used for full ATO** (2020-08-10, technique): A popular 2020 tip: he said he found multiple critical issues leading to full account takeover "with the help of PlayStore and AppStore region settings." The post is a screenshot, not a step-by-step writeup, so the exact region-switch method is not in the tweet text. Keep it as a lead: change store region and re-examine the resulting app/build/config. [source](https://x.com/_jensec/status/1292846852010721280)
- **IDOR by sending IDs as an array** (2020-05-12, technique): In a reply about a YesWeHack finding, he said the IDOR was done by passing parameters as an array, e.g. `id[0]=victim&id[1]=attacker`. [source](https://x.com/_jensec/status/1260233935876997127)
- **Remote ATO as a high-paying class (2018)** (2018-07-12, technique): **2018-07-12 / 2018-07-24.** He posted that a full remote account-takeover was triaged and rewarded with a $15,000 initial payment, and later that the same submission reached $30,000 total. No technical steps in those posts. [source](https://x.com/_jensec/status/1017366324081807360) | [link 1](https://x.com/_jensec/status/1021711295849148416)

## CORS misconfiguration

Library page: [CORS misconfiguration](../library/cors.md)

- **Turning CORS into a critical with a request-relay PoC** (2020-12-23, technique): He received $6,000 on HackerOne for a CORS issue. To make CORS clearly critical, he recommended scraping account information from a victim session via BugPoC's request-relay tool, which uses values from the response: [source](https://x.com/_jensec/status/1341813500268531712) | [link 1](https://bugpoc.com/testers/other/relay) | [link 2](https://hackerone.com/jensec)
- **BugPoC request relay (for turning CORS into account impact)** (2020-12-23, tool): After a $6,000 CORS bounty, he pointed to BugPoC's request-relay tester to scrape a victim's account information by relaying requests and using values from the response: [https://bugpoc.com/testers/other/relay](https://bugpoc.com/testers/other/relay) [source](https://x.com/_jensec/status/1341813500268531712) | [link 1](https://bugpoc.com/testers/other/relay)
- **BugPoC request relay for demonstrating CORS impact:  —** (2020-12-23, writeup) [source](https://x.com/_jensec/status/1341813500268531712) | [link 1](https://bugpoc.com/testers/other/relay)
- **Open or 403 Firebase/Firestore often pairs with an App Engine appspot project** (2020-12-18, technique): He was awarded $20,000 for multiple Firebase/Firestore issues. The tip: if you find an open *or* 403 `https://target.firebaseio.com/.json` database, you are likely to find full read/write on the related `https://target.appspot.com` project, and vice versa. He also recommended PrettyRecon. [source](https://x.com/_jensec/status/1339901510159720453) | [link 1](https://target.firebaseio.com/.json) | [link 2](https://target.appspot.com) | [link 3](https://blog.securitybreached.org/2020/02/04/exploiting-insecure-firebase-database-bugbounty/)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Blind payloads can take years to fire** (2026-01-30, technique): He described planting a blind XSS payload in an order request in 2018, hearing nothing for six years, then getting a callback email when it finally executed. Lesson: leave durable callbacks in places that may be reviewed much later (order/admin queues, support tools), and do not assume a silent payload is dead. [source](https://x.com/_jensec/status/2017300196477288791)
- **Blind XSS in an order request fired after six years** (2026-01-30, technique): He wrote a short timeline: in 2018 he put a blind XSS payload in an order request, nothing happened, then six years later a random email showed the payload had finally executed. His closer: "Bug hunting is a long game." [source](https://x.com/_jensec/status/2017300196477288791)
- **JSAnalyzer (Burp extension)** (2026-01-05, tool): [https://github.com/jenish-sojitra/JSAnalyzer](https://github.com/jenish-sojitra/JSAnalyzer) — Burp extension for API testing on JavaScript-heavy targets. He said it helped him earn $200k in 2025 by finding endpoints, files, internal emails, and some secrets in minified JS, while trying to keep noise down. [source](https://x.com/_jensec/status/2008156623043432664) | [link 1](https://github.com/jenish-sojitra/JSAnalyzer)
- **Stored XSS was a minority of a large program's paid work** (2025-02-17, technique): In the $500k+ single-program breakdown, stored XSS was about 6% of paid findings — real, but far behind access-control and IDOR. See [methodology.md](methodology.md). [source](https://x.com/_jensec/status/1891420700940128676) *(also in the library dataset)*

## RCE and command injection

Library page: [RCE and command injection](../library/rce-command-injection.md)

- **Use-after-free to kernel root RCE, called a 0-day ($30k)** (2026-10-02, technique): He called a $30k reward one of their most impactful findings: a 0-day use-after-free leading to kernel root RCE. No technical details in the tweet. [source](https://x.com/_jensec/status/2106037252413698402)
- **He complained about inconsistent bounty amounts: on the same day, one RCE chain paid $1…** (2026-09-29, technique) [source](https://x.com/_jensec/status/2104953807159619990)
- **SQLi chained to RCE ($20k)** (2026-09-25, technique): He posted a $20k HackerOne RCE payout and said he spent a week chaining SQL injection to RCE. Screenshot only; no query or gadget details in the text. [source](https://x.com/_jensec/status/2103514822713504183)
- **RCEs in a cloud build and deployment platform ($17.5k)** (2026-09-03, technique): He said he was paid $17,500 for RCEs in a leading cloud build and deployment platform, with more details later after asking permission to publish. No technical content yet in this post. [source](https://x.com/_jensec/status/2095499610886148246)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **Flutter interception** (2025-08-10, technique): He asked the community for advice on intercepting Flutter-based mobile apps with Burp Suite. This is a question, not a finished recipe. [source](https://x.com/_jensec/status/1954517568368112010) *(also in the library dataset)*
- **Reverse the mobile app, then hit the hidden internal API** (2024-10-02, technique): In the pinned $131k-month post he said most paid reports that month were logical bugs found by reversing mobile applications and then discovering internal endpoints. Those endpoints led to code execution, missing authentication, and similar issues. Combined with the $500k program split (16% of findings from mobile-app APIs), this is one of his core methods: do not stop at the public website; [source](https://x.com/_jensec/status/1841529336186180004) *(also in the library dataset)*
- **Pinned $131k month; mobile reversing to internal endpoints —** (2024-10-02, writeup) [source](https://x.com/_jensec/status/1841529336186180004) *(also in the library dataset)*
- **Deep-link CSRF plus an attacker-controlled unlinked JWT** (2020-02-14, technique): In a reply, he sketched a mobile deep-link CSRF idea: place a non-linked JWT that the attacker already knows into the session via the deep link. The attacker's session can then pass checkpoints and become linked to the victim's account, after which the attacker can act because the JWT was originally theirs. [source](https://x.com/_jensec/status/1228225986237321216)

## Cross-site request forgery

Library page: [Cross-site request forgery](../library/csrf.md)

- **Deep-link CSRF with an unlinked JWT** (2020-02-14, technique): See [mobile.md](mobile.md). Source: https://x.com/_jensec/status/1228225986237321216 [source](https://x.com/_jensec/status/1228225986237321216)
- **PUT/DELETE CSRF via _method (and a rare XHR case)** (2019-05-30, technique): He said PUT and DELETE CSRF can work in two situations: [source](https://x.com/_jensec/status/1134139628217409536) | [link 1](https://x.com/_jensec/status/1134076882981400577) | [link 2](https://x.com/_jensec/status/1134072475829096448)
- **SAML metadata XML accepted on the wrong team (account/team takeover)** (2019-05-30, technique): He described a $1,500 issue: being able to set a SAML metadata-parser XML file for *any* team, which let him build a SAML bridge from Okta/Google into another application's team and take it over (he said he could enter the company's team and change their code). He thought the severity should have been critical rather than high. [source](https://x.com/_jensec/status/1134067348363796481) | [link 1](https://x.com/_jensec/status/1134068870472503296)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Full long-form thread/note on the coffee-chain JWT / missing-role admin invite chain —** (2025-03-06, writeup) [source](https://x.com/_jensec/status/1897624606779068473)
- **A $131k month was mostly mobile-reversing logic bugs** (2024-10-02, technique): (pinned post). He called this his highest month so far at the time: almost $131k, 18 paid reports, about $7.3k average. He said most were logical findings from reversing mobile applications, then discovering internal endpoints that led to code execution, missing authentication, and similar issues. [source](https://x.com/_jensec/status/1841529336186180004) *(also in the library dataset)*
- **PrettyRecon** (2020-12-18, tool): Recommended alongside Firebase/Firestore recon (open or 403 databases). No install link in that tweet. [source](https://x.com/_jensec/status/1339901510159720453)

## HTTP request smuggling / desync

Library page: [HTTP request smuggling / desync](../library/request-smuggling.md)

- **Response traffic smuggling to other users via a looped input query** (2019-11-13, technique): He was awarded $5,000 on HackerOne for "Response Traffic smuggling" that, as he described it, allowed sending random responses to other users remotely via a looped input query. The tweet does not include a packet-level PoC — only this impact statement. [source](https://x.com/_jensec/status/1194635563430600704)

## Business logic flaws

Library page: [Business logic flaws](../library/business-logic.md)

- **Failure to validate a generated QR code (airline in-flight purchase)** (2025-10-29, technique): **2025-10-30 / 2025-10-30.** He wrote that he had accidentally found an issue at United Airlines that let him buy in-flight food and merchandise for free. In a follow-up reply he said the bug was failure to validate the generated QR code. No further protocol details in the tweets. [source](https://x.com/_jensec/status/1983643094588518772) | [link 1](https://x.com/_jensec/status/1983651775573033049)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **He said 70% of his issues were in API endpoints** (2020-11-06, technique): While announcing he had crossed $300k in 2020 bug bounty (HackerOne, YesWeHack, Intigriti, and private crypto programs), he added that 70% of the issues were found in API endpoints. [source](https://x.com/_jensec/status/1324719234044231682)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **Empty X-Forwarded-For can leak internal pod or server IPs** (2026-02-27, technique): He reported that sending an empty `X-Forwarded-For` header caused internal pod/server IP addresses to appear in a response header or body. Those leaked addresses could then be used as SSRF targets (for example hitting internal services that are not in public DNS). [source](https://x.com/_jensec/status/2027284320986251638)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **JSAnalyzer Burp extension (minified-JS endpoint/secret discovery):  —** (2026-01-05, writeup) [source](https://x.com/_jensec/status/2008156623043432664) | [link 1](https://github.com/jenish-sojitra/JSAnalyzer)

## Cloud misconfiguration

Library page: [Cloud misconfiguration](../library/cloud-misconfig.md)

- **Insecure Firebase database blog (use together with the appspot side, per his reply):  —** (2020-12-18, writeup) [source](https://x.com/_jensec/status/1339905962858016770) | [link 1](https://blog.securitybreached.org/2020/02/04/exploiting-insecure-firebase-database-bugbounty/)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **He asked whether there is an updated library or API for subdomain-takeover fingerprints…** (2026-03-02, writeup) [source](https://x.com/_jensec/status/2028363980956459010) | [link 1](https://github.com/EdOverflow/can-i-take-over-xyz)
