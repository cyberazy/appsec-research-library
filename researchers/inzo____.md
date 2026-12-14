# @inzo____

- **Public profile:** [https://x.com/inzo____](https://x.com/inzo____)
- **Focus areas:** Next.js middleware bypass CVE-2025-29927, cache-poisoning DoS CVE-2025-49826
- **Items indexed:** 17 (technique: 12, writeup: 5), dated 2024-03-01 to 2026-01-06
- **Public posts reviewed at collection:** 41
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (9), [Web cache poisoning and deception](#web-cache-poisoning-and-deception) (5), [Authentication bypass and account takeover](#authentication-bypass-and-account-takeover) (2), [HTTP request smuggling / desync](#http-request-smuggling--desync) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **PortSwigger Top 10 Web Hacking Techniques of 2025 nominations** (2026-01-06, writeup): He said he would be voting for two pieces of research, quoting @zhero___, who said two of their works had been nominated and asked people to vote by 14 January (the quoted post does not name the two titles in recovered text). The nomination round itself is on PortSwigger Research. [source](https://x.com/inzo____/status/2008652635487015276) | [link 1](https://portswigger.net/research/top-10-web-hacking-techniques-of-2025-nominations-open) | [link 2](https://zhero-web-sec.github.io/research-and-things/)
- **Unspecified high-severity report in a major open-source framework** (2025-05-20, technique): After a short break, he said he and @zhero___ had just reported a new high-severity vulnerability in a major open-source framework. The tweet does not name the framework or CVE. The only attachment is a screenshot, which was not transcribed. A later July post (CVE-2025-49826) is a separate, named Next.js issue; this May report is left unnamed. [source](https://x.com/inzo____/status/1924919439641780272)
- **Income first, then full-time zero-day research** (2025-05-02, technique): Quoting another hunter, he framed a longer-term plan: maximize hunting income, invest, and move to full-time zero-day research once investment income covers living costs. No technique is in the post. [source](https://x.com/inzo____/status/1918159563536138363)
- **Specialize in a few vulnerability types** (2025-03-04, technique): Looking back on a first year of bug bounty, he said focusing on a few vulnerability types, rather than trying to understand everything, had helped him more. [source](https://x.com/inzo____/status/1896728333423104273)
- **Downgraded critical write-up (process lesson, no method)** (2024-11-16, technique): He said he spent significant time documenting a bug he considered critical, but the program validated it as P3. He described that as discouraging further reports to the same program. No technical detail is in the recovered text (the attached image was not transcribed). [source](https://x.com/inzo____/status/1857607525266260234)
- **Re-test “resolved” fixes; watch for a +2 reputation bump** (2024-08-19, technique): He said not to treat a “resolved” mark as the end of the work: the fix is sometimes incomplete, so a bypass attempt can still pay. A practical HackerOne signal he gave: if reputation increases by +2, a report you held as a duplicate has been resolved, which is a cue to try bypassing that fix. [source](https://x.com/inzo____/status/1825516819089670319)
- **Chain for impact, then expect a duplicate on the first link** (2024-08-04, technique): He recommended chaining several vulnerabilities to raise impact, then noted the frustration of getting a duplicate on the first finding in the chain. The post is a process reminder, not a named chain. [source](https://x.com/inzo____/status/1820121452185604357)
- **Review old reports: two bugs can sit in one report** (2024-07-13, technique): A month after submitting, he realized a single report had contained two vulnerabilities, and said looking back at an old report is what surfaced the second one. [source](https://x.com/inzo____/status/1811924511652016523)
- **First HackerOne finding: WAF bypass (screenshot only)** (2024-03-01, technique): His first reported HackerOne vulnerability was described only as a WAF bypass. The useful detail, if any, is in two attached screenshots and was not transcribed here. [source](https://x.com/inzo____/status/1763679039967957061)

## Web cache poisoning and deception

Library page: [Web cache poisoning and deception](../library/cache-poisoning-deception.md)

- **Next.js cache-poisoning to DoS** (2025-07-04, technique): With @zhero___, he announced a new Next.js issue assigned CVE-2025-49826. In the tweet he split the impact by router: [source](https://x.com/inzo____/status/1941135698377207989) | [link 1](https://zhero-web-sec.github.io/research-and-things/nextjs-cache-poisoning-to-dos-via-a-204-response)
- **Next.js cache-poisoning to DoS advisory (CVE-2025-49826)** (2025-07-04, writeup): Short public advisory (they note there is no full research paper for this one). Full summary is in [cache-poisoning.md](cache-poisoning.md). [source](https://x.com/inzo____/status/1941135698377207989) | [link 1](https://zhero-web-sec.github.io/research-and-things/nextjs-cache-poisoning-to-dos-via-a-204-response)
- **“The stale elixir” — CVE-2024-46982 (article he amplified)** (2025-01-21, technique): He posted that “the article is finally out” and called the discovery “absolutely insane,” quoting @zhero___. The quoted post is @zhero___’s write-up “Next.js, cache, and chains: the stale elixir,” based on research that led to CVE-2024-46982. The inzo original does not claim co-authorship of that paper; it points at the public article on their shared research site. [source](https://x.com/inzo____/status/1881750646095036654) | [link 1](https://zhero-web-sec.github.io/research-and-things/nextjs-cache-and-chains-the-stale-elixir)
- **“Next.js, cache, and chains: the stale elixir” (CVE-2024-46982)** (2025-01-21, writeup): He boosted the public release of @zhero___’s article on research that led to CVE-2024-46982. The paper lives on their shared research blog. [source](https://x.com/inzo____/status/1881750646095036654) | [link 1](https://zhero-web-sec.github.io/research-and-things/nextjs-cache-and-chains-the-stale-elixir)
- **YesWeHack high: CWE-349 cache poisoning** (2024-09-25, technique): He reported a high-severity finding on YesWeHack classified as CWE-349, “Acceptance of Extraneous Untrusted Data With Trusted Data — Cache Poisoning.” The tweet itself has no payload or cache-key detail. [source](https://x.com/inzo____/status/1838742781210026398)

## Authentication bypass and account takeover

Library page: [Authentication bypass and account takeover](../library/auth-bypass-ato.md)

- **Next.js middleware bypass** (2025-03-22, technique): This is his pinned post and, he said, his first article and first CVE, written with @zhero___: CVE-2025-29927 on Next.js, described as a critical issue with broad internet impact. The quoted announcement titles the paper “Next.js and the corrupt middleware: the authorizing artifact” and rates the CVE 9.1 critical. [source](https://x.com/inzo____/status/1903579779703410934) | [link 1](https://zhero-web-sec.github.io/research-and-things/nextjs-and-the-corrupt-middleware) | [link 2](https://github.com/advisories/GHSA-f82v-jwr5-mffw)
- **“Next.js and the corrupt middleware: the authorizing artifact” (CVE-2025-29927)** (2025-03-22, writeup): Joint first article with @zhero___, also his first CVE. Full summary is in [nextjs.md](nextjs.md). [source](https://x.com/inzo____/status/1903579779703410934) | [link 1](https://zhero-web-sec.github.io/research-and-things/nextjs-and-the-corrupt-middleware)

## HTTP request smuggling / desync

Library page: [HTTP request smuggling / desync](../library/request-smuggling.md)

- **Recommendation: “HTTP/1 Must Die”** (2025-08-07, writeup): He recommended James Kettle / @albinowax’s HTTP request-smuggling research paper as inspiring, and linked both the PortSwigger article and the dedicated site. [source](https://x.com/inzo____/status/1953453703433761243) | [link 1](https://portswigger.net/research/http1-must-die) | [link 2](https://http1mustdie.com/)
