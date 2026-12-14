# Open redirect

- **Research theme:** Client-side and browser security
- **Scope:** Redirect-parameter abuse, URL-parser differentials and chaining into OAuth/SSRF/XSS.
- **Entries:** 16 (2019 to 2026); technique: 8, writeup: 6, tool: 2

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Protocol-relative, @, \\, encoding, allowlist bypass; chain into OAuth/XSS/SSRF.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-11 | @gustavorobertux | technique | Bug Bounty Tip /30 Open Redirect → Account Takeover pipeline. Don't dismiss open redi | [post](https://x.com/gustavorobertux/status/2120516903642829215) |
| 2026-06-27 | @theXSSrat | writeup | hello amazing hacker — let's talk about the bug everyone finds and almost nobody gets paid ([write-up](http://evil.com)) | [post](https://x.com/theXSSrat/status/2070766220509417927) |
| 2026-05-23 | @rootxvishal | technique | Day 10 / 30 — OPEN REDIRECT PARAM CHEATSHEET If you see ANY of these params in a URL, test | [post](https://x.com/rootxvishal/status/2058076569701363908) |
| 2025-05-25 | @mamunwhh | writeup | XSS Reflected vulnerable. : 1. site:.target.com ext:php 2. echo / waybckurl ([write-up](https://sub.target.com)) | [post](https://x.com/mamunwhh/status/1926634415909687522) |
| 2025-04-03 | @4osp3l | technique | Open Redirect Open Redirect + RXSS Open Redirect + RXSS + ATO Always escalate if po | [post](https://x.com/4osp3l/status/1907914478509027828) |
| 2025-03-12 | @theXSSrat | technique | Top 100 Easy-to-Automate Exploits for Bug Bounty Hunters SQL Injection (SQLi) – Automate w | [post](https://x.com/theXSSrat/status/1899901973983617207) |
| 2024-09-03 | @PortSwiggerRes | technique | Upgrade your SSRF, CORS & Open Redirect testing with our new URL Validation Bypass cheat s | [post](https://x.com/PortSwiggerRes/status/1830981376318792132) |
| 2024-03-06 | @gregxsunday | writeup | ... you to the person that reported just an open redirect in my target and now my beautif | [post](https://x.com/gregxsunday/status/1765322561284444538) |
| 2024-01-14 | @wtf_yodhha | writeup | WebCopilot An automation tool that enumerates subdomains then filters out xss,sqli, ope ([write-up](https://t.me/brutsecurity)) | [post](https://x.com/wtf_yodhha/status/1746469441582616751) |
| 2023-10-11 | @TakSec | technique | Open Redirect Fuzzing w/ ChatGPT Prompt : explain this open redirect: target.com | [post](https://x.com/TakSec/status/1712131821285298628) |
| 2023-05-13 | @therceman | writeup | Bug Bounty Tip Don’t report found Open Redirect immediately. Instead, search for an endpoi | [post](https://x.com/therceman/status/1657467731367583748) |
| 2023-05-08 | @_public_void | tool | I've tried this amazing auto-recon tool AORT for the 1st time it perform several things | [post](https://x.com/_public_void/status/1655413019193507840) |
| 2022-10-06 | @therceman | writeup | Bug Bounty Writeup Unauthenticated Full-Read SSRF in Grafana from version 3.0.1 to 7.0.1 v ([write-up](https://rhynorater.github.io/CVE-2020-13379-Write-Up)) | [post](https://x.com/therceman/status/1577888525646692358) |
| 2022-03-18 | @YogoshaOfficial | technique | HACKER TIP If you are testing Open Redirect but there is a blacklisted character, you ca | [post](https://x.com/YogoshaOfficial/status/1504832277192523778) |
| 2021-02-18 | @Dheerajmadhukar | tool | That's my morning :/ 1. Unauth Arbitrary File Deletion Dup 2. Rea | [post](https://x.com/Dheerajmadhukar/status/1362226251033759747) |
| 2019-04-23 | @LooseSecurity | technique | Open redirects can be escalated at times: Open Redire | [post](https://x.com/LooseSecurity/status/1120638007760117760) |

## Techniques shared by tracked researchers

5 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@zseano](../researchers/zseano.md#open-redirect) (4), [@suslu7616](../researchers/suslu7616.md#open-redirect) (1)
