# Web cache poisoning and deception

- **Research theme:** Protocol, infrastructure and network-edge security
- **Scope:** Cache-key confusion, unkeyed inputs and cache deception via path-normalization differences.
- **Entries:** 27 (2018 to 2026); technique: 13, writeup: 7, research: 3, tool: 3, learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Unkeyed headers, path/extension confusion, cache-key vs origin discrepancies.
- Append .css/.js/.jpg to authenticated endpoints; view-source the cached copy from another session.
- Test across subdomains and API/auth routes.
- Missing cache-control != guaranteed; verify what actually gets cached.

## Annotated entries

### Another Writeup :) Web Cache Deception Attack leads to user info disclosure

- **Author:** @kunalp94 | **Date:** 2019-02-25 | **Type:** writeup
- **Source:** https://x.com/kunalp94/status/1100062768047235073
- **Linked write-up:** https://medium.com/@kunal94/web-cache-deception-attack-leads-to-user-info-disclosure-805318f7bb29?_branch_match_id=link-628607942027079652&_branch_referrer=H4sIAAAAAAAAA8soKSkottLXz8nMy9bLTU3JLM3VS87P1bdwLAvwKDVNcgoFAP01kNQiAAAA

Another Writeup :) Web Cache Deception Attack leads to user info disclosure

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-18 | @yogsec | technique | Bug Bounty Tip: HTTP/2 Cache Poisoning via Header Injection Look for: HTTP/2 frontends tha | [post](https://x.com/yogsec/status/2123125630858571871) |
| 2026-10-21 | @yeswehack | research | Cache poisoning gets a lot more interesting when the poison goes straight into the key @ | [post](https://x.com/yeswehack/status/2112921096433602994) |
| 2026-10-03 | @bountywriteups | writeup | Bug Bounty Writeup • Subdomain Enumeration in Bug Bounty: • How to find valid bug using ([write-up](https://medium.com/@vantaroot/subdomain-enumeration-in-bug-bounty-1bc751f19bfc)) | [post](https://x.com/bountywriteups/status/2106305469929468145) |
| 2026-09-17 | @yeswehack | research | Cache poisoning isn’t always about unkeyed input At , showed ho | [post](https://x.com/yeswehack/status/2100554298719383861) |
| 2026-09-12 | @zack0x01_ | technique | Web cache poisoning is one of the most misunderstood bugs in bug bounty. Most hunters scro | [post](https://x.com/zack0x01_/status/2098707616805654800) |
| 2026-08-09 | @whotfbunny | technique | Advanced Bug Bounty Tip: Hunt Web Cache Poisoning via Unkeyed Inputs CDNs/caches often k | [post](https://x.com/whotfbunny/status/2086512462791368909) |
| 2026-08-03 | @NitinGavhane_ | technique | Host Header Injection Tips 1/10 A single manipulated Host header can result in: • Account | [post](https://x.com/NitinGavhane_/status/2084427925278077046) |
| 2026-03-31 | @theXSSrat | writeup | 50 API attacks every bug bounty hunter should know Broken Object Level Authorization (B ([write-up](https://thexssrat.podia.com/full-house-bundle-all-of-our-current-and-future-courses-in-one?coupon=SPRING)) | [post](https://x.com/theXSSrat/status/2038939179304796576) |
| 2026-03-03 | @viehgroup | technique | Web Cache Poisoning → Account Takeover POC → 1. While testing a password reset flow, notic | [post](https://x.com/viehgroup/status/2028816698095407265) |
| 2025-11-10 | @aacle_ | technique | New bug bounty resource The Cache Poisoning Bible - Part 1: Advanced Fundamentals Everyt | [post](https://x.com/aacle_/status/1987919346077970548) |
| 2025-09-06 | @ctbbpodcast | technique | Interesting technique by : When a cache deception requires a specific header/token | [post](https://x.com/ctbbpodcast/status/1964365513837932903) |
| 2025-06-20 | @0xacb | tool | If you're hunting for hidden parameters or cache poisoning vectors, check out Param Miner. | [post](https://x.com/0xacb/status/1936002418241618053) |
| 2025-06-18 | @theXSSrat | tool | 100 Web App Exploit Ideas for Bug Bounty Hunters IDOR on user profile update IDOR via | [post](https://x.com/theXSSrat/status/1935286482077422056) |
| 2025-03-25 | @theXSSrat | tool | Authentication Bypass Default credentials (admin/admin, etc.) Username enumeration via r | [post](https://x.com/theXSSrat/status/1904545953866244514) |
| 2025-02-04 | @thyc4llm3Mufasa | learning | Studied for 2 hours about web cache poisoning, solved Lab. Got a valid web ca | [post](https://x.com/thyc4llm3Mufasa/status/1886852324347535855) |
| 2024-08-22 | @albinowax | research | If you're into bug bounty hunting and looking for some new tricks, this web cache deceptio | [post](https://x.com/albinowax/status/1826581787180478699) |
| 2024-03-30 | @bxmbn | technique | March's total Bounties: $32,119 5 Broken Access Control: $17,237 4 Reflected XSS = $9,671 | [post](https://x.com/bxmbn/status/1774179038929551435) |
| 2023-09-07 | @therceman | technique | Bug Bounty Tip How to turn Self-XSS to Reflected/Stored XSS Cache poisoning Copy+Paste | [post](https://x.com/therceman/status/1699731772794093922) |
| 2023-07-09 | @0xTib3rius | technique | Answering my web interview question from a week ago! Question 1: What is the diffe | [post](https://x.com/0xTib3rius/status/1678102228735803393) |
| 2023-07-02 | @0xTib3rius | technique | Challenging Web interview questions! Reply with your best answer(s). Question 1: W | [post](https://x.com/0xTib3rius/status/1675549896865185792) |
| 2023-06-12 | @adrielsec | technique | All About Bug Bounty: Arbitrary File Upload, CRLF, CSRF, XSS, DoS, Exposed Source Code, Ho | [post](https://x.com/adrielsec/status/1668365954097594370) |
| 2023-03-05 | @hacklido | writeup | Web Cache Deception Attack on a private bug bounty program by Snoopy ([write-up](https://hacklido.com/blog/335-web-cache-deception-attack-on-a-private-bug-bounty-program)) | [post](https://x.com/hacklido/status/1632236925493944321) |
| 2023-03-02 | @mq_xz_ | writeup | Web Cache Deception Attack on a private bug bounty program by: snoopy101 ([write-up](https://cutt.ly/d8b6rL4)) | [post](https://x.com/mq_xz_/status/1631268414240051202) |
| 2022-12-19 | @therceman | technique | Bug Bounty Hint How to turn Self-XSS into Reflected/Stored XSS Cache poisoning Copy+Pa | [post](https://x.com/therceman/status/1604724601216536577) |
| 2021-12-09 | @albinowax | writeup | If a server reflects the Connection or Keep-Alive header over HTTP/2, you might be able to ([write-up](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Keep-Alive)) | [post](https://x.com/albinowax/status/1468941906012950535) |
| 2018-07-17 | @albinowax | writeup | I'll start: A New Era of SSRF: Ticket Trick: Web Cache Deception: Safari and Client-Side A ([write-up](https://www.blackhat.com/docs/us-17/thursday/us-17-Tsai-A-New-Era-Of-SSRF-Exploiting-URL-Parser-In-Trending-Programming-Languages.pdf)) | [post](https://x.com/albinowax/status/1019248271498280960) |

## Techniques shared by tracked researchers

16 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@aacle_](../researchers/aacle_.md#web-cache-poisoning-and-deception) (5), [@inzo____](../researchers/inzo____.md#web-cache-poisoning-and-deception) (5), [@bountywriteups](../researchers/bountywriteups.md#web-cache-poisoning-and-deception) (3), [@_godiego__](../researchers/_godiego__.md#web-cache-poisoning-and-deception) (1), [@_N0xi0us_](../researchers/_N0xi0us_.md#web-cache-poisoning-and-deception) (1), [@suslu7616](../researchers/suslu7616.md#web-cache-poisoning-and-deception) (1)
