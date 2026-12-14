# IDOR / BOLA

- **Research theme:** Authentication, authorization and logic
- **Scope:** Broken object-level authorization in web and mobile APIs.
- **Entries:** 19 (2019 to 2026); technique: 11, writeup: 5, tool: 2, learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Enumerate numeric/UUID IDs across roles; test horizontal+vertical access; check API and GraphQL object refs.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-12 | @dd_pwnd | writeup | Bug bounty tip: one account finds features. Two accounts find bugs. Some numbers first. Br | [post](https://x.com/dd_pwnd/status/2120878323588854179) |
| 2026-02-16 | @Cybity_ | technique | Bug Bounty Recon Tip : httpx turns huge subdomain lists into real, live attack surface. | [post](https://x.com/Cybity_/status/2023413253670629726) |
| 2026-01-22 | @TheMsterDoctor1 | technique | # Insecure Direct Object Reference (IDOR) ## Introduction IDOR stands for Insecure Dir | [post](https://x.com/TheMsterDoctor1/status/2014195557544182017) |
| 2025-12-12 | @theXSSrat | technique | 100 Exploits every bounty hunter should know! BAC: Function-Level Authorization Bypass BAC | [post](https://x.com/theXSSrat/status/1999431155142025344) |
| 2025-10-21 | @theXSSrat | learning | DUHHHH of course i look for BAC! Top 100 web app exploits listed by how common they are ID | [post](https://x.com/theXSSrat/status/1980635476059922894) |
| 2025-09-16 | @Dedrknex | writeup | Reported IDOR/BROKEN ACCESS CONTROL leaking users data(PII). Tip: when you find a potentia | [post](https://x.com/Dedrknex/status/1967942926316736554) |
| 2025-04-24 | @bountywriteups | writeup | Insecure Direct Object Reference (IDOR) in a Government Portal # ([write-up](https://akashxak.medium.com/insecure-direct-object-reference-idor-in-a-government-portal-973758a23473?source=rss------bug_bounty-5)) | [post](https://x.com/bountywriteups/status/1915438304641888614) |
| 2024-08-17 | @hetmehtaa | tool | List of 24 Burp Extensions useful for bug hunting 1. Autorize - To test BACs (Broken Acces | [post](https://x.com/hetmehtaa/status/1824829305865597357) |
| 2024-08-01 | @0xharshleen | tool | Here's a list of 24 Burp extensions useful for bug hunting 1. Autorize To test BACs (Bro | [post](https://x.com/0xharshleen/status/1818958742785769601) |
| 2023-06-26 | @InonShkedy | technique | API Tip 26/30- BOLA/IDOR: Look for IDs in cookies. If you remove cookies (e | [post](https://x.com/InonShkedy/status/1673157430472048640) |
| 2023-02-16 | @0day_exploit_ | technique | Top IDOR ( Insecure direct object reference) Thread :(1/12) Here is how to find IDOR all | [post](https://x.com/0day_exploit_/status/1626156646371319808) |
| 2023-01-12 | @aacle_ | technique | API SECURITY TIP "Trying to find BOLA (IDOR) in APIs, got 401/403 errors? AuthZ bypass tri | [post](https://x.com/aacle_/status/1613360654219632642) |
| 2022-11-30 | @samwcyo | technique | Trying to be cheeky, we went for an obvious IDOR and changed it the "customerId" parameter | [post](https://x.com/samwcyo/status/1597792138334306304) |
| 2022-07-14 | @Steiner254 | technique | API TIP: Looking for BOLA (IDOR) in APIs? got 401/403 errors? AuthZ bypass tricks: Wrap | [post](https://x.com/Steiner254/status/1547617124863995909) |
| 2021-07-24 | @InonShkedy | writeup | TIP 24/31- Where I usually find IDOR (BOLA) in apps, is in features that a | [post](https://x.com/InonShkedy/status/1418930621473345542) |
| 2021-05-05 | @TheCybrSecNetwk | technique | Api Penetration Testing Tip Looking For BOLA (IDOR) in APIs ? Got 401/403 Then You Must Tr | [post](https://x.com/TheCybrSecNetwk/status/1389789804280250368) |
| 2020-01-27 | @traceableai | technique | API TIP:26/31- Looking for BOLA (IDOR) in APIs? got 401/403 errors? AuthZ bypass tricks: | [post](https://x.com/traceableai/status/1221704446880518144) |
| 2020-01-12 | @InonShkedy | technique | API TIP : 12/31- Testing for BOLA (IDOR)? Even if the ID is GUID or non-numeric, try to s | [post](https://x.com/InonShkedy/status/1216282083644956674) |
| 2019-06-14 | @intigriti | writeup | MUST-READ: learn how and his team earned a whopping €20K with one IDOR trick ([write-up](https://medium.com/@matti.bijnens/how-spending-our-saturday-hacking-earned-us-20k-60990c4678d4)) | [post](https://x.com/intigriti/status/1139486192943161354) |

## Techniques shared by tracked researchers

33 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@_jensec](../researchers/_jensec.md#idor--bola) (6), [@bountywriteups](../researchers/bountywriteups.md#idor--bola) (5), [@zseano](../researchers/zseano.md#idor--bola) (5), [@_nnxxrr_](../researchers/_nnxxrr_.md#idor--bola) (3), [@a7mad__n1](../researchers/a7mad__n1.md#idor--bola) (3), [@Zaddyzaddy](../researchers/Zaddyzaddy.md#idor--bola) (3), [@m0chan98](../researchers/m0chan98.md#idor--bola) (2), [@aacle_](../researchers/aacle_.md#idor--bola) (1), [@hacker_](../researchers/hacker_.md#idor--bola) (1), [@mdp_sec](../researchers/mdp_sec.md#idor--bola) (1), [@migtissera](../researchers/migtissera.md#idor--bola) (1), [@rez0__](../researchers/rez0__.md#idor--bola) (1), [@suslu7616](../researchers/suslu7616.md#idor--bola) (1)
