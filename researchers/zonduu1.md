# @zonduu1

- **Public profile:** [https://x.com/zonduu1](https://x.com/zonduu1)
- **Focus areas:** Meta GraphRAG root RCE + cloud takeover, session-cookie IDOR ATO, OTP rate-limit mass ATO, AWS SSRF creds
- **Items indexed:** 5 (tool: 3, writeup: 2), dated 2020-05-29 to 2026-03-10
- **Public posts reviewed at collection:** 1436
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (4), [Subdomain takeover](#subdomain-takeover) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **His own tools and reviews** (2026-03-10, tool): He announced [reconit.io](https://reconit.io), whose page title at collection was “Recon - Continuous Monitoring for Bug Bounty Hunters & Security Teams.” He described passive and active DNS enumeration twice a day, with Slack or Discord alerts when things change. [source](https://x.com/zonduu1/status/2031472179808759972) | [link 1](https://reconit.io) | [link 2](https://x.com/zonduu1/status/2031473732443574317) | [link 3](https://zonduu.medium.com/what-vps-to-choose-1631f059b0a)
- **Fuzzing, scanning, and API recon** (2020-10-01, tool): He shared a ffuf tip: write JSON output and use jq (`jq -r '.results[].url'`) so you only keep the full URLs, then wrap that in a shell function. A screenshot of the function is not transcribed. [tweet](https://x.com/zonduu1/status/1311501438577774593) [source](https://x.com/zonduu1/status/1311501438577774593) | [link 1](https://x.com/zonduu1/status/1537858535421267969) | [link 2](https://x.com/zonduu1/status/1866128596646981865) | [link 3](https://x.com/zonduu1/status/1447604353901150211)
- **Subdomain enumeration comparison (2020)** (2020-07-25, tool): He scanned one large target with several subdomain tools and stored lists, with no APIs provided. The counts he reported were: Amass 4k, findomain 18k, fdns 125k, and chaos 400k. That was part 1 of 2; the “part 2” label was not used on a later original, but he continued in the thread. [tweet](https://x.com/zonduu1/status/1287151824760459274) [source](https://x.com/zonduu1/status/1287151824760459274) | [link 1](https://x.com/zonduu1/status/1287154779274321921) | [link 2](https://x.com/zonduu1/status/1287155298541633550) | [link 3](https://x.com/zonduu1/status/1287486713095491584)
- **Other posts he pointed at** (2020-06-22, writeup): He published “Bug Bounty - Beginner's guide,” covering basics and how to start hunting: [zonduu.medium.com/bug-bounty-beginners-guide-683e9d567b9f](https://zonduu.medium.com/bug-bounty-beginners-guide-683e9d567b9f). The first expanded path was `https://medium.com/@zonduu/bug-bounty-beginners-guide-683e9d567b9f`. [tweet](https://x.com/zonduu1/status/1274936547247357952) [source](https://x.com/zonduu1/status/1274936547247357952) | [link 1](https://zonduu.medium.com/bug-bounty-beginners-guide-683e9d567b9f) | [link 2](https://medium.com/@zonduu/bug-bounty-beginners-guide-683e9d567b9f) | [link 3](https://medium.com/a-bugz-life/from-reflected-xss-to-account-takeover-showing-xss-impact-9bc6dd35d4e6)

## Subdomain takeover

Library page: [Subdomain takeover](../library/subdomain-takeover.md)

- **His own posts** (2020-05-29, writeup): He posted a write-up on an IDOR in a session cookie that led to mass account takeover: [zonduu.medium.com/idor-in-session-cookie-leading-to-mass-account-takeover-d815ff3732d5](https://zonduu.medium.com/idor-in-session-cookie-leading-to-mass-account-takeover-d815ff3732d5). The first expanded path was `https://medium.com/@zonduu/idor-in-session-cookie-leading-to-mass-account-takeover-d815ff3732d5`. [source](https://x.com/zonduu1/status/1266508191384449025) | [link 1](https://zonduu.medium.com/idor-in-session-cookie-leading-to-mass-account-takeover-d815ff3732d5) | [link 2](https://medium.com/@zonduu/idor-in-session-cookie-leading-to-mass-account-takeover-d815ff3732d5) | [link 3](https://zonduu.me/posts/http-smuggling-writeup)
