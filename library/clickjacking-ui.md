# Clickjacking and UI redressing

- **Research theme:** Client-side and browser security
- **Scope:** Framing attacks, double-clickjacking and UI-deception techniques.
- **Entries:** 11 (2019 to 2025); technique: 6, writeup: 5

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Missing frame-ancestors on sensitive/payment actions; double-clickjacking; token-leak chains.

## Annotated entries

### XSS via an anchor with target=blank

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-03-30 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/a%E6%A0%87%E7%AD%BE%E5%9C%A8target%3D_blank%E6%83%85%E5%86%B5%E7%9A%84XSS

A scaled, nearly invisible iframe overlay makes a modifier-click javascript: anchor cover the whole page. Full annotation under [Cross-site scripting](xss.md).

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2025-10-09 | @WebSecAcademy | technique | Clickjacking leaves users exposed to hidden UI actions. Frame-busting scripts often fail, | [post](https://x.com/WebSecAcademy/status/1976374129663074792) |
| 2025-04-22 | @ctbbpodcast | writeup | HackerNotes TLDR for episode 119! Link for the entire blog post below. ►⠀iframes iframes l | [post](https://x.com/ctbbpodcast/status/1914668399374045557) |
| 2025-02-18 | @theXSSrat | writeup | Bug Bounty Web Checklist Recon Subdomains: amass, subfinder, Dir/File Bruteforce: ff ([write-up](https://crt.sh/)) | [post](https://x.com/theXSSrat/status/1891915385164730506) |
| 2025-01-24 | @GREENARM0R | technique | (non-English post; see source) | [post](https://x.com/GREENARM0R/status/1882731467190816835) |
| 2024-11-29 | @ctbbpodcast | writeup | The $120,000 MetaMask clickjacking bug bounty explained. What's covered: - Iframe vulns in ([write-up](https://www.youtube.com/watch?v=HnI0w156rtw)) | [post](https://x.com/ctbbpodcast/status/1862528834882482288) |
| 2024-02-21 | @cyb_detective | writeup | Awesome Bug Bounty Writeups Cross Site Scripting (XSS) Cross Site Request Forgery (CSRF) C ([write-up](https://github.com/devanshbatham/Awesome-Bugbounty-Writeups)) | [post](https://x.com/cyb_detective/status/1760396631055151181) |
| 2023-07-14 | @theXSSrat | technique | How many of these do you know? 100 web app exploits, in case you were bored :) Cross-Site | [post](https://x.com/theXSSrat/status/1679798182966878208) |
| 2023-04-22 | @theXSSrat | writeup | Bug bounty checklist Information gathering: Enumerate subdomains and direct ([write-up](https://thexssrat.podia.com/uncle-rat-s-ultimate-bug-bounty-guide?coupon=BBGUIDE)) | [post](https://x.com/theXSSrat/status/1649706180514656256) |
| 2023-03-28 | @theXSSrat | technique | Cross-site scripting (XSS) SQL injection (SQLi) Cross-site request forgery (CSRF) Server-s | [post](https://x.com/theXSSrat/status/1640805041509486605) |
| 2019-08-30 | @Mik317_ | technique | To the people who tries clickjacking simply making an iframe: remember CSP rules override | [post](https://x.com/Mik317_/status/1167524858013593600) |

