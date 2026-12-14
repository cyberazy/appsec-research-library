# @mdp_sec

- **Public profile:** [https://x.com/mdp_sec](https://x.com/mdp_sec)
- **Focus areas:** Path/auth bypass, sort-field SQLi, AI hunting OS, BB Arena / HuntDeck
- **Items indexed:** 37 (technique: 22, writeup: 12, tool: 3), dated 2026-07-26 to 2026-12-01
- **Public posts reviewed at collection:** 394
- **Vulnerability classes:** [LLM / AI security and prompt injection](#llm--ai-security-and-prompt-injection) (12), [Reconnaissance and methodology](#reconnaissance-and-methodology) (11), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (3), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (2), [SQL injection](#sql-injection) (2), [Server-side request forgery](#server-side-request-forgery) (2), [Business logic flaws](#business-logic-flaws) (1), [IDOR / BOLA](#idor--bola) (1), [Information disclosure and secrets](#information-disclosure-and-secrets) (1), [HTTP request smuggling / desync](#http-request-smuggling--desync) (1), [GraphQL and API security](#graphql-and-api-security) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## LLM / AI security and prompt injection

Library page: [LLM / AI security and prompt injection](../library/llm-ai-prompt-injection.md)

- **How he would start in 2026 with $50** (2026-11-29, technique): Advice for beginners: put $50 on the DeepSeek API (he said Flash off-peak can go a long way if agents cache well); use AI for grunt work; be willing to kill 90% of what the model flags; only send what you can prove; retest every 14 days and reply with fresh proof so triage cannot close it as not reproducible. [source](https://x.com/mdp_sec/status/2126997097048375745)
- **New MCP / agent surfaces are a "front door" to customer data** (2026-10-30, technique): He warned that rushing an app to be "agent ready" (CLI, API, MCP server, drop the dashboard) adds a new front door. The old dashboard usually had a login page someone tested; the MCP server may have been shipped quickly. Three checks he suggested for founders adding one: what can one token actually reach; can customer A's agent read customer B's data; [source](https://x.com/mdp_sec/status/2115989565395841400)
- **A 106-bug payout sample, and a 7-month agent-assisted pipeline** (2026-10-30, technique): He posted a screenshot breakdown of 106 paid bugs totaling $170,753 USD plus €8,443, sorted by bug class and by the severity he submitted them as, and said "the payouts make zero sense." The class-by-class dollar table is in the image, not in the tweet text. [source](https://x.com/mdp_sec/status/2116261356231967076) | [link 1](https://x.com/mdp_sec/status/2105401938213036106) | [link 2](https://x.com/mdp_sec/status/2105131551386415322)
- **Guardrail bypass by deleting one word at a time** (2026-09-24, technique): He claimed a 100%-reliable way to bypass LLM guardrails: if a prompt is rejected, drop the last word and loop until it is accepted (sometimes you end up with almost no prompt left). Treat this as his reported observation, not an evaluated guarantee. [source](https://x.com/mdp_sec/status/2103251491402444842)
- **Black-box hunter benchmark (BB Arena)** (2026-08-28, technique): **2026-08-29 / 2026-12-02.** He argues most public AI cyber benchmarks answer the wrong question for bounty hunters: they give source, a known CVE, a category, or a tight objective. A hunter gets a deployed target and a scope. He built 100 labs from vulnerabilities he had personally submitted across 71 programs, reduced each to its mechanism, and required a four-rung, target-issued proof chain. [source](https://x.com/mdp_sec/status/2093342858501820901) | [link 1](https://blackboxarena.ai) | [link 2](https://x.com/mdp_sec/status/2127920518112379375)
- **BB Arena (Blackbox Arena)** (2026-08-28, tool): [https://blackboxarena.ai](https://blackboxarena.ai) — his black-box lab benchmark for "which AI models can hack?" See [ai-llm.md](ai-llm.md). [source](https://x.com/mdp_sec/status/2093342858501820901) | [link 1](https://blackboxarena.ai)
- **Black-box hunter benchmark methodology and model results —** (2026-08-28, writeup) [source](https://x.com/mdp_sec/status/2093342858501820901)
- **Multi-domain catch-all inboxes for signup** (2026-08-22, technique): Automated account creation got more reliable when he used more than one email domain. Targets block signup domains (disposable lists, reputation, or inconsistent rules across apps in the same company). He keeps three catch-all domains in a fixed fallback order; each test still gets its own recipient, but the agent can switch domain if the form rejects the first choice. [source](https://x.com/mdp_sec/status/2091302807479652372)
- **He hunts with a "bug bounty operating system" around models** (2026-08-18, technique): Giving a model a target is easy; giving it everything it needs took months. He listed: current scope, program rules, real browser sessions, test accounts, email, OTP, traffic capture, phones, controlled PoC infrastructure, memory, recovery, independent validation, and report tracking — plus permission to say a finding was wrong. AI can generate endless plausible claims; [source](https://x.com/mdp_sec/status/2089584180497969222) | [link 1](https://x.com/mdp_sec/status/2127721872682811643)
- **What an AI hunting "operating system" actually needs —** (2026-08-18, writeup) [source](https://x.com/mdp_sec/status/2089584180497969222)
- **Three things that matter** (2026-07-26, technique): He reduced bug bounty to three priorities: (1) know which programs actually pay for the bugs you find; (2) follow a weird behavior until you understand why the system allows it; (3) use AI to cover ground faster without letting it direct the work. [source](https://x.com/mdp_sec/status/2081529035583029426)
- **BB Arena** (date unknown, writeup) [source](https://blackboxarena.ai)

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **HuntDeck** (2026-12-01, tool): [https://huntdeck.io](https://huntdeck.io) — he describes it as covering every bug-bounty platform and regularly asks for feedback. He has used it as the source for cross-platform report-volume and payout stats (see [methodology.md](methodology.md)). [source](https://x.com/mdp_sec/status/2127572757676454168) | [link 1](https://huntdeck.io) | [link 2](https://x.com/mdp_sec/status/2127283987215511665) | [link 3](https://x.com/mdp_sec/status/2127703810864988224)
- **Platform volume vs. where you can actually win** (2026-11-30, technique): From HuntDeck: HackerOne took about 126k reports in the last 90 days and most of the October payout mass (~$2m + €46k across platforms). His takeaway: more reports means more people racing you to the same bug — pick where you can actually win one. [source](https://x.com/mdp_sec/status/2127283987215511665)
- **When a path is 403 at the edge, retry spelling tricks** (2026-11-30, technique): The semicolon / `--path-as-is` / `/API/` / trailing-slash tip lives in [auth-bypass.md](auth-bypass.md), because the payoff was an unauthenticated admin API. It is also a recon habit: do not take the first 403 as the final answer when a proxy and an app may disagree. [source](https://x.com/mdp_sec/status/2127246238856696026)
- **106 paid bugs / $170,753 + €8,443 class breakdown (screenshot) —** (2026-10-30, writeup) [source](https://x.com/mdp_sec/status/2116261356231967076)
- **550+ reports, ~5,000 labeled dead ends, $160k+ —** (2026-09-30, writeup) [source](https://x.com/mdp_sec/status/2105401938213036106)
- **A report has at least seven clocks** (2026-08-23, technique): He listed seven clocks on every report: time to discover, prove, prepare, get a first useful response, reach a decision, remediate, and get paid. Most public writeups show the first three or the payout; most frustration sits in the middle (he also posted about a P1 fixed in a week that still had not been paid after 142 days). [source](https://x.com/mdp_sec/status/2091415699260637377) | [link 1](https://x.com/mdp_sec/status/2080807659159089180)
- **Signup and inbox reliability for automated testing** (2026-08-22, technique): See the three catch-all email domains and Cloudflare Worker inbox in [ai-llm.md](ai-llm.md). [source](https://x.com/mdp_sec/status/2091302807479652372)
- **Always attach a video PoC** (2026-07-27, technique): He said he always includes a video with submissions because he has been paid many times after the video proved the issue before triage could validate it. It takes longer, but "pays the bills." [source](https://x.com/mdp_sec/status/2081851267455033661)
- **Personal site linked from the X profile** (date unknown, tool): Https://mdpsec.com/security-test/ (from the public profile URL; not expanded in a technique tweet) [source](https://mdpsec.com/security-test/)
- **HuntDeck** (date unknown, writeup) [source](https://huntdeck.io)
- **Profile link** (date unknown, writeup) [source](https://mdpsec.com/security-test/)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Edge 403 vs app routing: semicolon path parameter (--path-as-is)** (2026-11-30, technique): He found a critical auth bypass that let anyone hit API-key admin routes with no login (the report came back as a duplicate). An admin API for managing API keys was blocked at the edge on the real path, but the app behind the edge parsed the path differently. [source](https://x.com/mdp_sec/status/2127246238856696026)
- **/./ dot-segment bypass of an admin auth filter** (2026-08-29, technique): Adding one dot segment turned an admin login redirect into HTTP 200. Paid $750. The normal admin path redirected unauthenticated users to login; the same path with `/./` reached the protected controller without a session, because the authentication filter and the application router normalized the URL differently. [source](https://x.com/mdp_sec/status/2093595999847731482)
- **/./ admin auth-filter bypass ($750) —** (2026-08-29, writeup) [source](https://x.com/mdp_sec/status/2093595999847731482)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **Production TLS private key shipped in an APK** (2026-08-26, technique): He argued that an API key in an APK can be limited, monitored, or designed for a public client, but a production TLS private key has no reason to be there. One app shipped the encrypted key *and* the material needed to decrypt it; once unpacked, the client contained the full credential used by the live service. Reward was $3,500. [source](https://x.com/mdp_sec/status/2092483261448724523)
- **Production TLS private key in an APK ($3,500) —** (2026-08-26, writeup) [source](https://x.com/mdp_sec/status/2092483261448724523)

## SQL injection

Library page: [SQL injection](../library/sqli.md)

- **Sort/orderBy field in a JSON search body** (2026-12-01, technique): He found a critical SQL injection in a logged-in order search and was paid $4,500, 72 days after submission. Users could search their own orders and sort the results; that sort field was sent to the backend as JSON. [source](https://x.com/mdp_sec/status/2127646375412482376)
- **SQL injection in a JSON orderBy sort on POST /api/v1/orders/search ($4,500) —** (2026-12-01, writeup) [source](https://x.com/mdp_sec/status/2127646375412482376)

## Server-side request forgery

Library page: [Server-side request forgery](../library/ssrf.md)

- **SSRF to the production metadata service, live cloud credentials** (2026-09-25, technique): He reported an SSRF that reached the production metadata service and returned live cloud credentials. Reward was $1,000 about four hours after submission; the report was resolved about six hours after submission. He used the post mainly to praise a program that handled a Critical/High report well. The tweet does not include the request path or wrap technique. [source](https://x.com/mdp_sec/status/2103323175849443761)
- **SSRF to production metadata / live cloud credentials ($1,000, resolved in hours) —** (2026-09-25, writeup) [source](https://x.com/mdp_sec/status/2103323175849443761)

## Business logic flaws

Library page: [Business logic flaws](../library/business-logic.md)

- **Business logic is his bread-and-butter class** (2026-07-31, technique): He said business-logic bugs pay his bills and he does not understand why most hunters skip them — in his view it is the most obvious daily attack surface. [source](https://x.com/mdp_sec/status/2083327281267651010)

## IDOR / BOLA

Library page: [IDOR / BOLA](../library/idor-bola.md)

- **Auth bypass and boring access-control checks pay repeatedly** (2026-11-28, technique): On his two biggest platforms, 10 payouts cleared $4,500, and 7 of those 10 were authentication bypasses. [source](https://x.com/mdp_sec/status/2126770604334260605) | [link 1](https://x.com/mdp_sec/status/2116080162349465978)

## Information disclosure and secrets

Library page: [Information disclosure and secrets](../library/info-disclosure-secrets.md)

- **Write seven facts before claiming severity** (2026-08-27, technique): Before assigning severity, he writes: attacker access required; victim action required; data or control gained; number of users or tenants exposed; access duration; user visibility; and reversibility. If those are strong, the report does not need to shout "Critical" in every line; if they are weak, a flashy title will not save it. [source](https://x.com/mdp_sec/status/2092809905900261713)

## HTTP request smuggling / desync

Library page: [HTTP request smuggling / desync](../library/request-smuggling.md)

- **Public disclosure payout medians (HuntDeck Public)** (2026-12-01, technique): Across 2,072 public paid disclosures, the top single payout he cited was $50,000 (exposed GitHub token). Among classes with n>=20, command injection had a $2,000 median (26 paid; 9 hit $5,000+ and 2 hit $33,510) and HTTP request smuggling a $1,800 median (20 paid, max $20,000). [source](https://x.com/mdp_sec/status/2127703810864988224)

## GraphQL and API security

Library page: [GraphQL and API security](../library/graphql-api.md)

- **Semicolon path / edge-vs-app auth bypass on API-key admin routes —** (2026-11-30, writeup) [source](https://x.com/mdp_sec/status/2127246238856696026)
