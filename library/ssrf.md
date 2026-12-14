# Server-side request forgery

- **Research theme:** Server-side injection and input handling
- **Scope:** SSRF discovery, filter bypasses, cloud metadata access and internal pivoting.
- **Entries:** 27 (2017 to 2026); writeup: 14, technique: 11, learning: 1, research: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Map URL-fetch params; cloud metadata (169.254.169.254); DNS rebinding; host concatenation; https->http redirect downgrade.
- On Chinese cloud targets, try provider metadata hostnames (`metadata.tencentyun.com` and equivalents for other vendors), not only the AWS link-local address.
- Look under the CAM/IAM security-credentials path for role names, then fetch the named role document.
- Treat leaked temporary keys as full cloud compromise until proven scoped.
- Test host-concatenation by prefixing . or / and watch DNS (Collaborator).
- If HTTPS is enforced, use a valid cert on an attacker subdomain, or a 302 redirector to downgrade to http://127.0.0.1 / 169.254.169.254.
- Chain to metadata/internal apps to raise severity.

## Annotated entries

### Is finance only races and IDOR?

- **Author:** Chen Guang (@chain00x) | **Date:** 2026-04-11 | **Type:** technique
- **Source:** https://blog.chain0x0.com/blog/%E9%87%91%E8%9E%8D%E8%A1%8C%E4%B8%9A%E5%8F%AA%E6%9C%89%E5%B9%B6%E5%8F%91%E5%92%8C%E8%B6%8A%E6%9D%83%EF%BC%9F

Includes a 2026 SSRF case via an exposed kkFileView preview component. Full annotation under [Reconnaissance and methodology](recon-methodology.md).

### How I found tricky $$ Server-Side Request Forgery (SSRF)

- **Author:** @bountywriteups | **Date:** 2025-11-05 | **Type:** writeup
- **Source:** https://x.com/bountywriteups/status/1986013309720514759
- **Linked write-up:** https://darkt.medium.com/how-i-found-tricky-server-side-request-forgery-ssrf-96c5fb630acd?source=rss------bug_bounty-5

How I found tricky $$ Server-Side Request Forgery (SSRF) #bugbounty #bugbountytips #bugbountytip

### Cloud metadata in China, in practice

- **Author:** Chen Guang (@chain00x) | **Date:** 2024-11-30 | **Type:** writeup
- **Source:** https://blog.chain0x0.com/blog/%E5%9B%BD%E5%86%85%E5%85%83%E6%95%B0%E6%8D%AE%E5%AE%9E%E8%B7%B5

A very short note (two screenshots plus one command). After reading overseas writeups in which SSRF against cloud metadata leads to RCE or account takeover, the author hits a Tencent Cloud metadata path under `metadata.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-11 | @mdp_sec | technique | one ssrf of mine leaked live cloud creds and never touched the metadata ip pointed the fet | [post](https://x.com/mdp_sec/status/2120519414491566209) |
| 2026-11-03 | @gustavorobertux | technique | Bug Bounty Tip /30 SSRF (Server-Side Request Forgery) is a goldmine in cloud environme | [post](https://x.com/gustavorobertux/status/2117617803154883015) |
| 2026-01-09 | @Omar_3lsayed | technique | SSRF Tip Hitting localhost isn’t the bug. The bug is when SSRF lets you: • Access intern | [post](https://x.com/Omar_3lsayed/status/2009683456364818553) |
| 2025-12-07 | @aacle_ | technique | New article: SSRF exploitation What's inside: → 20+ bypass techniques → Cloud metadata a | [post](https://x.com/aacle_/status/1997614163200504053) |
| 2025-08-20 | @WebSecAcademy | learning | Learning Path: Server-Side Request Forgery (SSRF) SSRF is your gateway to internal systems | [post](https://x.com/WebSecAcademy/status/1958220025585700889) |
| 2025-04-28 | @gregxsunday | technique | New video out with ! We break down an SSRF bypass against a validation pattern you | [post](https://x.com/gregxsunday/status/1916857294689624454) |
| 2025-03-14 | @yeswehack | technique | Server-Side Request Forgery (SSRF) occurs when an attacker tricks a server into making HTT | [post](https://x.com/yeswehack/status/1900569784724422761) |
| 2024-10-17 | @Bugcrowd | writeup | Pro Tip: Use hostnames instead of IPs! Some devs block direct access to 169.254.169.254, b ([write-up](http://nip.io)) | [post](https://x.com/Bugcrowd/status/1846928682973098338) |
| 2024-08-07 | @tbbhunter | writeup | SSRF to Server Takeover PoC (Bug Bounty Writeup) | [post](https://x.com/tbbhunter/status/1821066021609849247) |
| 2024-04-04 | @TheMsterDoctor1 | research | (non-English post; see source) | [post](https://x.com/TheMsterDoctor1/status/1775804359067996499) |
| 2024-03-10 | @h4x0r_fr34k | writeup | Day 3/7 : SSRF SSRF Identification: Burp Collborator app Interact sh Your Own Server SS ([write-up](http://10.0.0.1.xip.io)) | [post](https://x.com/h4x0r_fr34k/status/1766913060869153030) |
| 2024-02-10 | @ich_rish99 | writeup | My reads for today in and - 1. $1,913 Unauthenticated SSRF Leadi | [post](https://x.com/ich_rish99/status/1756262265974612015) |
| 2024-01-24 | @hetmehtaa | writeup | How to find Server-side Request Forgery (SSRF) ([write-up](https://payhip.com/infosec/blog/security-in-action/how-to-find-server-side-request-forgery-ssrf)) | [post](https://x.com/hetmehtaa/status/1750035760017965269) |
| 2023-12-20 | @BegHacker | writeup | Yay, I was awarded a $12,000 bounty on ! Wowwww this was ([write-up](https://hackerone.com/security)) | [post](https://x.com/BegHacker/status/1737571439765496259) |
| 2023-12-04 | @h4x0r_fr34k | technique | Daily Notes : Day 47 SSRF BYPASSES part1 1: Bypass localhost with CIDR | [post](https://x.com/h4x0r_fr34k/status/1731686775909761238) |
| 2023-11-03 | @zapstiko | writeup | SSRF (Server Side Request Forgery) or Simple Stuff ([write-up](https://rodoassis.medium.com/on-ssrf-server-side-request-forgery-or-simple-stuff-rodolfo-found-part-i-4edf7ee75389)) | [post](https://x.com/zapstiko/status/1720274415387328643) |
| 2023-02-18 | @MrDamanSingh | writeup | Got a Bounty from for reporting a SSRF. Will do a writeup once the issue is fix | [post](https://x.com/MrDamanSingh/status/1626785984288555009) |
| 2022-03-24 | @CyCatz_Official | technique | An unknown Linux secret that turned SSRF into OS command | [post](https://x.com/CyCatz_Official/status/1506892646442168324) |
| 2022-03-23 | @CyCatz_Official | technique | SSRF + OS command injection More... | [post](https://x.com/CyCatz_Official/status/1506522201255657475) |
| 2022-02-20 | @BegHacker | writeup | Yay, I was awarded a $10,000 bounty on ! This time it wa | [post](https://x.com/BegHacker/status/1495409856186134529) |
| 2021-11-24 | @riyazwalikar | writeup | Read an interesting writeup today discovered on the App Engine on ([write-up](https://feed.bugs.xdavidhu.me/bugs/0008)) | [post](https://x.com/riyazwalikar/status/1463400927419764738) |
| 2021-03-08 | @omespino | writeup | GOOGLE VRP N/A SSRF bypass with quadzero in Google Cloud Monitoring A short story ([write-up](http://omespino.com/write-up-google-vrp-n-a-ssrf-bypass-with-quadzero-in-google-cloud-monitoring)) | [post](https://x.com/omespino/status/1369030979663323140) |
| 2020-10-05 | @filedescriptor | writeup | New video! I will talk about how you can abuse IDN and Unicode tricks to make ([write-up](https://www.youtube.com/watch?v=f1XCvDCO22U)) | [post](https://x.com/filedescriptor/status/1313053417753899008) |
| 2017-07-28 | @albinowax | technique | Awesome URL abuse for SSRF by | [post](https://x.com/albinowax/status/890725759861403648) |

## Techniques shared by tracked researchers

40 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@infosec_au](../researchers/infosec_au.md#server-side-request-forgery) (10), [@aacle_](../researchers/aacle_.md#server-side-request-forgery) (7), [@hacker_](../researchers/hacker_.md#server-side-request-forgery) (5), [@bountywriteups](../researchers/bountywriteups.md#server-side-request-forgery) (4), [@ofjaaah](../researchers/ofjaaah.md#server-side-request-forgery) (3), [@mdp_sec](../researchers/mdp_sec.md#server-side-request-forgery) (2), [@suslu7616](../researchers/suslu7616.md#server-side-request-forgery) (2), [@_jensec](../researchers/_jensec.md#server-side-request-forgery) (1), [@a7mad__n1](../researchers/a7mad__n1.md#server-side-request-forgery) (1), [@deb_security](../researchers/deb_security.md#server-side-request-forgery) (1), [@GodfatherOrwa](../researchers/GodfatherOrwa.md#server-side-request-forgery) (1), [@lostsec_](../researchers/lostsec_.md#server-side-request-forgery) (1), [@migtissera](../researchers/migtissera.md#server-side-request-forgery) (1), [@rez0__](../researchers/rez0__.md#server-side-request-forgery) (1)
